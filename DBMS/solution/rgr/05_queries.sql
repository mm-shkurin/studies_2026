-- Запросы РГР (таблица 1 задания). Формулировки — в report.md / комментариях.

-- ========== 1A. Однотабличный, простое условие ==========
-- Клиенты из Омска
SELECT client_id, full_name, phone
FROM clients
WHERE city = 'Омск';

-- ========== 1B b1. and, and, not ==========
-- Активные автослесари с ставкой выше 400, не мастер-приёмщик
SELECT employee_id, full_name, position, hourly_rate
FROM employees
WHERE is_active = true
  AND hourly_rate > 400
  AND NOT (position = 'мастер-приёмщик');

-- ========== 1B b2. and, or ==========
-- Заказы done со скидкой >0 или стоимостью работ >= 5000
SELECT order_id, status, labor_cost, discount_pct
FROM work_orders
WHERE status = 'done'
  AND (discount_pct > 0 OR labor_cost >= 5000);

-- ========== 1B b3. and, and ==========
-- Автомобили Lada 2016–2020
SELECT car_id, make, model, year, license_plate
FROM cars
WHERE make = 'Lada'
  AND year >= 2016
  AND year <= 2020;

-- ========== 1C. Многотабличный + вычисляемое поле + простое условие ==========
-- Итог заказ-наряда (работы+запчасти) с учётом скидки для закрытых заказов
SELECT wo.order_id,
       c.full_name AS client,
       car.license_plate,
       round((wo.labor_cost + wo.parts_cost) * (1 - wo.discount_pct / 100), 2) AS total_due
FROM work_orders wo
JOIN cars car ON car.car_id = wo.car_id
JOIN clients c ON c.client_id = car.client_id
WHERE wo.status = 'done';

-- ========== 1D d1. or, and, not ==========
SELECT wo.order_id, wo.status, e.full_name AS master, wo.labor_cost
FROM work_orders wo
JOIN employees e ON e.employee_id = wo.employee_id
WHERE (wo.status = 'open' OR wo.status = 'in_progress')
  AND e.is_active = true
  AND NOT (wo.labor_cost = 0);

-- ========== 1D d2. and, and ==========
SELECT wo.order_id, car.make, car.model, s.name AS service, os.price
FROM work_orders wo
JOIN cars car ON car.car_id = wo.car_id
JOIN order_services os ON os.order_id = wo.order_id
JOIN services s ON s.service_id = os.service_id
WHERE car.make = 'Kia'
  AND wo.status = 'done'
  AND s.category = 'диагностика';

-- ========== 1D d3. and, BETWEEN (многотабличный) ==========
SELECT wo.order_id, c.full_name, car.license_plate, wo.opened_at, wo.labor_cost
FROM work_orders wo
JOIN cars car ON car.car_id = wo.car_id
JOIN clients c ON c.client_id = car.client_id
WHERE wo.status = 'done'
  AND wo.opened_at BETWEEN TIMESTAMP '2025-11-01' AND TIMESTAMP '2025-11-30 23:59:59';

-- ========== 1D d4. and, NOT BETWEEN (многотабличный) ==========
SELECT car.car_id, c.full_name, car.make, car.model, car.year, car.mileage_km
FROM cars car
JOIN clients c ON c.client_id = car.client_id
WHERE car.make <> 'Lada'
  AND car.year NOT BETWEEN 2020 AND 2022;

-- ========== 1D d5. IN (многотабличный) ==========
SELECT wo.order_id, car.license_plate, e.full_name AS master, wo.status, wo.complaint
FROM work_orders wo
JOIN cars car ON car.car_id = wo.car_id
JOIN employees e ON e.employee_id = wo.employee_id
WHERE wo.status IN ('open', 'in_progress');

-- ========== 1D d6. NOT IN (многотабличный) ==========
SELECT s.service_id, s.name, s.category, s.base_price, os.order_id, os.price
FROM services s
JOIN order_services os ON os.service_id = s.service_id
JOIN work_orders wo ON wo.order_id = os.order_id
WHERE s.category NOT IN ('шины', 'подвеска')
  AND wo.status = 'done';

