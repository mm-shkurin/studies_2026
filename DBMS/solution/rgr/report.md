{{json
{
  "discipline": "Системы управления базами данных",
  "title": "Разработка базы данных для автомастерской с использованием СУБД PostgreSQL",
  "student": {"name": "Шкурина Михаила Сергеевича", "course": "3", "group": "ФИТ-242", "program": "02.03.02 Фундаментальная информатика и информационные технологии"},
  "teacher": {"title": "доц., к.н.", "name": "Моисеева Н. А."},
  "institution": {"short": "ОмГТУ", "department": "ПМиФИ", "year": "2026"},
  "work": {"type": "Расчетно-графическая работа", "variant": "22"}
}
}}

# СОДЕРЖАНИЕ

---

# ПЕРЕЧЕНЬ СОКРАЩЕНИЙ И ОБОЗНАЧЕНИЙ

БД — база данных.

СУБД — система управления базами данных.

DDL — язык определения данных (Data Definition Language).

FK — внешний ключ (Foreign Key).

PK — первичный ключ (Primary Key).

3НФ — третья нормальная форма.

IDEF1X — нотация моделирования данных Integration DEFinition for Information Modeling.

SQL — язык структурированных запросов.

PL/pgSQL — процедурный язык PostgreSQL.

MV — материализованное представление (Materialized View).

---

# ВВЕДЕНИЕ

В автомастерской один заказ-наряд связывают клиент, автомобиль, мастер, услуги и запчасти. Без единой базы данных сложно контролировать остатки склада, статусы ремонта и суммы к оплате, а ошибки учёта приводят к сверхсписанию материалов и расхождению стоимости работ.

Цель работы — разработать базу данных автомастерской (тема № 22) [1; 2] в СУБД PostgreSQL: описать предметную область, построить модель IDEF1X, выполнить нормализацию, создать таблицы и индексы, заполнить данными, разработать набор запросов по таблице 1 задания и объекты БД.

Для достижения цели поставлены следующие задачи.

1. Описать предметную область, бизнес-правила, сущности и атрибуты.
2. Спроектировать структуру БД в нотации IDEF1X и описать нормализацию до 3НФ.
3. Реализовать БД в PostgreSQL (не менее пяти таблиц), индексы и наполнение данными.
4. Разработать запросы по таблице 1 задания РГР.
5. Обеспечить ссылочную и семантическую целостность и точность расчётных данных.
6. Разработать два материализованных представления, два курсора, одну функцию, одну процедуру и два триггера.

Структура отчёта следует примерному содержанию РГР [1]. Оформление текста ориентировано на требования учебного оформления ФИТ (Times New Roman, 14 пт, полуторный интервал, поля по ГОСТ 7.32) и согласовано с профилем оформления РГР по программной инженерии.

---

## Краткое описание предметной области

Автомастерская принимает клиентов с личными автомобилями, ведёт каталог типовых услуг и склад запчастей, оформляет заказ-наряды на ремонт с назначением мастера. По каждому заказ-наряду учитываются выполненные услуги, списанные запчасти, стоимость работ и материалов, скидка. Система обеспечивает ссылочную целостность (клиент → автомобиль → заказ) и семантические ограничения (допустимые статусы, неотрицательные суммы и остатки).

В границы работы входят учёт клиентов и автомобилей, справочники услуг и запчастей, заказ-наряды и их состав. Бухгалтерский учёт, зарплата мастеров и закупка у поставщиков в модель не входят.

## Концептуальное проектирование БД

### 2.1 Бизнес-правила

1. У клиента может быть несколько автомобилей; автомобиль принадлежит ровно одному клиенту.
2. Заказ-наряд оформляется на один автомобиль и назначается одному сотруднику.
3. Статус заказ-наряда: `open`, `in_progress`, `done`, `cancelled`.
4. В заказ входят одна или несколько услуг и, при необходимости, запчасти.
5. Скидка не превышает 50 %. Стоимости и часы хранятся с точностью до копеек / сотых часа (`NUMERIC`).
6. Нельзя списать со склада больше, чем есть в остатке (триггер).

### 2.2 Сущности и атрибуты

Таблица: Сущности предметной области

