-- Объекты БД РГР: 2 mat. view, 2 курсора, 1 функция, 1 процедура, 2 триггера
-- MATERIALIZED VIEW — пособие стр. 119–121

-- ----- Материализованные представления -----
DROP MATERIALIZED VIEW IF EXISTS mv_master_revenue;
CREATE MATERIALIZED VIEW mv_master_revenue AS
SELECT e.employee_id,
       e.full_name,
       count(wo.order_id) AS done_orders,
       round(sum((wo.labor_cost + wo.parts_cost) * (1 - wo.discount_pct / 100)), 2) AS total_revenue
FROM employees e
LEFT JOIN work_orders wo ON wo.employee_id = e.employee_id AND wo.status = 'done'
GROUP BY e.employee_id, e.full_name
WITH DATA;

DROP MATERIALIZED VIEW IF EXISTS mv_parts_usage;
CREATE MATERIALIZED VIEW mv_parts_usage AS
SELECT p.part_id,
       p.sku,
       p.name,
       coalesce(sum(op.quantity), 0) AS qty_used,
       round(coalesce(sum(op.quantity * op.price), 0), 2) AS amount_sold
FROM parts p
LEFT JOIN order_parts op ON op.part_id = p.part_id
GROUP BY p.part_id, p.sku, p.name
WITH DATA;

REFRESH MATERIALIZED VIEW mv_master_revenue;
REFRESH MATERIALIZED VIEW mv_parts_usage;

-- Запрос типа 6 (таблица 1): на основе материализованного представления
SELECT * FROM mv_master_revenue ORDER BY total_revenue DESC NULLS LAST;

-- ----- Функция -----
-- Итог к оплате по заказ-наряду с учётом скидки
CREATE OR REPLACE FUNCTION order_total(p_order_id integer)
RETURNS numeric(12,2)
LANGUAGE plpgsql
AS $$
DECLARE
    v_total numeric(12,2);
BEGIN
    SELECT round((labor_cost + parts_cost) * (1 - discount_pct / 100), 2)
      INTO v_total
    FROM work_orders
    WHERE order_id = p_order_id;

    IF v_total IS NULL THEN
        RAISE EXCEPTION 'Заказ-наряд % не найден', p_order_id;
    END IF;
    RETURN v_total;
END;
$$;

-- ----- Процедура -----
-- Закрытие заказ-наряда: статус done + дата закрытия
CREATE OR REPLACE PROCEDURE close_work_order(p_order_id integer)
LANGUAGE plpgsql
AS $$
BEGIN
    UPDATE work_orders
       SET status = 'done',
           closed_at = CURRENT_TIMESTAMP
     WHERE order_id = p_order_id
       AND status IN ('open', 'in_progress');

    IF NOT FOUND THEN
        RAISE EXCEPTION 'Нельзя закрыть заказ % (нет или уже закрыт/отменён)', p_order_id;
    END IF;
END;
$$;

-- ----- Курсоры (в процедурах) -----
-- Курсор 1: список открытых/в работе заказ-нарядов мастера (NOTICE)
CREATE OR REPLACE PROCEDURE list_open_orders(p_employee_id integer DEFAULT NULL)
LANGUAGE plpgsql
AS $$
DECLARE
    cur_orders CURSOR FOR
        SELECT wo.order_id, car.license_plate, wo.status, wo.complaint
        FROM work_orders wo
        JOIN cars car ON car.car_id = wo.car_id
        WHERE wo.status IN ('open', 'in_progress')
          AND (p_employee_id IS NULL OR wo.employee_id = p_employee_id);
    r record;
BEGIN
    OPEN cur_orders;
    LOOP
        FETCH cur_orders INTO r;
        EXIT WHEN NOT FOUND;
        RAISE NOTICE 'Заказ %, авто %, статус %, жалоба: %',
            r.order_id, r.license_plate, r.status, r.complaint;
    END LOOP;
    CLOSE cur_orders;
END;
$$;