-- ========== 2. Оконные функции ×3 ==========
-- W1: ранг мастеров по сумме labor_cost закрытых заказов
SELECT e.full_name,
       wo.order_id,
       wo.labor_cost,
       rank() OVER (PARTITION BY e.employee_id ORDER BY wo.labor_cost DESC) AS rnk_in_master
FROM work_orders wo
JOIN employees e ON e.employee_id = wo.employee_id
WHERE wo.status = 'done';

-- W2: нарастающий итог выручки по дате
SELECT order_id,
       opened_at::date AS day,
       round((labor_cost + parts_cost) * (1 - discount_pct / 100), 2) AS total,
       sum(round((labor_cost + parts_cost) * (1 - discount_pct / 100), 2))
           OVER (ORDER BY opened_at ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total
FROM work_orders
WHERE status = 'done';

-- W3: доля заказа в выручке мастера
SELECT e.full_name,
       wo.order_id,
       wo.labor_cost,
       round(
           100.0 * wo.labor_cost / nullif(sum(wo.labor_cost) OVER (PARTITION BY e.employee_id), 0),
           2
       ) AS pct_of_master
FROM work_orders wo
JOIN employees e ON e.employee_id = wo.employee_id
WHERE wo.status = 'done';

-- ========== 3. Вычисляемое поле ×2 ==========
-- C1: возраст автомобиля
SELECT car_id, make, model, year,
       EXTRACT(YEAR FROM CURRENT_DATE)::integer - year AS age_years
FROM cars;

-- C2: маржа по строке запчасти (цена продажи − учётная, упрощённо цена*qty vs unit_price*qty)
SELECT op.order_id, p.name,
       op.quantity,
       op.price AS sale_price,
       p.unit_price,
       round((op.price - p.unit_price) * op.quantity, 2) AS line_margin
FROM order_parts op
JOIN parts p ON p.part_id = op.part_id;

-- ========== 4. Агрегаты ==========
-- A1: группировка + простая сортировка — число заказов по статусу
SELECT status, count(*) AS cnt
FROM work_orders
GROUP BY status
ORDER BY cnt DESC;

-- A2: группировка с условием + сортировка ≥3 полей
SELECT e.full_name,
       car.make,
       wo.status,
       count(*) AS orders_cnt,
       round(sum(wo.labor_cost), 2) AS labor_sum
FROM work_orders wo
JOIN employees e ON e.employee_id = wo.employee_id
JOIN cars car ON car.car_id = wo.car_id
GROUP BY e.full_name, car.make, wo.status
HAVING count(*) >= 1 AND sum(wo.labor_cost) >= 2000
ORDER BY e.full_name ASC, car.make ASC, labor_sum DESC;

-- ========== 5. Подзапросы ==========
-- S1: скалярный подзапрос — заказы дороже средней стоимости работ
SELECT order_id, labor_cost, status
FROM work_orders
WHERE labor_cost > (SELECT avg(labor_cost) FROM work_orders WHERE status = 'done');

-- S2: IN и NOT IN в одном скрипте (пара)
SELECT car_id, make, model, license_plate
FROM cars
WHERE client_id IN (SELECT client_id FROM clients WHERE city = 'Омск')
  AND car_id NOT IN (
        SELECT car_id FROM work_orders WHERE status = 'cancelled'
      );

-- S3: ANY и ALL
SELECT service_id, name, base_price
FROM services
WHERE base_price > ANY (SELECT price FROM order_services)
  AND base_price < ALL (SELECT base_price + 5000 FROM services);

-- S4: EXISTS и NOT EXISTS
SELECT c.client_id, c.full_name
FROM clients c
WHERE EXISTS (
        SELECT 1 FROM cars car
        JOIN work_orders wo ON wo.car_id = car.car_id
        WHERE car.client_id = c.client_id AND wo.status = 'done'
      )
  AND NOT EXISTS (
        SELECT 1 FROM cars car
        JOIN work_orders wo ON wo.car_id = car.car_id
        WHERE car.client_id = c.client_id AND wo.status = 'open'
      );

-- ========== 6. Запрос к материализованному представлению ==========
-- Выполняется в 06_objects.sql после CREATE/REFRESH mv_master_revenue