| Сущность | Ключевые атрибуты |
|---|---|
| Клиент (`clients`) | ФИО, телефон, e-mail, город, дата регистрации |
| Автомобиль (`cars`) | VIN, марка, модель, год, госномер, пробег, клиент |
| Сотрудник (`employees`) | ФИО, должность, дата найма, ставка, активность |
| Услуга (`services`) | наименование, категория, базовая цена, норма часов |
| Запчасть (`parts`) | артикул, название, цена, остаток |
| Заказ-наряд (`work_orders`) | автомобиль, мастер, даты, статус, жалоба, суммы, скидка |
| Услуга в заказе (`order_services`) | заказ, услуга, факт. часы, цена |
| Запчасть в заказе (`order_parts`) | заказ, запчасть, количество, цена |

### 2.3 Диаграмма IDEF1X

Структура БД спроектирована в нотации IDEF1X [3]. Программная среда: схема сущностей и связей построена по черновику PlantUML (`draft/idef1x.puml`) и включена в отчёт; при необходимости тот же черновик переносится в редактор draw.io.

![Диаграмма IDEF1X базы данных автомастерской](img/idef1x.png)

## Логическое проектирование БД

Логическая схема приведена к третьей нормальной форме (3НФ).

В первой нормальной форме атрибуты атомарны, повторяющиеся группы отсутствуют: состав заказа вынесен в таблицы `order_services` и `order_parts`.

Во второй нормальной форме нет частичных зависимостей от составного ключа: в связующих таблицах неключевые поля зависят от всей пары первичного ключа.

В третьей нормальной форме нет транзитивных зависимостей: данные клиента не дублируются в автомобиле и заказе; цены каталога отделены от факта в строке заказ-наряда.

Требование нормализации задано п. 4 задания РГР [1]; в учебном пособии Малкова отдельной главы по нормализации нет, поэтому изложение выполнено по общим знаниям теории реляционных БД.

## Реализация БД в СУБД PostgreSQL

СУБД — PostgreSQL 15 [4]. Имя базы данных — `autoservice`. Создано восемь таблиц (не менее пяти по заданию). Использованы конструкции языка PostgreSQL: `CREATE DATABASE`, `CREATE TABLE`, `ALTER TABLE … ADD CONSTRAINT`, `CHECK`, `FOREIGN KEY … ON DELETE/UPDATE`, типы `NUMERIC`, `TIMESTAMP`, `BOOLEAN`.

Точность расчётных данных (п. 10 задания): поля `labor_cost` и `parts_cost` имеют тип `NUMERIC(12,2)`; часы — `NUMERIC(5,2)`; скидка — `NUMERIC(5,2)`.

![Диаграмма БД autoservice с типами полей PostgreSQL](img/erd.png)

Индексы на внешние ключи и поля отбора (`status`, `opened_at`, `city` и др.) созданы скриптом `03_indexes.sql`.

Заполнение данными (`04_sample_data.sql`): 8 клиентов, 10 автомобилей, 6 сотрудников, 8 услуг, 9 запчастей, 15 заказ-нарядов, 17 строк услуг, 13 строк запчастей (суммарно более 15 записей, п. 7 задания).

### 4.1 Ссылочная и семантическая целостность

Ссылочная целостность реализована внешними ключами: `cars → clients`, `work_orders → cars/employees`, строки заказа → `work_orders` и справочники; для справочников задано `ON DELETE RESTRICT`, для строк заказа — `CASCADE`.

Семантическая целостность: ограничения `CHECK` на статус, скидку, неотрицательные суммы, остатки и пробег; триггер запрета сверхсписания запчастей. Демонстрация отказов — скрипт `07_check_integrity.sql`.

![Отказ по внешнему ключу и CHECK](img/integrity.png)

Листинг: Создание базы данных autoservice

```sql
CREATE DATABASE autoservice
    WITH
    OWNER = postgres
    ENCODING = 'UTF8'
    LC_COLLATE = 'en_US.utf8'
    LC_CTYPE = 'en_US.utf8'
    TABLESPACE = pg_default
    CONNECTION LIMIT = -1
    IS_TEMPLATE = False;
```

Листинг: DDL клиентов, автомобилей, сотрудников, услуг и запчастей

```sql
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
```

Листинг: DDL заказ-наряда и строк заказа

```sql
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
```

