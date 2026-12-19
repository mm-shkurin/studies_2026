-- Ссылочная и семантическая целостность (п. 9): ожидаемые отказы
-- Запускать после 02–04. Сообщения об ошибках — норма для демонстрации.

-- 1) FK: автомобиль с несуществующим клиентом
DO $$
BEGIN
    BEGIN
        INSERT INTO cars (car_id, client_id, vin, make, model, year, license_plate, mileage_km)
        VALUES (999, 9999, 'XXXXXXXXXXXXXXXXX', 'Test', 'X', 2020, 'ТЕСТ999', 0);
        RAISE EXCEPTION 'FAIL: FK client должен был сработать';
    EXCEPTION
        WHEN foreign_key_violation THEN
            RAISE NOTICE 'OK FK: cars.client_id → clients';
    END;
END $$;

-- 2) CHECK: отрицательный пробег
DO $$
BEGIN
    BEGIN
        INSERT INTO cars (car_id, client_id, vin, make, model, year, license_plate, mileage_km)
        VALUES (998, 1, 'YYYYYYYYYYYYYYYYY', 'Test', 'Y', 2020, 'ТЕСТ998', -1);
        RAISE EXCEPTION 'FAIL: CHECK mileage должен был сработать';
    EXCEPTION
        WHEN check_violation THEN
            RAISE NOTICE 'OK CHECK: cars.mileage_km >= 0';
    END;
END $$;

-- 3) CHECK: недопустимый статус заказ-наряда
DO $$
BEGIN
    BEGIN
        INSERT INTO work_orders (order_id, car_id, employee_id, status, complaint)
        VALUES (999, 1, 1, 'broken', 'тест');
        RAISE EXCEPTION 'FAIL: CHECK status должен был сработать';
    EXCEPTION
        WHEN check_violation THEN
            RAISE NOTICE 'OK CHECK: work_orders.status';
    END;
END $$;

-- 4) Триггер: списание больше остатка (после 06_objects.sql)
DO $$
BEGIN
    BEGIN
        INSERT INTO order_parts (order_id, part_id, quantity, price)
        VALUES (7, 6, 9999, 1.00);
        RAISE EXCEPTION 'FAIL: триггер oversell должен был сработать';
    EXCEPTION
        WHEN raise_exception THEN
            RAISE NOTICE 'OK TRIGGER: forbid_oversell';
    END;
END $$;
