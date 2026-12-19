"""Generate IDEF1X/ERD PNGs and query-result screenshots for RGR report."""
from __future__ import annotations

import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
IMG = ROOT / "img"
IMG.mkdir(exist_ok=True)


def font(size: int = 14) -> ImageFont.ImageFont:
    for name in (
        r"C:\Windows\Fonts\consola.ttf",
        r"C:\Windows\Fonts\cour.ttf",
        r"C:\Windows\Fonts\arial.ttf",
    ):
        p = Path(name)
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def text_image(lines: list[str], out: Path, title: str | None = None) -> None:
    f = font(14)
    ft = font(15)
    pad = 20
    content = ([title, ""] if title else []) + lines
    widths, heights = [], []
    for line in content:
        bbox = f.getbbox(line if line else " ")
        widths.append(bbox[2] - bbox[0])
        heights.append(bbox[3] - bbox[1] + 5)
    w = min(max(widths + [420]) + pad * 2, 1400)
    h = sum(heights) + pad * 2
    img = Image.new("RGB", (w, h), (248, 249, 251))
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, w - 1, h - 1], outline=(180, 186, 196))
    y = pad
    for i, line in enumerate(content):
        use = ft if i == 0 and title else f
        color = (30, 40, 60) if i == 0 and title else (20, 20, 20)
        draw.text((pad, y), line[:160], fill=color, font=use)
        y += heights[i]
    img.save(out)


def box(draw, xy, title, attrs, f, w: int = 210):
    x, y = xy
    line_h = 18
    h = 28 + line_h * len(attrs) + 10
    draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=(20, 20, 20), width=2)
    draw.rectangle([x, y, x + w, y + 24], fill=(230, 236, 245), outline=(20, 20, 20), width=2)
    draw.text((x + 8, y + 4), title, fill=(0, 0, 0), font=f)
    yy = y + 30
    for a in attrs:
        draw.text((x + 8, yy), a, fill=(0, 0, 0), font=f)
        yy += line_h
    return (x, y, x + w, y + h)


def center(b, side):
    x1, y1, x2, y2 = b
    if side == "r":
        return x2, (y1 + y2) // 2
    if side == "l":
        return x1, (y1 + y2) // 2
    if side == "b":
        return (x1 + x2) // 2, y2
    return (x1 + x2) // 2, y1


def link(draw, a, sa, b, sb):
    draw.line([center(a, sa), center(b, sb)], fill=(40, 40, 40), width=2)