Листинг: Ограничения целостности (фрагмент ALTER TABLE)

```sql
ALTER TABLE cars
    ADD CONSTRAINT cars_year_chk CHECK (year BETWEEN 1980 AND 2030),
    ADD CONSTRAINT cars_mileage_chk CHECK (mileage_km >= 0),
    ADD CONSTRAINT cars_client_fk FOREIGN KEY (client_id)
        REFERENCES clients (client_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE;

ALTER TABLE work_orders
    ADD CONSTRAINT work_orders_status_chk
        CHECK (status IN ('open', 'in_progress', 'done', 'cancelled')),
    ADD CONSTRAINT work_orders_discount_chk
        CHECK (discount_pct >= 0 AND discount_pct <= 50),
    ADD CONSTRAINT work_orders_costs_chk
        CHECK (labor_cost >= 0 AND parts_cost >= 0),
    ADD CONSTRAINT work_orders_car_fk FOREIGN KEY (car_id)
        REFERENCES cars (car_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,
    ADD CONSTRAINT work_orders_emp_fk FOREIGN KEY (employee_id)
        REFERENCES employees (employee_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE;
```

Листинг: Индексы

```sql
CREATE INDEX cars_client_id_idx ON cars (client_id);
CREATE INDEX work_orders_car_id_idx ON work_orders (car_id);
CREATE INDEX work_orders_employee_id_idx ON work_orders (employee_id);
CREATE INDEX work_orders_status_idx ON work_orders (status);
CREATE INDEX work_orders_opened_at_idx ON work_orders (opened_at);
CREATE INDEX order_services_service_id_idx ON order_services (service_id);
CREATE INDEX order_parts_part_id_idx ON order_parts (part_id);
CREATE INDEX parts_name_idx ON parts (name);
CREATE INDEX clients_city_idx ON clients (city);
```

## Разработка запросов к БД

По таблице 1 задания РГР [1] разработаны запросы на выборку (одно- и многотабличные, в том числе со сложными условиями, `BETWEEN`, `IN`/`NOT IN`), с оконными функциями, с вычисляемыми полями, с агрегатами, с подзапросами (`ANY`/`ALL`, `EXISTS`/`NOT EXISTS`) и запрос к материализованному представлению. Полные тексты — в файле `05_queries.sql` (запрос к материализованному представлению — в `06_objects.sql`).

Формулировки запросов, SQL-скрипты и результаты выполнения приведены ниже.

### 5.1 Однотабличные запросы

1A. Выбрать клиентов из города Омск (простое условие).

Листинг: Запрос 1A

```sql
SELECT client_id, full_name, phone
FROM clients
WHERE city = 'Омск';
```

![Результат запроса 1A](img/q_1a.png)

1B b1. Активные сотрудники со ставкой больше 400, должность которых не «мастер-приёмщик» (`AND`, `AND`, `NOT`).

Листинг: Запрос 1B b1

```sql
SELECT employee_id, full_name, position, hourly_rate
FROM employees
WHERE is_active = true
  AND hourly_rate > 400
  AND NOT (position = 'мастер-приёмщик');
```

![Результат запроса 1B b1](img/q_1b1.png)

1B b2. Закрытые заказ-наряды со скидкой больше 0 или стоимостью работ не меньше 5000 (`AND`, `OR`).

Листинг: Запрос 1B b2

```sql
SELECT order_id, status, labor_cost, discount_pct
FROM work_orders
WHERE status = 'done'
  AND (discount_pct > 0 OR labor_cost >= 5000);
```

![Результат запроса 1B b2](img/q_1b2.png)

1B b3. Автомобили марки Lada 2016–2020 годов выпуска (`AND`, `AND`).

Листинг: Запрос 1B b3

```sql
SELECT car_id, make, model, year, license_plate
FROM cars
WHERE make = 'Lada'
  AND year >= 2016
  AND year <= 2020;
```

![Результат запроса 1B b3](img/q_1b3.png)

### 5.2 Многотабличные запросы

1C. Для закрытых заказ-нарядов вывести клиента, госномер и сумму к оплате (вычисляемое поле) при простом условии по статусу.

Листинг: Запрос 1C