-- Курсор 2: списание со склада по заказу в отчётную таблицу (как fill_may в ЛР 9)
DROP TABLE IF EXISTS parts_issue_report;
CREATE TABLE parts_issue_report (
    order_id integer NOT NULL,
    part_id  integer NOT NULL,
    sku      varchar(30) NOT NULL,
    quantity integer NOT NULL,
    issued_at timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE OR REPLACE PROCEDURE fill_parts_issue(p_order_id integer)
LANGUAGE plpgsql
AS $$
DECLARE
    cur_parts CURSOR FOR
        SELECT op.order_id, op.part_id, p.sku, op.quantity
        FROM order_parts op
        JOIN parts p ON p.part_id = op.part_id
        WHERE op.order_id = p_order_id;
    r record;
BEGIN
    DELETE FROM parts_issue_report WHERE order_id = p_order_id;
    OPEN cur_parts;
    LOOP
        FETCH cur_parts INTO r;
        EXIT WHEN NOT FOUND;
        INSERT INTO parts_issue_report (order_id, part_id, sku, quantity)
        VALUES (r.order_id, r.part_id, r.sku, r.quantity);
    END LOOP;
    CLOSE cur_parts;
END;
$$;

-- ----- Триггеры -----
-- Т1: аудит изменений заказ-нарядов
DROP TABLE IF EXISTS work_order_audit;
CREATE TABLE work_order_audit (
    audit_id serial PRIMARY KEY,
    order_id integer NOT NULL,
    op_code  char(1) NOT NULL,
    changed_at timestamp NOT NULL DEFAULT now(),
    changed_by text NOT NULL DEFAULT current_user,
    old_status varchar(20),
    new_status varchar(20)
);

CREATE OR REPLACE FUNCTION trg_work_order_audit()
RETURNS trigger
LANGUAGE plpgsql
AS $$
BEGIN
    IF TG_OP = 'INSERT' THEN
        INSERT INTO work_order_audit (order_id, op_code, new_status)
        VALUES (NEW.order_id, 'I', NEW.status);
        RETURN NEW;
    ELSIF TG_OP = 'UPDATE' THEN
        INSERT INTO work_order_audit (order_id, op_code, old_status, new_status)
        VALUES (NEW.order_id, 'U', OLD.status, NEW.status);
        RETURN NEW;
    ELSIF TG_OP = 'DELETE' THEN
        INSERT INTO work_order_audit (order_id, op_code, old_status)
        VALUES (OLD.order_id, 'D', OLD.status);
        RETURN OLD;
    END IF;
    RETURN NULL;
END;
$$;

DROP TRIGGER IF EXISTS work_order_audit_trg ON work_orders;
CREATE TRIGGER work_order_audit_trg
AFTER INSERT OR UPDATE OR DELETE ON work_orders
FOR EACH ROW
EXECUTE FUNCTION trg_work_order_audit();

-- Т2: запрет списания запчасти при нулевом/недостаточном остатке
CREATE OR REPLACE FUNCTION trg_forbid_oversell()
RETURNS trigger
LANGUAGE plpgsql
AS $$
DECLARE
    v_stock integer;
BEGIN
    SELECT stock_qty INTO v_stock FROM parts WHERE part_id = NEW.part_id;
    IF v_stock IS NULL THEN
        RAISE EXCEPTION 'Запчасть % не найдена', NEW.part_id;
    END IF;
    IF NEW.quantity > v_stock THEN
        RAISE EXCEPTION 'Недостаточно на складе (part_id=%, нужно %, есть %)',
            NEW.part_id, NEW.quantity, v_stock;
    END IF;
    RETURN NEW;
END;
$$;

DROP TRIGGER IF EXISTS forbid_oversell_trg ON order_parts;
CREATE TRIGGER forbid_oversell_trg
BEFORE INSERT OR UPDATE OF quantity, part_id ON order_parts
FOR EACH ROW
EXECUTE FUNCTION trg_forbid_oversell();

-- Демонстрация вызовов
SELECT order_total(1);
CALL list_open_orders(NULL);
CALL fill_parts_issue(1);
SELECT * FROM parts_issue_report;