def make_idef1x() -> None:
    f = font(13)
    img = Image.new("RGB", (1100, 820), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    draw.text(
        (20, 12),
        "IDEF1X-схема сущностей автомастерской (для отчёта; черновик draft/idef1x.puml → draw.io)",
        fill=(0, 0, 0),
        font=font(15),
    )
    clients = box(draw, (40, 60), "CLIENTS", ["PK client_id", "full_name", "phone UQ", "email", "city", "registered"], f)
    cars = box(draw, (320, 60), "CARS", ["PK car_id", "FK client_id", "vin UQ", "make/model/year", "license_plate", "mileage_km"], f)
    employees = box(draw, (640, 60), "EMPLOYEES", ["PK employee_id", "full_name", "position", "hire_date", "hourly_rate", "is_active"], f)
    services = box(draw, (40, 320), "SERVICES", ["PK service_id", "name UQ", "category", "base_price", "norm_hours"], f)
    parts = box(draw, (860, 320), "PARTS", ["PK part_id", "sku UQ", "name", "unit_price", "stock_qty"], f)
    wo = box(draw, (400, 300), "WORK_ORDERS", ["PK order_id", "FK car_id", "FK employee_id", "opened/closed", "status", "labor/parts_cost", "discount_pct"], f)
    osvc = box(draw, (200, 560), "ORDER_SERVICES", ["PK(order_id, service_id)", "hours_fact", "price"], f)
    oparts = box(draw, (620, 560), "ORDER_PARTS", ["PK(order_id, part_id)", "quantity", "price"], f)
    link(draw, clients, "r", cars, "l")
    link(draw, cars, "b", wo, "t")
    link(draw, employees, "b", wo, "t")
    link(draw, wo, "b", osvc, "t")
    link(draw, wo, "b", oparts, "t")
    link(draw, services, "r", osvc, "l")
    link(draw, parts, "l", oparts, "r")
    img.save(IMG / "idef1x.png")


def make_erd() -> None:
    f = font(12)
    img = Image.new("RGB", (1180, 860), (255, 255, 255))
    # parts box starts at x=900 with width 250 → canvas 1180 is enough
    draw = ImageDraw.Draw(img)
    draw.text(
        (20, 12),
        "Диаграмма БД autoservice: таблицы и типы PostgreSQL",
        fill=(0, 0, 0),
        font=font(15),
    )
    ew = 250
    clients = box(
        draw, (30, 50), "clients",
        ["client_id integer PK", "full_name varchar(120)", "phone varchar(20) UQ", "email varchar(100)", "city varchar(80)", "registered date"],
        f, ew,
    )
    cars = box(
        draw, (320, 50), "cars",
        ["car_id integer PK", "client_id integer FK", "vin varchar(17) UQ", "make/model varchar(40)", "year integer", "license_plate varchar(15)", "mileage_km integer"],
        f, ew,
    )
    employees = box(
        draw, (860, 50), "employees",
        ["employee_id integer PK", "full_name varchar(120)", "position varchar(60)", "hire_date date", "hourly_rate numeric(8,2)", "is_active boolean"],
        f, ew,
    )
    services = box(
        draw, (30, 340), "services",
        ["service_id integer PK", "name varchar(100) UQ", "category varchar(50)", "base_price numeric(10,2)", "norm_hours numeric(5,2)"],
        f, ew,
    )
    parts = box(
        draw, (900, 340), "parts",
        ["part_id integer PK", "sku varchar(30) UQ", "name varchar(100)", "unit_price numeric(10,2)", "stock_qty integer"],
        f, ew,
    )
    wo = box(
        draw, (400, 320), "work_orders",
        ["order_id integer PK", "car_id integer FK", "employee_id integer FK", "opened_at timestamp", "closed_at timestamp", "status varchar(20)", "labor_cost numeric(12,2)", "parts_cost numeric(12,2)", "discount_pct numeric(5,2)"],
        f, ew,
    )
    osvc = box(
        draw, (200, 620), "order_services",
        ["order_id integer PK/FK", "service_id integer PK/FK", "hours_fact numeric(5,2)", "price numeric(10,2)"],
        f, ew,
    )
    oparts = box(
        draw, (640, 640), "order_parts",
        ["order_id integer PK/FK", "part_id integer PK/FK", "quantity integer", "price numeric(10,2)"],
        f, ew,
    )
    link(draw, clients, "r", cars, "l")
    link(draw, cars, "b", wo, "t")
    link(draw, employees, "b", wo, "t")
    link(draw, wo, "b", osvc, "t")
    link(draw, wo, "b", oparts, "t")
    link(draw, services, "r", osvc, "l")
    link(draw, parts, "l", oparts, "r")
    img.save(IMG / "erd.png")


def psql(sql: str) -> str:
    cmd = [
        "docker", "exec", "-i", "dbms-pg",
        "psql", "-U", "postgres", "-d", "autoservice",
        "-v", "ON_ERROR_STOP=1", "-c", sql,
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (r.stdout or "") + (r.stderr or "")
    if r.returncode != 0:
        raise RuntimeError(out)
    return out


def shot(name: str, sql: str, title: str) -> None:
    lines = psql(sql).replace("\r\n", "\n").strip("\n").split("\n")
    if len(lines) > 35:
        lines = lines[:35] + ["…"]
    text_image(lines, IMG / name, title=title)


def main() -> None:
    make_idef1x()
    make_erd()
    shots = [
        ("q_1a.png", "SELECT client_id, full_name, phone FROM clients WHERE city = 'Омск';", "1A"),
        ("q_1b1.png", "SELECT employee_id, full_name, position, hourly_rate FROM employees WHERE is_active AND hourly_rate > 400 AND NOT (position = 'мастер-приёмщик');", "1B b1"),
        ("q_1b2.png", "SELECT order_id, status, labor_cost, discount_pct FROM work_orders WHERE status = 'done' AND (discount_pct > 0 OR labor_cost >= 5000);", "1B b2"),
        ("q_1b3.png", "SELECT car_id, make, model, year, license_plate FROM cars WHERE make = 'Lada' AND year >= 2016 AND year <= 2020;", "1B b3"),
        ("q_1c.png", "SELECT wo.order_id, c.full_name, car.license_plate, round((wo.labor_cost + wo.parts_cost) * (1 - wo.discount_pct / 100), 2) AS total_due FROM work_orders wo JOIN cars car ON car.car_id = wo.car_id JOIN clients c ON c.client_id = car.client_id WHERE wo.status = 'done' LIMIT 8;", "1C"),
        ("q_1d1.png", "SELECT wo.order_id, wo.status, e.full_name, wo.labor_cost FROM work_orders wo JOIN employees e ON e.employee_id = wo.employee_id WHERE (wo.status = 'open' OR wo.status = 'in_progress') AND e.is_active AND NOT (wo.labor_cost = 0);", "1D d1"),
        ("q_1d2.png", "SELECT wo.order_id, car.make, s.name, os.price FROM work_orders wo JOIN cars car ON car.car_id = wo.car_id JOIN order_services os ON os.order_id = wo.order_id JOIN services s ON s.service_id = os.service_id WHERE car.make = 'Kia' AND wo.status = 'done' AND s.category = 'диагностика';", "1D d2"),
        ("q_1d3.png", "SELECT wo.order_id, c.full_name, car.license_plate, wo.opened_at, wo.labor_cost FROM work_orders wo JOIN cars car ON car.car_id = wo.car_id JOIN clients c ON c.client_id = car.client_id WHERE wo.status = 'done' AND wo.opened_at BETWEEN TIMESTAMP '2025-11-01' AND TIMESTAMP '2025-11-30 23:59:59';", "1D d3 BETWEEN"),
        ("q_1d4.png", "SELECT car.car_id, c.full_name, car.make, car.year FROM cars car JOIN clients c ON c.client_id = car.client_id WHERE car.make <> 'Lada' AND car.year NOT BETWEEN 2020 AND 2022;", "1D d4 NOT BETWEEN"),
        ("q_1d5.png", "SELECT wo.order_id, car.license_plate, e.full_name, wo.status FROM work_orders wo JOIN cars car ON car.car_id = wo.car_id JOIN employees e ON e.employee_id = wo.employee_id WHERE wo.status IN ('open', 'in_progress');", "1D d5 IN"),
        ("q_1d6.png", "SELECT s.name, s.category, os.order_id, os.price FROM services s JOIN order_services os ON os.service_id = s.service_id JOIN work_orders wo ON wo.order_id = os.order_id WHERE s.category NOT IN ('шины', 'подвеска') AND wo.status = 'done' LIMIT 10;", "1D d6 NOT IN"),
        ("q_w1.png", "SELECT e.full_name, wo.order_id, wo.labor_cost, rank() OVER (PARTITION BY e.employee_id ORDER BY wo.labor_cost DESC) AS rnk FROM work_orders wo JOIN employees e ON e.employee_id = wo.employee_id WHERE wo.status = 'done' LIMIT 12;", "W1 rank"),
        ("q_w2.png", "SELECT order_id, opened_at::date, round((labor_cost + parts_cost) * (1 - discount_pct / 100), 2) AS total, sum(round((labor_cost + parts_cost) * (1 - discount_pct / 100), 2)) OVER (ORDER BY opened_at) AS running FROM work_orders WHERE status = 'done';", "W2 running total"),
        ("q_w3.png", "SELECT e.full_name, wo.order_id, wo.labor_cost, round(100.0 * wo.labor_cost / nullif(sum(wo.labor_cost) OVER (PARTITION BY e.employee_id), 0), 2) AS pct FROM work_orders wo JOIN employees e ON e.employee_id = wo.employee_id WHERE wo.status = 'done' LIMIT 12;", "W3 pct"),
        ("q_c1.png", "SELECT car_id, make, model, year, EXTRACT(YEAR FROM CURRENT_DATE)::integer - year AS age_years FROM cars;", "C1 age"),
        ("q_c2.png", "SELECT op.order_id, p.name, op.price, p.unit_price, round((op.price - p.unit_price) * op.quantity, 2) AS line_margin FROM order_parts op JOIN parts p ON p.part_id = op.part_id;", "C2 margin"),
        ("q_a1.png", "SELECT status, count(*) AS cnt FROM work_orders GROUP BY status ORDER BY cnt DESC;", "A1"),
        ("q_a2.png", "SELECT e.full_name, car.make, wo.status, count(*) AS orders_cnt, round(sum(wo.labor_cost), 2) AS labor_sum FROM work_orders wo JOIN employees e ON e.employee_id = wo.employee_id JOIN cars car ON car.car_id = wo.car_id GROUP BY e.full_name, car.make, wo.status HAVING count(*) >= 1 AND sum(wo.labor_cost) >= 2000 ORDER BY e.full_name, car.make, labor_sum DESC;", "A2 HAVING"),
        ("q_s1.png", "SELECT order_id, labor_cost, status FROM work_orders WHERE labor_cost > (SELECT avg(labor_cost) FROM work_orders WHERE status = 'done');", "S1 scalar"),
        ("q_s2.png", "SELECT car_id, make, model, license_plate FROM cars WHERE client_id IN (SELECT client_id FROM clients WHERE city = 'Омск') AND car_id NOT IN (SELECT car_id FROM work_orders WHERE status = 'cancelled');", "S2 IN/NOT IN"),
        ("q_s3.png", "SELECT service_id, name, base_price FROM services WHERE base_price > ANY (SELECT price FROM order_services) AND base_price < ALL (SELECT base_price + 5000 FROM services);", "S3 ANY/ALL"),
        ("q_s4.png", "SELECT c.client_id, c.full_name FROM clients c WHERE EXISTS (SELECT 1 FROM cars car JOIN work_orders wo ON wo.car_id = car.car_id WHERE car.client_id = c.client_id AND wo.status = 'done') AND NOT EXISTS (SELECT 1 FROM cars car JOIN work_orders wo ON wo.car_id = car.car_id WHERE car.client_id = c.client_id AND wo.status = 'open');", "S4 EXISTS"),
        ("q_mv.png", "SELECT * FROM mv_master_revenue ORDER BY total_revenue DESC NULLS LAST;", "MV"),
        ("integrity.png", "DO $$ BEGIN BEGIN INSERT INTO cars VALUES (997,9999,'ZZZZZZZZZZZZZZZZZ','T','Z',2020,'ТЕСТ997',0); EXCEPTION WHEN foreign_key_violation THEN RAISE NOTICE 'OK FK'; END; BEGIN INSERT INTO cars VALUES (996,1,'AAAAAAAAAAAAAAAAA','T','A',2020,'ТЕСТ996',-5); EXCEPTION WHEN check_violation THEN RAISE NOTICE 'OK CHECK'; END; BEGIN INSERT INTO order_parts VALUES (7,6,9999,1); EXCEPTION WHEN raise_exception THEN RAISE NOTICE 'OK TRIGGER oversell'; END; END $$;", "integrity"),
        ("obj_total.png", "SELECT order_total(1);", "order_total"),
        ("obj_mv_parts.png", "SELECT * FROM mv_parts_usage ORDER BY qty_used DESC LIMIT 8;", "mv_parts_usage"),
    ]
    for name, sql, title in shots:
        shot(name, sql, title)
    print("assets:", len(list(IMG.glob('*.png'))))


if __name__ == "__main__":
    main()