```sql
SELECT wo.order_id, c.full_name AS client, car.license_plate,
       round((wo.labor_cost + wo.parts_cost) * (1 - wo.discount_pct / 100), 2) AS total_due
FROM work_orders wo
JOIN cars car ON car.car_id = wo.car_id
JOIN clients c ON c.client_id = car.client_id
WHERE wo.status = 'done';
```

![Результат запроса 1C](img/q_1c.png)

1D d1. Открытые или выполняемые заказы активных мастеров с ненулевой стоимостью работ (`OR`, `AND`, `NOT`).

Листинг: Запрос 1D d1

```sql
SELECT wo.order_id, wo.status, e.full_name AS master, wo.labor_cost
FROM work_orders wo
JOIN employees e ON e.employee_id = wo.employee_id
WHERE (wo.status = 'open' OR wo.status = 'in_progress')
  AND e.is_active = true
  AND NOT (wo.labor_cost = 0);
```

![Результат запроса 1D d1](img/q_1d1.png)

1D d2. Услуги категории «диагностика» по закрытым заказам автомобилей Kia (`AND`, `AND`).

Листинг: Запрос 1D d2

```sql
SELECT wo.order_id, car.make, car.model, s.name AS service, os.price
FROM work_orders wo
JOIN cars car ON car.car_id = wo.car_id
JOIN order_services os ON os.order_id = wo.order_id
JOIN services s ON s.service_id = os.service_id
WHERE car.make = 'Kia'
  AND wo.status = 'done'
  AND s.category = 'диагностика';
```

![Результат запроса 1D d2](img/q_1d2.png)

1D d3. Закрытые заказы клиентов за ноябрь 2025 (`AND`, `BETWEEN`).

Листинг: Запрос 1D d3

```sql
SELECT wo.order_id, c.full_name, car.license_plate, wo.opened_at, wo.labor_cost
FROM work_orders wo
JOIN cars car ON car.car_id = wo.car_id
JOIN clients c ON c.client_id = car.client_id
WHERE wo.status = 'done'
  AND wo.opened_at BETWEEN TIMESTAMP '2025-11-01'
                       AND TIMESTAMP '2025-11-30 23:59:59';
```

![Результат запроса 1D d3](img/q_1d3.png)

1D d4. Автомобили клиентов, марка не Lada и год выпуска не в диапазоне 2020–2022 (`AND`, `NOT BETWEEN`).

Листинг: Запрос 1D d4

```sql
SELECT car.car_id, c.full_name, car.make, car.model, car.year, car.mileage_km
FROM cars car
JOIN clients c ON c.client_id = car.client_id
WHERE car.make <> 'Lada'
  AND car.year NOT BETWEEN 2020 AND 2022;
```

![Результат запроса 1D d4](img/q_1d4.png)

1D d5. Заказы со статусом из списка open/in_progress с госномером и мастером (`IN`).

Листинг: Запрос 1D d5

```sql
SELECT wo.order_id, car.license_plate, e.full_name AS master, wo.status, wo.complaint
FROM work_orders wo
JOIN cars car ON car.car_id = wo.car_id
JOIN employees e ON e.employee_id = wo.employee_id
WHERE wo.status IN ('open', 'in_progress');
```

![Результат запроса 1D d5](img/q_1d5.png)

1D d6. Услуги закрытых заказов, категория которых не «шины» и не «подвеска» (`NOT IN`).

Листинг: Запрос 1D d6

```sql
SELECT s.service_id, s.name, s.category, s.base_price, os.order_id, os.price
FROM services s
JOIN order_services os ON os.service_id = s.service_id
JOIN work_orders wo ON wo.order_id = os.order_id
WHERE s.category NOT IN ('шины', 'подвеска')
  AND wo.status = 'done';
```

![Результат запроса 1D d6](img/q_1d6.png)

### 5.3 Оконные функции, вычисляемые поля, агрегаты, подзапросы

W1. Ранг заказов каждого мастера по стоимости работ (`rank`).

Листинг: Запрос W1

```sql
SELECT e.full_name,
       wo.order_id,
       wo.labor_cost,
       rank() OVER (PARTITION BY e.employee_id ORDER BY wo.labor_cost DESC) AS rnk_in_master
FROM work_orders wo
JOIN employees e ON e.employee_id = wo.employee_id
WHERE wo.status = 'done';
```

