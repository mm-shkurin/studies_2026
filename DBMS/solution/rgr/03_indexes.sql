-- Индексы на FK и часто используемые поля поиска
CREATE INDEX cars_client_id_idx ON cars (client_id);
CREATE INDEX work_orders_car_id_idx ON work_orders (car_id);
CREATE INDEX work_orders_employee_id_idx ON work_orders (employee_id);
CREATE INDEX work_orders_status_idx ON work_orders (status);
CREATE INDEX work_orders_opened_at_idx ON work_orders (opened_at);
CREATE INDEX order_services_service_id_idx ON order_services (service_id);
CREATE INDEX order_parts_part_id_idx ON order_parts (part_id);
CREATE INDEX parts_name_idx ON parts (name);
CREATE INDEX clients_city_idx ON clients (city);
