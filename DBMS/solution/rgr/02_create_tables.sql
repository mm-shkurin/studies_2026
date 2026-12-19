-- DDL: таблицы, PK, FK, CHECK (семантическая целостность)
-- Специфика PostgreSQL: SERIAL/integer PK, NUMERIC для денег и часов, CHECK, ON DELETE/UPDATE

COMMENT ON DATABASE autoservice
    IS 'БД автомастерской: клиенты, автомобили, сотрудники, услуги, запчасти, заказ-наряды';

CREATE TABLE clients (
    client_id   integer NOT NULL,
    full_name   varchar(120) NOT NULL,
    phone       varchar(20) NOT NULL,
    email       varchar(100),
    city        varchar(80) NOT NULL,
    registered  date NOT NULL DEFAULT CURRENT_DATE,
    CONSTRAINT clients_pk PRIMARY KEY (client_id),
    CONSTRAINT clients_phone_uq UNIQUE (phone),
    CONSTRAINT clients_email_chk CHECK (email IS NULL OR position('@' IN email) > 1)
);

CREATE TABLE cars (
    car_id      integer NOT NULL,
    client_id   integer NOT NULL,
    vin         varchar(17) NOT NULL,
    make        varchar(40) NOT NULL,
    model       varchar(40) NOT NULL,
    year        integer NOT NULL,
    license_plate varchar(15) NOT NULL,
    mileage_km  integer NOT NULL DEFAULT 0,
    CONSTRAINT cars_pk PRIMARY KEY (car_id),
    CONSTRAINT cars_vin_uq UNIQUE (vin),
    CONSTRAINT cars_plate_uq UNIQUE (license_plate)
);

CREATE TABLE employees (
    employee_id integer NOT NULL,
    full_name   varchar(120) NOT NULL,
    position    varchar(60) NOT NULL,
    hire_date   date NOT NULL,
    hourly_rate numeric(8,2) NOT NULL,
    is_active   boolean NOT NULL DEFAULT true,
    CONSTRAINT employees_pk PRIMARY KEY (employee_id)
);

CREATE TABLE services (
    service_id  integer NOT NULL,
    name        varchar(100) NOT NULL,
    category    varchar(50) NOT NULL,
    base_price  numeric(10,2) NOT NULL,
    norm_hours  numeric(5,2) NOT NULL,
    CONSTRAINT services_pk PRIMARY KEY (service_id),
    CONSTRAINT services_name_uq UNIQUE (name)
);

CREATE TABLE parts (
    part_id     integer NOT NULL,
    sku         varchar(30) NOT NULL,
    name        varchar(100) NOT NULL,
    unit_price  numeric(10,2) NOT NULL,
    stock_qty   integer NOT NULL DEFAULT 0,
    CONSTRAINT parts_pk PRIMARY KEY (part_id),
    CONSTRAINT parts_sku_uq UNIQUE (sku)
);

CREATE TABLE work_orders (
    order_id      integer NOT NULL,
    car_id        integer NOT NULL,
    employee_id   integer NOT NULL,
    opened_at     timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
    closed_at     timestamp,
    status        varchar(20) NOT NULL,
    complaint     text NOT NULL,
    labor_cost    numeric(12,2) NOT NULL DEFAULT 0,
    parts_cost    numeric(12,2) NOT NULL DEFAULT 0,
    discount_pct  numeric(5,2) NOT NULL DEFAULT 0,
    CONSTRAINT work_orders_pk PRIMARY KEY (order_id)
);

CREATE TABLE order_services (
    order_id    integer NOT NULL,
    service_id  integer NOT NULL,
    hours_fact  numeric(5,2) NOT NULL,
    price       numeric(10,2) NOT NULL,
    CONSTRAINT order_services_pk PRIMARY KEY (order_id, service_id)
);