![Оконная функция W1](img/q_w1.png)

W2. Нарастающий итог выручки по закрытым заказам.

Листинг: Запрос W2

```sql
SELECT order_id,
       opened_at::date AS day,
       round((labor_cost + parts_cost) * (1 - discount_pct / 100), 2) AS total,
       sum(round((labor_cost + parts_cost) * (1 - discount_pct / 100), 2))
           OVER (ORDER BY opened_at ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total
FROM work_orders
WHERE status = 'done';
```

![Оконная функция W2](img/q_w2.png)

W3. Доля заказа в выручке мастера, %.

Листинг: Запрос W3

```sql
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
```

![Оконная функция W3](img/q_w3.png)

C1. Возраст автомобиля в годах.

Листинг: Запрос C1

```sql
SELECT car_id, make, model, year,
       EXTRACT(YEAR FROM CURRENT_DATE)::integer - year AS age_years
FROM cars;
```

![Вычисляемое поле C1](img/q_c1.png)

C2. Маржа строки запчасти (цена в заказе минус учётная цена склада).

Листинг: Запрос C2

```sql
SELECT op.order_id, p.name,
       op.quantity,
       op.price AS sale_price,
       p.unit_price,
       round((op.price - p.unit_price) * op.quantity, 2) AS line_margin
FROM order_parts op
JOIN parts p ON p.part_id = op.part_id;
```

![Вычисляемое поле C2](img/q_c2.png)

A1. Число заказов по статусам (группировка и простая сортировка).

Листинг: Запрос A1

```sql
SELECT status, count(*) AS cnt
FROM work_orders
GROUP BY status
ORDER BY cnt DESC;
```

![Агрегат A1](img/q_a1.png)

A2. Сумма работ по мастеру, марке и статусу с условием `HAVING` и сортировкой по трём полям.

Листинг: Запрос A2

```sql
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
```

![Агрегат A2](img/q_a2.png)

S1. Заказы дороже средней стоимости работ (скалярный подзапрос).

Листинг: Запрос S1

```sql
SELECT order_id, labor_cost, status
FROM work_orders
WHERE labor_cost > (SELECT avg(labor_cost) FROM work_orders WHERE status = 'done');
```

![Подзапрос S1](img/q_s1.png)

S2. Автомобили клиентов из Омска, не участвовавшие в отменённых заказах (`IN` и `NOT IN`).

Листинг: Запрос S2

```sql
SELECT car_id, make, model, license_plate
FROM cars
WHERE client_id IN (SELECT client_id FROM clients WHERE city = 'Омск')
  AND car_id NOT IN (
        SELECT car_id FROM work_orders WHERE status = 'cancelled'
      );
```

![Подзапрос S2](img/q_s2.png)

S3. Услуги с ценой больше `ANY` фактических цен строк и меньше `ALL` значений (база+5000).

Листинг: Запрос S3

```sql
SELECT service_id, name, base_price
FROM services
WHERE base_price > ANY (SELECT price FROM order_services)
  AND base_price < ALL (SELECT base_price + 5000 FROM services);
```

![Подзапрос S3](img/q_s3.png)

S4. Клиенты с закрытыми заказами и без открытых (`EXISTS` / `NOT EXISTS`).

Листинг: Запрос S4

```sql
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
```

![Подзапрос S4](img/q_s4.png)

MV. Выборка из материализованного представления `mv_master_revenue`.

Листинг: Запрос к материализованному представлению

```sql
SELECT *
FROM mv_master_revenue
ORDER BY total_revenue DESC NULLS LAST;
```

![Запрос к материализованному представлению](img/q_mv.png)

## Разработка объектов БД

Разработаны объекты согласно п. 11–12 задания [1]. Материализованные представления созданы по пособию (стр. 119–121) [3]: `CREATE MATERIALIZED VIEW … WITH DATA`, обновление — `REFRESH MATERIALIZED VIEW`.

Таблица: Объекты БД

| Объект | Назначение |
|---|---|
| `mv_master_revenue` | Сводка выручки мастеров по закрытым заказам |
| `mv_parts_usage` | Расход запчастей |
| `order_total(order_id)` | Функция: сумма к оплате с учётом скидки |
| `close_work_order` | Процедура закрытия заказ-наряда |
| `list_open_orders` | Курсор: открытые заказы (вывод NOTICE) |
| `fill_parts_issue` | Курсор: отчёт списания запчастей |
| `work_order_audit_trg` | Триггер аудита заказ-нарядов |
| `forbid_oversell_trg` | Триггер запрета сверхсписания |

![Вызов функции order_total](img/obj_total.png)

![Содержимое mv_parts_usage](img/obj_mv_parts.png)

Листинг: Материализованные представления

```sql
CREATE MATERIALIZED VIEW mv_master_revenue AS
SELECT e.employee_id, e.full_name,
       count(wo.order_id) AS done_orders,
       round(sum((wo.labor_cost + wo.parts_cost)
                 * (1 - wo.discount_pct / 100)), 2) AS total_revenue
FROM employees e
LEFT JOIN work_orders wo
  ON wo.employee_id = e.employee_id AND wo.status = 'done'
GROUP BY e.employee_id, e.full_name
WITH DATA;

CREATE MATERIALIZED VIEW mv_parts_usage AS
SELECT p.part_id, p.sku, p.name,
       coalesce(sum(op.quantity), 0) AS qty_used,
       round(coalesce(sum(op.quantity * op.price), 0), 2) AS amount_sold
FROM parts p
LEFT JOIN order_parts op ON op.part_id = p.part_id
GROUP BY p.part_id, p.sku, p.name
WITH DATA;
```

Листинг: Функция order_total

```sql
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
```

Листинг: Процедура close_work_order

```sql
CREATE OR REPLACE PROCEDURE close_work_order(p_order_id integer)
LANGUAGE plpgsql
AS $$
BEGIN
    UPDATE work_orders
       SET status = 'done', closed_at = CURRENT_TIMESTAMP
     WHERE order_id = p_order_id
       AND status IN ('open', 'in_progress');
    IF NOT FOUND THEN
        RAISE EXCEPTION 'Нельзя закрыть заказ %', p_order_id;
    END IF;
END;
$$;
```

Листинг: Курсор list_open_orders (фрагмент)

```sql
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
        RAISE NOTICE 'Заказ %, авто %, статус %', r.order_id, r.license_plate, r.status;
    END LOOP;
    CLOSE cur_orders;
END;
$$;
```

Листинг: Курсор fill_parts_issue (фрагмент)

```sql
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
```

Листинг: Триггеры аудита и запрета сверхсписания

```sql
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

CREATE TRIGGER work_order_audit_trg
AFTER INSERT OR UPDATE OR DELETE ON work_orders
FOR EACH ROW EXECUTE FUNCTION trg_work_order_audit();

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

CREATE TRIGGER forbid_oversell_trg
BEFORE INSERT OR UPDATE OF quantity, part_id ON order_parts
FOR EACH ROW EXECUTE FUNCTION trg_forbid_oversell();
```

---

# ЗАКЛЮЧЕНИЕ

В ходе расчётно-графической работы реализована база данных автомастерской (тема 22) в СУБД PostgreSQL 15. Описаны предметная область и бизнес-правила, построена модель IDEF1X, выполнена нормализация до 3НФ. Созданы восемь таблиц, индексы и наполнение данными; разработан набор запросов по таблице 1 задания РГР; реализованы два материализованных представления, два курсора, функция, процедура и два триггера. Обеспечены ссылочная и семантическая целостность, задана точность денежных и временных расчётных полей. Скрипты проверены запуском в контейнере PostgreSQL 15.

---

# СПИСОК ИСПОЛЬЗОВАННЫХ ИСТОЧНИКОВ

- Задание к расчётно-графической работе по дисциплине «Системы управления базами данных» / ОмГТУ, каф. ПМиФИ. — Омск, 2026.
- Темы расчётно-графических работ по дисциплине «Системы управления базами данных» / ОмГТУ, каф. ПМиФИ. — Омск, 2026. — Тема 22.
- Малков, О. Б. Работа с СУБД PostgreSQL : учеб. пособие / О. Б. Малков, М. П. Маркова, М. В. Девятерикова. — Омск : Изд-во ОмГТУ, 2023. — 175 с.
- PostgreSQL 15 Documentation. — URL: https://www.postgresql.org/docs/15/ (дата обращения: 19.12.2026).