CREATE TABLE order_parts (
    order_id    integer NOT NULL,
    part_id     integer NOT NULL,
    quantity    integer NOT NULL,
    price       numeric(10,2) NOT NULL,
    CONSTRAINT order_parts_pk PRIMARY KEY (order_id, part_id)
);

-- Ограничения (кроме NOT NULL/PK) — отдельными ALTER, как в образце пособия

ALTER TABLE cars
    ADD CONSTRAINT cars_year_chk CHECK (year BETWEEN 1980 AND 2030),
    ADD CONSTRAINT cars_mileage_chk CHECK (mileage_km >= 0),
    ADD CONSTRAINT cars_client_fk FOREIGN KEY (client_id)
        REFERENCES clients (client_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE;

ALTER TABLE employees
    ADD CONSTRAINT employees_rate_chk CHECK (hourly_rate > 0);

ALTER TABLE services
    ADD CONSTRAINT services_price_chk CHECK (base_price >= 0),
    ADD CONSTRAINT services_hours_chk CHECK (norm_hours > 0);

ALTER TABLE parts
    ADD CONSTRAINT parts_price_chk CHECK (unit_price >= 0),
    ADD CONSTRAINT parts_stock_chk CHECK (stock_qty >= 0);

ALTER TABLE work_orders
    ADD CONSTRAINT work_orders_status_chk
        CHECK (status IN ('open', 'in_progress', 'done', 'cancelled')),
    ADD CONSTRAINT work_orders_discount_chk
        CHECK (discount_pct >= 0 AND discount_pct <= 50),
    ADD CONSTRAINT work_orders_costs_chk
        CHECK (labor_cost >= 0 AND parts_cost >= 0),
    ADD CONSTRAINT work_orders_closed_chk
        CHECK (closed_at IS NULL OR closed_at >= opened_at),
    ADD CONSTRAINT work_orders_car_fk FOREIGN KEY (car_id)
        REFERENCES cars (car_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,
    ADD CONSTRAINT work_orders_emp_fk FOREIGN KEY (employee_id)
        REFERENCES employees (employee_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE;

ALTER TABLE order_services
    ADD CONSTRAINT order_services_hours_chk CHECK (hours_fact > 0),
    ADD CONSTRAINT order_services_price_chk CHECK (price >= 0),
    ADD CONSTRAINT order_services_order_fk FOREIGN KEY (order_id)
        REFERENCES work_orders (order_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    ADD CONSTRAINT order_services_service_fk FOREIGN KEY (service_id)
        REFERENCES services (service_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE;

ALTER TABLE order_parts
    ADD CONSTRAINT order_parts_qty_chk CHECK (quantity > 0),
    ADD CONSTRAINT order_parts_price_chk CHECK (price >= 0),
    ADD CONSTRAINT order_parts_order_fk FOREIGN KEY (order_id)
        REFERENCES work_orders (order_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    ADD CONSTRAINT order_parts_part_fk FOREIGN KEY (part_id)
        REFERENCES parts (part_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE;

COMMENT ON TABLE clients IS 'Клиенты автомастерской';
COMMENT ON TABLE cars IS 'Автомобили клиентов';
COMMENT ON TABLE employees IS 'Сотрудники (мастера)';
COMMENT ON TABLE services IS 'Каталог услуг';
COMMENT ON TABLE parts IS 'Склад запчастей';
COMMENT ON TABLE work_orders IS 'Заказ-наряды на ремонт';
COMMENT ON TABLE order_services IS 'Услуги в составе заказ-наряда';
COMMENT ON TABLE order_parts IS 'Запчасти в составе заказ-наряда';

COMMENT ON COLUMN work_orders.labor_cost IS 'Стоимость работ, руб., NUMERIC(12,2)';
COMMENT ON COLUMN work_orders.parts_cost IS 'Стоимость запчастей, руб., NUMERIC(12,2)';
COMMENT ON COLUMN work_orders.discount_pct IS 'Скидка в процентах, точность 0.01';
