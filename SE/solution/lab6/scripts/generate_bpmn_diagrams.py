#!/usr/bin/env python3
"""Generate BPMN 2.0 XML + PNG for SE lab 6 (TaxiPark processes 2–5)."""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

from bpmn_kit import (
    POOL_X,
    cond,
    default_edge_points,
    definitions_open,
    down_then_into,
    render_diagram_png,
    side_mid,
    write_di_plane,
)

ROOT = Path(__file__).resolve().parents[1]
DIAGRAMS = ROOT / "diagrams"
IMG = ROOT / "img"


# ---------------------------------------------------------------------------
# 02 — Выполнение поездки и оценка
# ---------------------------------------------------------------------------

D02_W, D02_H = 2000, 1100
D02_POOL_W = 1920
D02_POOLS = [
    ("participant_passenger_02", "Пассажир", 70, 280),
    ("participant_system_02", "Система заказа", 380, 400),
    ("participant_driver_02", "Водитель", 820, 220),
]

D02_SHAPES: dict[str, tuple[float, float, float, float]] = {
    # Passenger
    "p02_notify": (160, 160, 40, 40),
    "p02_xor": (280, 155, 50, 50),
    "p02_rate": (420, 140, 190, 74),
    "p02_send": (660, 140, 190, 74),
    "p02_end_rated": (900, 160, 40, 40),
    "p02_end_skip": (280, 270, 40, 40),
    # System
    "s02_start": (160, 500, 40, 40),
    "s02_progress": (260, 480, 200, 74),
    "s02_xor_fail": (520, 492, 50, 50),
    "s02_recv_done": (640, 480, 190, 74),
    "s02_complete": (880, 480, 190, 74),
    "s02_notify": (1120, 480, 190, 74),
    "s02_xor_rate": (1380, 492, 50, 50),
    "s02_recv_rate": (1500, 460, 190, 74),
    "s02_end_ok": (1740, 480, 40, 40),
    "s02_end_norate": (1380, 620, 40, 40),
    "s02_end_fail": (520, 650, 40, 40),
    # Driver
    "d02_start": (160, 900, 40, 40),
    "d02_begin": (260, 880, 190, 74),
    "d02_send_start": (500, 880, 190, 74),
    "d02_finish": (740, 880, 190, 74),
    "d02_send_done": (980, 880, 190, 74),
    "d02_end": (1220, 900, 40, 40),
}

D02_FLOWS = [
    ("p02_f1", "p02_notify", "p02_xor"),
    ("p02_f2", "p02_xor", "p02_rate", "Да"),
    ("p02_f3", "p02_rate", "p02_send"),
    ("p02_f4", "p02_send", "p02_end_rated"),
    ("p02_f5", "p02_xor", "p02_end_skip", "Нет"),
    ("s02_f1", "s02_start", "s02_progress"),
    ("s02_f2", "s02_progress", "s02_xor_fail"),
    ("s02_f3", "s02_xor_fail", "s02_recv_done", "Нет"),
    ("s02_f4", "s02_recv_done", "s02_complete"),
    ("s02_f5", "s02_complete", "s02_notify"),
    ("s02_f6", "s02_notify", "s02_xor_rate"),
    ("s02_f7", "s02_xor_rate", "s02_recv_rate", "Да"),
    ("s02_f8", "s02_recv_rate", "s02_end_ok"),
    ("s02_f9", "s02_xor_rate", "s02_end_norate", "Нет"),
    ("s02_f10", "s02_xor_fail", "s02_end_fail", "Да"),
    ("d02_f1", "d02_start", "d02_begin"),
    ("d02_f2", "d02_begin", "d02_send_start"),
    ("d02_f3", "d02_send_start", "d02_finish"),
    ("d02_f4", "d02_finish", "d02_send_done"),
    ("d02_f5", "d02_send_done", "d02_end"),
]

D02_MSG = [
    ("m02_started", "Поездка начата", "d02_send_start", "s02_start"),
    ("m02_completed", "Поездка завершена", "d02_send_done", "s02_recv_done"),
    ("m02_notify", "Уведомление о завершении", "s02_notify", "p02_notify"),
    ("m02_rating", "Оценка поездки", "p02_send", "s02_recv_rate"),
]

D02_NODES = {
    "p02_notify": ("msg_start", "Уведомление о завершении"),
    "p02_xor": ("xor", "Оставить оценку?"),
    "p02_rate": ("user", "Оценить поездку"),
    "p02_send": ("send", "Отправить оценку"),
    "p02_end_rated": ("end", "Оценка отправлена"),
    "p02_end_skip": ("end", "Без оценки"),
    "s02_start": ("msg_start", "Старт поездки"),
    "s02_progress": ("service", "Отметить IN_PROGRESS"),
    "s02_xor_fail": ("xor", "Срыв поездки?"),
    "s02_recv_done": ("receive", "Получить завершение"),
    "s02_complete": ("service", "Отметить COMPLETED"),
    "s02_notify": ("send", "Уведомить пассажира"),
    "s02_xor_rate": ("xor", "Оценка?"),
    "s02_recv_rate": ("receive", "Получить оценку"),
    "s02_end_ok": ("end", "Поездка с оценкой"),
    "s02_end_norate": ("end", "Поездка завершена"),
    "s02_end_fail": ("end", "Поездка не завершена"),
    "d02_start": ("start", "Готов к поездке"),
    "d02_begin": ("user", "Начать поездку"),
    "d02_send_start": ("send", "Сообщить о старте"),
    "d02_finish": ("user", "Завершить поездку"),
    "d02_send_done": ("send", "Сообщить о завершении"),
    "d02_end": ("end", "Поездка окончена"),
}


def d02_edge(src: str, dst: str):
    if src == "p02_xor" and dst == "p02_end_skip":
        return down_then_into(D02_SHAPES, src, dst)
    if src == "s02_xor_fail" and dst == "s02_end_fail":
        return down_then_into(D02_SHAPES, src, dst)
    if src == "s02_xor_rate" and dst == "s02_end_norate":
        return down_then_into(D02_SHAPES, src, dst)
    return default_edge_points(D02_SHAPES, src, dst)


def d02_msg_pts(src: str, dst: str):
    sbox, dbox = D02_SHAPES[src], D02_SHAPES[dst]
    if src == "d02_send_start" and dst == "s02_start":
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], 780), (b[0], 780), b]
    if src == "d02_send_done" and dst == "s02_recv_done":
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], 800), (b[0], 800), b]
    if src == "s02_notify" and dst == "p02_notify":
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], 350), (b[0], 350), b]
    if src == "p02_send" and dst == "s02_recv_rate":
        a, b = side_mid(sbox, "bottom"), side_mid(dbox, "top")
        return [a, (a[0], 370), (b[0], 370), b]
    return default_edge_points(D02_SHAPES, src, dst)


def write_bpmn_02(path: Path) -> None:
    messages = [
        ("msg02_started", "Поездка начата"),
        ("msg02_completed", "Поездка завершена"),
        ("msg02_notify", "Уведомление о завершении"),
        ("msg02_rating", "Оценка поездки"),
    ]
    xml = definitions_open("defs_trip_rating")
    xml += "".join(f'  <b:message id="{mid}" name="{escape(name)}" />\n' for mid, name in messages)
    xml += f'''  <b:process id="p_passenger_02" name="Пассажир" isExecutable="false">
    <b:startEvent id="p02_notify" name="Уведомление о завершении">
      <b:outgoing>p02_f1</b:outgoing>
      <b:messageEventDefinition id="msgdef_p02_notify" messageRef="msg02_notify" />
    </b:startEvent>
    <b:exclusiveGateway id="p02_xor" name="Оставить оценку?" gatewayDirection="Diverging" default="p02_f5">
      <b:incoming>p02_f1</b:incoming><b:outgoing>p02_f2</b:outgoing><b:outgoing>p02_f5</b:outgoing>
    </b:exclusiveGateway>
    <b:userTask id="p02_rate" name="Оценить поездку"><b:incoming>p02_f2</b:incoming><b:outgoing>p02_f3</b:outgoing></b:userTask>
    <b:sendTask id="p02_send" name="Отправить оценку" messageRef="msg02_rating"><b:incoming>p02_f3</b:incoming><b:outgoing>p02_f4</b:outgoing></b:sendTask>
    <b:endEvent id="p02_end_rated" name="Оценка отправлена"><b:incoming>p02_f4</b:incoming></b:endEvent>
    <b:endEvent id="p02_end_skip" name="Без оценки"><b:incoming>p02_f5</b:incoming></b:endEvent>
    <b:sequenceFlow id="p02_f1" sourceRef="p02_notify" targetRef="p02_xor" />
    <b:sequenceFlow id="p02_f2" sourceRef="p02_xor" targetRef="p02_rate" name="Да">{cond('leave_rating = true')}</b:sequenceFlow>
    <b:sequenceFlow id="p02_f3" sourceRef="p02_rate" targetRef="p02_send" />
    <b:sequenceFlow id="p02_f4" sourceRef="p02_send" targetRef="p02_end_rated" />
    <b:sequenceFlow id="p02_f5" sourceRef="p02_xor" targetRef="p02_end_skip" name="Нет" />
  </b:process>
  <b:process id="p_system_02" name="Система заказа" isExecutable="false">
    <b:startEvent id="s02_start" name="Старт поездки">
      <b:outgoing>s02_f1</b:outgoing>
      <b:messageEventDefinition id="msgdef_s02_start" messageRef="msg02_started" />
    </b:startEvent>
    <b:serviceTask id="s02_progress" name="Отметить IN_PROGRESS"><b:incoming>s02_f1</b:incoming><b:outgoing>s02_f2</b:outgoing></b:serviceTask>
    <b:exclusiveGateway id="s02_xor_fail" name="Срыв поездки?" gatewayDirection="Diverging" default="s02_f3">
      <b:incoming>s02_f2</b:incoming><b:outgoing>s02_f3</b:outgoing><b:outgoing>s02_f10</b:outgoing>
    </b:exclusiveGateway>
    <b:receiveTask id="s02_recv_done" name="Получить завершение" messageRef="msg02_completed"><b:incoming>s02_f3</b:incoming><b:outgoing>s02_f4</b:outgoing></b:receiveTask>
    <b:serviceTask id="s02_complete" name="Отметить COMPLETED"><b:incoming>s02_f4</b:incoming><b:outgoing>s02_f5</b:outgoing></b:serviceTask>
    <b:sendTask id="s02_notify" name="Уведомить пассажира" messageRef="msg02_notify"><b:incoming>s02_f5</b:incoming><b:outgoing>s02_f6</b:outgoing></b:sendTask>
    <b:exclusiveGateway id="s02_xor_rate" name="Оценка?" gatewayDirection="Diverging" default="s02_f9">
      <b:incoming>s02_f6</b:incoming><b:outgoing>s02_f7</b:outgoing><b:outgoing>s02_f9</b:outgoing>
    </b:exclusiveGateway>
    <b:receiveTask id="s02_recv_rate" name="Получить оценку" messageRef="msg02_rating"><b:incoming>s02_f7</b:incoming><b:outgoing>s02_f8</b:outgoing></b:receiveTask>
    <b:endEvent id="s02_end_ok" name="Поездка с оценкой"><b:incoming>s02_f8</b:incoming></b:endEvent>
    <b:endEvent id="s02_end_norate" name="Поездка завершена"><b:incoming>s02_f9</b:incoming></b:endEvent>
    <b:endEvent id="s02_end_fail" name="Поездка не завершена"><b:incoming>s02_f10</b:incoming></b:endEvent>
    <b:sequenceFlow id="s02_f1" sourceRef="s02_start" targetRef="s02_progress" />
    <b:sequenceFlow id="s02_f2" sourceRef="s02_progress" targetRef="s02_xor_fail" />
    <b:sequenceFlow id="s02_f3" sourceRef="s02_xor_fail" targetRef="s02_recv_done" name="Нет" />
    <b:sequenceFlow id="s02_f4" sourceRef="s02_recv_done" targetRef="s02_complete" />
    <b:sequenceFlow id="s02_f5" sourceRef="s02_complete" targetRef="s02_notify" />
    <b:sequenceFlow id="s02_f6" sourceRef="s02_notify" targetRef="s02_xor_rate" />
    <b:sequenceFlow id="s02_f7" sourceRef="s02_xor_rate" targetRef="s02_recv_rate" name="Да">{cond('rating_expected = true')}</b:sequenceFlow>
    <b:sequenceFlow id="s02_f8" sourceRef="s02_recv_rate" targetRef="s02_end_ok" />
    <b:sequenceFlow id="s02_f9" sourceRef="s02_xor_rate" targetRef="s02_end_norate" name="Нет" />
    <b:sequenceFlow id="s02_f10" sourceRef="s02_xor_fail" targetRef="s02_end_fail" name="Да">{cond('trip_disrupted = true')}</b:sequenceFlow>
  </b:process>
  <b:process id="p_driver_02" name="Водитель" isExecutable="false">
    <b:startEvent id="d02_start" name="Готов к поездке"><b:outgoing>d02_f1</b:outgoing></b:startEvent>
    <b:userTask id="d02_begin" name="Начать поездку"><b:incoming>d02_f1</b:incoming><b:outgoing>d02_f2</b:outgoing></b:userTask>
    <b:sendTask id="d02_send_start" name="Сообщить о старте" messageRef="msg02_started"><b:incoming>d02_f2</b:incoming><b:outgoing>d02_f3</b:outgoing></b:sendTask>
    <b:userTask id="d02_finish" name="Завершить поездку"><b:incoming>d02_f3</b:incoming><b:outgoing>d02_f4</b:outgoing></b:userTask>
    <b:sendTask id="d02_send_done" name="Сообщить о завершении" messageRef="msg02_completed"><b:incoming>d02_f4</b:incoming><b:outgoing>d02_f5</b:outgoing></b:sendTask>
    <b:endEvent id="d02_end" name="Поездка окончена"><b:incoming>d02_f5</b:incoming></b:endEvent>
    <b:sequenceFlow id="d02_f1" sourceRef="d02_start" targetRef="d02_begin" />
    <b:sequenceFlow id="d02_f2" sourceRef="d02_begin" targetRef="d02_send_start" />
    <b:sequenceFlow id="d02_f3" sourceRef="d02_send_start" targetRef="d02_finish" />
    <b:sequenceFlow id="d02_f4" sourceRef="d02_finish" targetRef="d02_send_done" />
    <b:sequenceFlow id="d02_f5" sourceRef="d02_send_done" targetRef="d02_end" />
  </b:process>
  <b:collaboration id="collab_trip_rating" name="Выполнение поездки и оценка">
    <b:participant id="participant_passenger_02" name="Пассажир" processRef="p_passenger_02" />
    <b:participant id="participant_system_02" name="Система заказа" processRef="p_system_02" />
    <b:participant id="participant_driver_02" name="Водитель" processRef="p_driver_02" />
    <b:messageFlow id="m02_started" name="Поездка начата" sourceRef="d02_send_start" targetRef="s02_start" messageRef="msg02_started" />
    <b:messageFlow id="m02_completed" name="Поездка завершена" sourceRef="d02_send_done" targetRef="s02_recv_done" messageRef="msg02_completed" />
    <b:messageFlow id="m02_notify" name="Уведомление о завершении" sourceRef="s02_notify" targetRef="p02_notify" messageRef="msg02_notify" />
    <b:messageFlow id="m02_rating" name="Оценка поездки" sourceRef="p02_send" targetRef="s02_recv_rate" messageRef="msg02_rating" />
  </b:collaboration>
'''
    xml += write_di_plane(
        diagram_id="diagram_trip_rating",
        plane_id="plane_trip_rating",
        collab_id="collab_trip_rating",
        pools=D02_POOLS,
        pool_w=D02_POOL_W,
        shapes=D02_SHAPES,
        flows=D02_FLOWS,
        msg_flows=D02_MSG,
        edge_points_fn=d02_edge,
        message_points_fn=d02_msg_pts,
        nodes=D02_NODES,
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(xml, encoding="utf-8")


# ---------------------------------------------------------------------------
# 03 — Отмена заказа
# ---------------------------------------------------------------------------

D03_W, D03_H = 2300, 1200
D03_POOL_W = 2220
D03_POOLS = [
    ("participant_passenger_03", "Пассажир", 70, 260),
    ("participant_system_03", "Система заказа", 360, 520),
    ("participant_payment_03", "Платёжный провайдер", 920, 220),
]

D03_SHAPES: dict[str, tuple[float, float, float, float]] = {
    # Passenger
    "p03_start": (160, 150, 40, 40),
    "p03_cancel": (260, 130, 190, 74),
    "p03_send": (500, 130, 190, 74),
    "p03_end_wait": (740, 150, 40, 40),
    "p03_notify": (1180, 150, 40, 40),
    "p03_read": (1280, 130, 190, 74),
    "p03_end": (1540, 150, 40, 40),
    # System
    "s03_start": (260, 480, 40, 40),
    "s03_status": (360, 460, 200, 74),
    "s03_xor_status": (620, 472, 50, 50),
    # DRIVER_HELD → CANCELLED_EXPIRED
    "s03_rel_hold": (740, 400, 190, 74),
    "s03_notify_hold": (980, 400, 190, 74),
    "s03_end_hold": (1220, 420, 40, 40),
    # PAID_ASSIGNED → refund only if canRefund
    "s03_xor_refund": (740, 560, 50, 50),
    "s03_refund_req": (860, 540, 190, 74),
    "s03_refund_recv": (1100, 540, 190, 74),
    "s03_rel_paid": (1340, 540, 190, 74),
    "s03_notify_paid": (1580, 540, 190, 74),
    "s03_end_refunded": (1820, 560, 40, 40),
    # IN_PROGRESS / terminals / canRefund=false → отказ (default)
    "s03_refuse": (740, 720, 200, 74),
    "s03_end_refuse": (1000, 740, 40, 40),
    # Payment
    "pay03_start": (860, 1000, 40, 40),
    "pay03_run": (960, 980, 190, 74),
    "pay03_send": (1200, 980, 190, 74),
    "pay03_end": (1440, 1000, 40, 40),
}

D03_FLOWS = [
    ("p03_f1", "p03_start", "p03_cancel"),
    ("p03_f2", "p03_cancel", "p03_send"),
    ("p03_f3", "p03_send", "p03_end_wait"),
    ("p03_f4", "p03_notify", "p03_read"),
    ("p03_f5", "p03_read", "p03_end"),
    ("s03_f1", "s03_start", "s03_status"),
    ("s03_f2", "s03_status", "s03_xor_status"),
    ("s03_f3", "s03_xor_status", "s03_rel_hold", "DRIVER_HELD"),
    ("s03_f4", "s03_rel_hold", "s03_notify_hold"),
    ("s03_f5", "s03_notify_hold", "s03_end_hold"),
    ("s03_f6", "s03_xor_status", "s03_xor_refund", "PAID_ASSIGNED"),
    ("s03_f7", "s03_xor_refund", "s03_refund_req", "Да"),
    ("s03_f8", "s03_refund_req", "s03_refund_recv"),
    ("s03_f9", "s03_refund_recv", "s03_rel_paid"),
    ("s03_f10", "s03_rel_paid", "s03_notify_paid"),
    ("s03_f11", "s03_notify_paid", "s03_end_refunded"),
    ("s03_f12", "s03_xor_refund", "s03_refuse", "Нет"),
    ("s03_f15", "s03_xor_status", "s03_refuse", "иначе"),
    ("s03_f16", "s03_refuse", "s03_end_refuse"),
    ("pay03_f1", "pay03_start", "pay03_run"),
    ("pay03_f2", "pay03_run", "pay03_send"),
    ("pay03_f3", "pay03_send", "pay03_end"),
]

D03_MSG = [
    ("m03_cancel", "Запрос отмены", "p03_send", "s03_start"),
    ("m03_refund", "Запрос возврата", "s03_refund_req", "pay03_start"),
    ("m03_refund_res", "Результат возврата", "pay03_send", "s03_refund_recv"),
    ("m03_notify_hold", "Уведомление об отмене", "s03_notify_hold", "p03_notify"),
    ("m03_notify_paid", "Уведомление об отмене", "s03_notify_paid", "p03_notify"),
    ("m03_refuse", "Отказ в отмене", "s03_refuse", "p03_notify"),
]

D03_NODES = {
    "p03_start": ("start", "Обращение"),
    "p03_cancel": ("user", "Запросить отмену"),
    "p03_send": ("send", "Передать запрос отмены"),
    "p03_end_wait": ("end", "Ожидание ответа"),
    "p03_notify": ("msg_start", "Уведомление"),
    "p03_read": ("user", "Ознакомиться с результатом"),
    "p03_end": ("end", "Отмена обработана"),
    "s03_start": ("msg_start", "Запрос отмены получен"),
    "s03_status": ("service", "Определить статус заказа"),
    "s03_xor_status": ("xor", "Статус заказа?"),
    "s03_rel_hold": ("service", "Снять удержание водителя"),
    "s03_notify_hold": ("send", "Уведомить об отмене"),
    "s03_end_hold": ("end", "CANCELLED_EXPIRED"),
    "s03_xor_refund": ("xor", "Возможен возврат?"),
    "s03_refund_req": ("send", "Запросить возврат"),
    "s03_refund_recv": ("receive", "Получить результат возврата"),
    "s03_rel_paid": ("service", "Освободить водителя"),
    "s03_notify_paid": ("send", "Уведомить об отмене"),
    "s03_end_refunded": ("end", "REFUNDED"),
    "s03_refuse": ("send", "Отказать в отмене"),
    "s03_end_refuse": ("end", "Отказ в отмене"),
    "pay03_start": ("msg_start", "Запрос возврата"),
    "pay03_run": ("service", "Выполнить возврат"),
    "pay03_send": ("send", "Вернуть результат"),
    "pay03_end": ("end", "Возврат обработан"),
}


def d03_edge(src: str, dst: str):
    sbox, dbox = D03_SHAPES[src], D03_SHAPES[dst]
    if src == "s03_xor_status" and dst == "s03_rel_hold":
        top, left = side_mid(sbox, "top"), side_mid(dbox, "left")
        return [top, (top[0], left[1]), left]
    if src == "s03_xor_status" and dst == "s03_xor_refund":
        return default_edge_points(D03_SHAPES, src, dst)
    if src == "s03_xor_status" and dst == "s03_refuse":
        return down_then_into(D03_SHAPES, src, dst)
    if src == "s03_xor_refund" and dst == "s03_refuse":
        return down_then_into(D03_SHAPES, src, dst)
    return default_edge_points(D03_SHAPES, src, dst)


def d03_msg_pts(src: str, dst: str):
    sbox, dbox = D03_SHAPES[src], D03_SHAPES[dst]
    if src == "p03_send" and dst == "s03_start":
        a, b = side_mid(sbox, "bottom"), side_mid(dbox, "top")
        return [a, (a[0], 340), (b[0], 340), b]
    if src == "s03_refund_req" and dst == "pay03_start":
        a, b = side_mid(sbox, "bottom"), side_mid(dbox, "top")
        return [a, (a[0], 900), (b[0], 900), b]
    if src == "pay03_send" and dst == "s03_refund_recv":
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], 920), (b[0], 920), b]
    if dst == "p03_notify":
        # stagger corridors so notify labels do not stack
        corridor = {"s03_notify_hold": 320, "s03_notify_paid": 340, "s03_refuse": 360}.get(src, 340)
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], corridor), (b[0], corridor), b]
    return default_edge_points(D03_SHAPES, src, dst)


def write_bpmn_03(path: Path) -> None:
    messages = [
        ("msg03_cancel", "Запрос отмены"),
        ("msg03_refund", "Запрос возврата"),
        ("msg03_refund_res", "Результат возврата"),
        ("msg03_notify", "Уведомление пассажиру"),
    ]
    xml = definitions_open("defs_cancel_order")
    xml += "".join(f'  <b:message id="{mid}" name="{escape(name)}" />\n' for mid, name in messages)
    xml += f'''  <b:process id="p_passenger_03" name="Пассажир" isExecutable="false">
    <b:startEvent id="p03_start" name="Обращение"><b:outgoing>p03_f1</b:outgoing></b:startEvent>
    <b:userTask id="p03_cancel" name="Запросить отмену"><b:incoming>p03_f1</b:incoming><b:outgoing>p03_f2</b:outgoing></b:userTask>
    <b:sendTask id="p03_send" name="Передать запрос отмены" messageRef="msg03_cancel"><b:incoming>p03_f2</b:incoming><b:outgoing>p03_f3</b:outgoing></b:sendTask>
    <b:endEvent id="p03_end_wait" name="Ожидание ответа"><b:incoming>p03_f3</b:incoming></b:endEvent>
    <b:startEvent id="p03_notify" name="Уведомление">
      <b:outgoing>p03_f4</b:outgoing>
      <b:messageEventDefinition id="msgdef_p03_notify" messageRef="msg03_notify" />
    </b:startEvent>
    <b:userTask id="p03_read" name="Ознакомиться с результатом"><b:incoming>p03_f4</b:incoming><b:outgoing>p03_f5</b:outgoing></b:userTask>
    <b:endEvent id="p03_end" name="Отмена обработана"><b:incoming>p03_f5</b:incoming></b:endEvent>
    <b:sequenceFlow id="p03_f1" sourceRef="p03_start" targetRef="p03_cancel" />
    <b:sequenceFlow id="p03_f2" sourceRef="p03_cancel" targetRef="p03_send" />
    <b:sequenceFlow id="p03_f3" sourceRef="p03_send" targetRef="p03_end_wait" />
    <b:sequenceFlow id="p03_f4" sourceRef="p03_notify" targetRef="p03_read" />
    <b:sequenceFlow id="p03_f5" sourceRef="p03_read" targetRef="p03_end" />
  </b:process>
  <b:process id="p_system_03" name="Система заказа" isExecutable="false">
    <b:startEvent id="s03_start" name="Запрос отмены получен">
      <b:outgoing>s03_f1</b:outgoing>
      <b:messageEventDefinition id="msgdef_s03_start" messageRef="msg03_cancel" />
    </b:startEvent>
    <b:serviceTask id="s03_status" name="Определить статус заказа"><b:incoming>s03_f1</b:incoming><b:outgoing>s03_f2</b:outgoing></b:serviceTask>
    <b:exclusiveGateway id="s03_xor_status" name="Статус заказа?" gatewayDirection="Diverging" default="s03_f15">
      <b:incoming>s03_f2</b:incoming>
      <b:outgoing>s03_f3</b:outgoing><b:outgoing>s03_f6</b:outgoing><b:outgoing>s03_f15</b:outgoing>
    </b:exclusiveGateway>
    <b:serviceTask id="s03_rel_hold" name="Снять удержание водителя"><b:incoming>s03_f3</b:incoming><b:outgoing>s03_f4</b:outgoing></b:serviceTask>
    <b:sendTask id="s03_notify_hold" name="Уведомить об отмене" messageRef="msg03_notify"><b:incoming>s03_f4</b:incoming><b:outgoing>s03_f5</b:outgoing></b:sendTask>
    <b:endEvent id="s03_end_hold" name="CANCELLED_EXPIRED"><b:incoming>s03_f5</b:incoming></b:endEvent>
    <b:exclusiveGateway id="s03_xor_refund" name="Возможен возврат?" gatewayDirection="Diverging" default="s03_f12">
      <b:incoming>s03_f6</b:incoming><b:outgoing>s03_f7</b:outgoing><b:outgoing>s03_f12</b:outgoing>
    </b:exclusiveGateway>
    <b:sendTask id="s03_refund_req" name="Запросить возврат" messageRef="msg03_refund"><b:incoming>s03_f7</b:incoming><b:outgoing>s03_f8</b:outgoing></b:sendTask>
    <b:receiveTask id="s03_refund_recv" name="Получить результат возврата" messageRef="msg03_refund_res"><b:incoming>s03_f8</b:incoming><b:outgoing>s03_f9</b:outgoing></b:receiveTask>
    <b:serviceTask id="s03_rel_paid" name="Освободить водителя"><b:incoming>s03_f9</b:incoming><b:outgoing>s03_f10</b:outgoing></b:serviceTask>
    <b:sendTask id="s03_notify_paid" name="Уведомить об отмене" messageRef="msg03_notify"><b:incoming>s03_f10</b:incoming><b:outgoing>s03_f11</b:outgoing></b:sendTask>
    <b:endEvent id="s03_end_refunded" name="REFUNDED"><b:incoming>s03_f11</b:incoming></b:endEvent>
    <b:sendTask id="s03_refuse" name="Отказать в отмене" messageRef="msg03_notify"><b:incoming>s03_f12</b:incoming><b:incoming>s03_f15</b:incoming><b:outgoing>s03_f16</b:outgoing></b:sendTask>
    <b:endEvent id="s03_end_refuse" name="Отказ в отмене"><b:incoming>s03_f16</b:incoming></b:endEvent>
    <b:sequenceFlow id="s03_f1" sourceRef="s03_start" targetRef="s03_status" />
    <b:sequenceFlow id="s03_f2" sourceRef="s03_status" targetRef="s03_xor_status" />
    <b:sequenceFlow id="s03_f3" sourceRef="s03_xor_status" targetRef="s03_rel_hold" name="DRIVER_HELD">{cond('status = DRIVER_HELD')}</b:sequenceFlow>
    <b:sequenceFlow id="s03_f4" sourceRef="s03_rel_hold" targetRef="s03_notify_hold" />
    <b:sequenceFlow id="s03_f5" sourceRef="s03_notify_hold" targetRef="s03_end_hold" />
    <b:sequenceFlow id="s03_f6" sourceRef="s03_xor_status" targetRef="s03_xor_refund" name="PAID_ASSIGNED">{cond('status = PAID_ASSIGNED')}</b:sequenceFlow>
    <b:sequenceFlow id="s03_f7" sourceRef="s03_xor_refund" targetRef="s03_refund_req" name="Да">{cond('can_refund = true')}</b:sequenceFlow>
    <b:sequenceFlow id="s03_f8" sourceRef="s03_refund_req" targetRef="s03_refund_recv" />
    <b:sequenceFlow id="s03_f9" sourceRef="s03_refund_recv" targetRef="s03_rel_paid" />
    <b:sequenceFlow id="s03_f10" sourceRef="s03_rel_paid" targetRef="s03_notify_paid" />
    <b:sequenceFlow id="s03_f11" sourceRef="s03_notify_paid" targetRef="s03_end_refunded" />
    <b:sequenceFlow id="s03_f12" sourceRef="s03_xor_refund" targetRef="s03_refuse" name="Нет" />
    <b:sequenceFlow id="s03_f15" sourceRef="s03_xor_status" targetRef="s03_refuse" name="иначе" />
    <b:sequenceFlow id="s03_f16" sourceRef="s03_refuse" targetRef="s03_end_refuse" />
  </b:process>
  <b:process id="p_payment_03" name="Платёжный провайдер" isExecutable="false">
    <b:startEvent id="pay03_start" name="Запрос возврата">
      <b:outgoing>pay03_f1</b:outgoing>
      <b:messageEventDefinition id="msgdef_pay03_start" messageRef="msg03_refund" />
    </b:startEvent>
    <b:serviceTask id="pay03_run" name="Выполнить возврат"><b:incoming>pay03_f1</b:incoming><b:outgoing>pay03_f2</b:outgoing></b:serviceTask>
    <b:sendTask id="pay03_send" name="Вернуть результат" messageRef="msg03_refund_res"><b:incoming>pay03_f2</b:incoming><b:outgoing>pay03_f3</b:outgoing></b:sendTask>
    <b:endEvent id="pay03_end" name="Возврат обработан"><b:incoming>pay03_f3</b:incoming></b:endEvent>
    <b:sequenceFlow id="pay03_f1" sourceRef="pay03_start" targetRef="pay03_run" />
    <b:sequenceFlow id="pay03_f2" sourceRef="pay03_run" targetRef="pay03_send" />
    <b:sequenceFlow id="pay03_f3" sourceRef="pay03_send" targetRef="pay03_end" />
  </b:process>
  <b:collaboration id="collab_cancel_order" name="Отмена заказа">
    <b:participant id="participant_passenger_03" name="Пассажир" processRef="p_passenger_03" />
    <b:participant id="participant_system_03" name="Система заказа" processRef="p_system_03" />
    <b:participant id="participant_payment_03" name="Платёжный провайдер" processRef="p_payment_03" />
    <b:messageFlow id="m03_cancel" name="Запрос отмены" sourceRef="p03_send" targetRef="s03_start" messageRef="msg03_cancel" />
    <b:messageFlow id="m03_refund" name="Запрос возврата" sourceRef="s03_refund_req" targetRef="pay03_start" messageRef="msg03_refund" />
    <b:messageFlow id="m03_refund_res" name="Результат возврата" sourceRef="pay03_send" targetRef="s03_refund_recv" messageRef="msg03_refund_res" />
    <b:messageFlow id="m03_notify_hold" name="Уведомление об отмене" sourceRef="s03_notify_hold" targetRef="p03_notify" messageRef="msg03_notify" />
    <b:messageFlow id="m03_notify_paid" name="Уведомление об отмене" sourceRef="s03_notify_paid" targetRef="p03_notify" messageRef="msg03_notify" />
    <b:messageFlow id="m03_refuse" name="Отказ в отмене" sourceRef="s03_refuse" targetRef="p03_notify" messageRef="msg03_notify" />
  </b:collaboration>
'''
    xml += write_di_plane(
        diagram_id="diagram_cancel_order",
        plane_id="plane_cancel_order",
        collab_id="collab_cancel_order",
        pools=D03_POOLS,
        pool_w=D03_POOL_W,
        shapes=D03_SHAPES,
        flows=D03_FLOWS,
        msg_flows=D03_MSG,
        edge_points_fn=d03_edge,
        message_points_fn=d03_msg_pts,
        nodes=D03_NODES,
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(xml, encoding="utf-8")


# ---------------------------------------------------------------------------
# 04 — Диспетчерский заказ
# ---------------------------------------------------------------------------

D04_W, D04_H = 2200, 1180
D04_POOL_W = 2120
D04_POOLS = [
    ("participant_dispatcher_04", "Диспетчер", 80, 300),
    ("participant_system_04", "Система заказа", 420, 420),
    ("participant_payment_04", "Платёжный провайдер", 880, 240),
]

D04_SHAPES: dict[str, tuple[float, float, float, float]] = {
    # Dispatcher
    "d04_start": (160, 180, 40, 40),
    "d04_route": (250, 160, 190, 74),
    "d04_send": (490, 160, 190, 74),
    "d04_end_sent": (730, 180, 40, 40),
    "d04_notify": (1180, 180, 40, 40),
    "d04_tell": (1280, 160, 200, 74),
    "d04_end": (1540, 180, 40, 40),
    # System (lab5-like)
    "s04_start": (250, 560, 40, 40),
    "s04_search": (340, 540, 190, 74),
    "s04_found": (580, 552, 50, 50),
    "s04_hold": (700, 520, 200, 74),
    "s04_price": (950, 520, 190, 74),
    "s04_pay_req": (1190, 520, 190, 74),
    "s04_ebg": (1410, 532, 50, 50),
    "s04_pay_recv": (1520, 500, 180, 74),
    "s04_timeout": (1520, 620, 40, 40),
    "s04_paid": (1750, 512, 50, 50),
    "s04_assign": (1860, 480, 190, 74),
    "s04_confirm": (1860, 590, 190, 74),
    "s04_ok": (2090, 505, 40, 40),
    "s04_refuse_search": (580, 700, 200, 74),
    "s04_end_search": (840, 720, 40, 40),
    "s04_release": (1690, 700, 200, 74),
    "s04_refuse_pay": (1940, 700, 160, 74),
    "s04_end_pay": (2090, 720, 40, 40),
    # Payment
    "pay04_start": (1190, 970, 40, 40),
    "pay04_run": (1280, 950, 190, 74),
    "pay04_send": (1520, 950, 190, 74),
    "pay04_end": (1760, 970, 40, 40),
}

D04_FLOWS = [
    ("d04_f1", "d04_start", "d04_route"),
    ("d04_f2", "d04_route", "d04_send"),
    ("d04_f3", "d04_send", "d04_end_sent"),
    ("d04_f4", "d04_notify", "d04_tell"),
    ("d04_f5", "d04_tell", "d04_end"),
    ("s04_f1", "s04_start", "s04_search"),
    ("s04_f2", "s04_search", "s04_found"),
    ("s04_f3", "s04_found", "s04_hold", "Да"),
    ("s04_f4", "s04_hold", "s04_price"),
    ("s04_f5", "s04_price", "s04_pay_req"),
    ("s04_f6", "s04_pay_req", "s04_ebg"),
    ("s04_f6a", "s04_ebg", "s04_pay_recv", "ответ"),
    ("s04_f6b", "s04_ebg", "s04_timeout", "TTL"),
    ("s04_f7", "s04_pay_recv", "s04_paid"),
    ("s04_f8", "s04_paid", "s04_assign", "Да"),
    ("s04_f9", "s04_assign", "s04_confirm"),
    ("s04_f10", "s04_confirm", "s04_ok"),
    ("s04_f11", "s04_found", "s04_refuse_search", "Нет"),
    ("s04_f12", "s04_refuse_search", "s04_end_search"),
    ("s04_f13", "s04_paid", "s04_release", "Нет"),
    ("s04_f13t", "s04_timeout", "s04_release"),
    ("s04_f14", "s04_release", "s04_refuse_pay"),
    ("s04_f15", "s04_refuse_pay", "s04_end_pay"),
    ("pay04_f1", "pay04_start", "pay04_run"),
    ("pay04_f2", "pay04_run", "pay04_send"),
    ("pay04_f3", "pay04_send", "pay04_end"),
]

D04_MSG = [
    ("m04_request", "Запрос поездки", "d04_send", "s04_start"),
    ("m04_pay", "Запрос оплаты", "s04_pay_req", "pay04_start"),
    ("m04_pay_res", "Результат оплаты", "pay04_send", "s04_pay_recv"),
    ("m04_notify", "Уведомление", "s04_confirm", "d04_notify"),
    ("m04_refuse_search", "Отказ поиска", "s04_refuse_search", "d04_notify"),
    ("m04_refuse_pay", "Отказ оплаты", "s04_refuse_pay", "d04_notify"),
]

D04_NODES = {
    "d04_start": ("start", "Звонок пассажира"),
    "d04_route": ("user", "Ввести маршрут"),
    "d04_send": ("send", "Передать запрос"),
    "d04_end_sent": ("end", "Запрос передан"),
    "d04_notify": ("msg_start", "Уведомление"),
    "d04_tell": ("user", "Сообщить пассажиру"),
    "d04_end": ("end", "Пассажир уведомлён"),
    "s04_start": ("msg_start", "Запрос получен"),
    "s04_search": ("service", "Найти свободных водителей"),
    "s04_found": ("xor", "Водители найдены?"),
    "s04_hold": ("service", "Создать заказ и удержать водителя"),
    "s04_price": ("service", "Рассчитать стоимость"),
    "s04_pay_req": ("send", "Запросить оплату"),
    "s04_ebg": ("ebg", "Ждать ответ или TTL"),
    "s04_pay_recv": ("receive", "Получить результат оплаты"),
    "s04_timeout": ("timer", "Истёк TTL hold"),
    "s04_paid": ("xor", "Оплата успешна?"),
    "s04_assign": ("service", "Назначить водителя"),
    "s04_confirm": ("send", "Подтвердить заказ"),
    "s04_ok": ("end", "Заказ подтверждён"),
    "s04_refuse_search": ("send", "Сообщить об отказе поиска"),
    "s04_end_search": ("end", "Отказ поиска"),
    "s04_release": ("service", "Снять удержание водителя"),
    "s04_refuse_pay": ("send", "Сообщить об отказе оплаты"),
    "s04_end_pay": ("end", "Отказ оплаты"),
    "pay04_start": ("msg_start", "Запрос оплаты"),
    "pay04_run": ("service", "Провести платёж"),
    "pay04_send": ("send", "Вернуть результат"),
    "pay04_end": ("end", "Платёж обработан"),
}


def d04_edge(src: str, dst: str):
    sbox, dbox = D04_SHAPES[src], D04_SHAPES[dst]
    if src == "s04_found" and dst == "s04_refuse_search":
        return down_then_into(D04_SHAPES, src, dst)
    if src == "s04_paid" and dst == "s04_release":
        return down_then_into(D04_SHAPES, src, dst)
    if src == "s04_ebg" and dst == "s04_timeout":
        return down_then_into(D04_SHAPES, src, dst)
    if src == "s04_timeout" and dst == "s04_release":
        right, top = side_mid(sbox, "right"), side_mid(dbox, "top")
        return [right, (top[0], right[1]), top]
    if src == "s04_confirm" and dst == "s04_ok":
        right, left = side_mid(sbox, "right"), side_mid(dbox, "left")
        return [right, (left[0], right[1]), (left[0], left[1])]
    return default_edge_points(D04_SHAPES, src, dst)


def d04_msg_pts(src: str, dst: str):
    sbox, dbox = D04_SHAPES[src], D04_SHAPES[dst]
    if src == "d04_send" and dst == "s04_start":
        a, b = side_mid(sbox, "bottom"), side_mid(dbox, "top")
        return [a, (a[0], 400), (b[0], 400), b]
    if src == "s04_pay_req" and dst == "pay04_start":
        a, b = side_mid(sbox, "bottom"), side_mid(dbox, "top")
        return [a, (a[0], 860), (b[0], 860), b]
    if src == "pay04_send" and dst == "s04_pay_recv":
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], 880), (b[0], 880), b]
    if dst == "d04_notify":
        corridor = {"s04_confirm": 380, "s04_refuse_search": 400, "s04_refuse_pay": 420}.get(src, 400)
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], corridor), (b[0], corridor), b]
    return default_edge_points(D04_SHAPES, src, dst)


def write_bpmn_04(path: Path) -> None:
    messages = [
        ("msg04_request", "Запрос поездки"),
        ("msg04_pay", "Запрос оплаты"),
        ("msg04_pay_res", "Результат оплаты"),
        ("msg04_notify", "Уведомление диспетчеру"),
    ]
    xml = definitions_open("defs_dispatcher_order")
    xml += "".join(f'  <b:message id="{mid}" name="{escape(name)}" />\n' for mid, name in messages)
    xml += f'''  <b:process id="p_dispatcher_04" name="Диспетчер" isExecutable="false">
    <b:startEvent id="d04_start" name="Звонок пассажира"><b:outgoing>d04_f1</b:outgoing></b:startEvent>
    <b:userTask id="d04_route" name="Ввести маршрут"><b:incoming>d04_f1</b:incoming><b:outgoing>d04_f2</b:outgoing></b:userTask>
    <b:sendTask id="d04_send" name="Передать запрос" messageRef="msg04_request"><b:incoming>d04_f2</b:incoming><b:outgoing>d04_f3</b:outgoing></b:sendTask>
    <b:endEvent id="d04_end_sent" name="Запрос передан"><b:incoming>d04_f3</b:incoming></b:endEvent>
    <b:startEvent id="d04_notify" name="Уведомление">
      <b:outgoing>d04_f4</b:outgoing>
      <b:messageEventDefinition id="msgdef_d04_notify" messageRef="msg04_notify" />
    </b:startEvent>
    <b:userTask id="d04_tell" name="Сообщить пассажиру"><b:incoming>d04_f4</b:incoming><b:outgoing>d04_f5</b:outgoing></b:userTask>
    <b:endEvent id="d04_end" name="Пассажир уведомлён"><b:incoming>d04_f5</b:incoming></b:endEvent>
    <b:sequenceFlow id="d04_f1" sourceRef="d04_start" targetRef="d04_route" />
    <b:sequenceFlow id="d04_f2" sourceRef="d04_route" targetRef="d04_send" />
    <b:sequenceFlow id="d04_f3" sourceRef="d04_send" targetRef="d04_end_sent" />
    <b:sequenceFlow id="d04_f4" sourceRef="d04_notify" targetRef="d04_tell" />
    <b:sequenceFlow id="d04_f5" sourceRef="d04_tell" targetRef="d04_end" />
  </b:process>
  <b:process id="p_system_04" name="Система заказа" isExecutable="false">
    <b:startEvent id="s04_start" name="Запрос получен">
      <b:outgoing>s04_f1</b:outgoing>
      <b:messageEventDefinition id="msgdef_s04_start" messageRef="msg04_request" />
    </b:startEvent>
    <b:serviceTask id="s04_search" name="Найти свободных водителей"><b:incoming>s04_f1</b:incoming><b:outgoing>s04_f2</b:outgoing></b:serviceTask>
    <b:exclusiveGateway id="s04_found" name="Водители найдены?" gatewayDirection="Diverging" default="s04_f11">
      <b:incoming>s04_f2</b:incoming><b:outgoing>s04_f3</b:outgoing><b:outgoing>s04_f11</b:outgoing>
    </b:exclusiveGateway>
    <b:serviceTask id="s04_hold" name="Создать заказ и удержать водителя"><b:incoming>s04_f3</b:incoming><b:outgoing>s04_f4</b:outgoing></b:serviceTask>
    <b:serviceTask id="s04_price" name="Рассчитать стоимость"><b:incoming>s04_f4</b:incoming><b:outgoing>s04_f5</b:outgoing></b:serviceTask>
    <b:sendTask id="s04_pay_req" name="Запросить оплату" messageRef="msg04_pay"><b:incoming>s04_f5</b:incoming><b:outgoing>s04_f6</b:outgoing></b:sendTask>
    <b:eventBasedGateway id="s04_ebg" name="Ждать ответ или TTL" gatewayDirection="Diverging">
      <b:incoming>s04_f6</b:incoming><b:outgoing>s04_f6a</b:outgoing><b:outgoing>s04_f6b</b:outgoing>
    </b:eventBasedGateway>
    <b:receiveTask id="s04_pay_recv" name="Получить результат оплаты" messageRef="msg04_pay_res"><b:incoming>s04_f6a</b:incoming><b:outgoing>s04_f7</b:outgoing></b:receiveTask>
    <b:intermediateCatchEvent id="s04_timeout" name="Истёк TTL hold">
      <b:incoming>s04_f6b</b:incoming><b:outgoing>s04_f13t</b:outgoing>
      <b:timerEventDefinition id="timer_s04_timeout" />
    </b:intermediateCatchEvent>
    <b:exclusiveGateway id="s04_paid" name="Оплата успешна?" gatewayDirection="Diverging" default="s04_f13">
      <b:incoming>s04_f7</b:incoming><b:outgoing>s04_f8</b:outgoing><b:outgoing>s04_f13</b:outgoing>
    </b:exclusiveGateway>
    <b:serviceTask id="s04_assign" name="Назначить водителя"><b:incoming>s04_f8</b:incoming><b:outgoing>s04_f9</b:outgoing></b:serviceTask>
    <b:sendTask id="s04_confirm" name="Подтвердить заказ" messageRef="msg04_notify"><b:incoming>s04_f9</b:incoming><b:outgoing>s04_f10</b:outgoing></b:sendTask>
    <b:endEvent id="s04_ok" name="Заказ подтверждён"><b:incoming>s04_f10</b:incoming></b:endEvent>
    <b:sendTask id="s04_refuse_search" name="Сообщить об отказе поиска" messageRef="msg04_notify"><b:incoming>s04_f11</b:incoming><b:outgoing>s04_f12</b:outgoing></b:sendTask>
    <b:endEvent id="s04_end_search" name="Отказ поиска"><b:incoming>s04_f12</b:incoming></b:endEvent>
    <b:serviceTask id="s04_release" name="Снять удержание водителя"><b:incoming>s04_f13</b:incoming><b:incoming>s04_f13t</b:incoming><b:outgoing>s04_f14</b:outgoing></b:serviceTask>
    <b:sendTask id="s04_refuse_pay" name="Сообщить об отказе оплаты" messageRef="msg04_notify"><b:incoming>s04_f14</b:incoming><b:outgoing>s04_f15</b:outgoing></b:sendTask>
    <b:endEvent id="s04_end_pay" name="Отказ оплаты"><b:incoming>s04_f15</b:incoming></b:endEvent>
    <b:sequenceFlow id="s04_f1" sourceRef="s04_start" targetRef="s04_search" />
    <b:sequenceFlow id="s04_f2" sourceRef="s04_search" targetRef="s04_found" />
    <b:sequenceFlow id="s04_f3" sourceRef="s04_found" targetRef="s04_hold" name="Да">{cond('drivers_found = true')}</b:sequenceFlow>
    <b:sequenceFlow id="s04_f4" sourceRef="s04_hold" targetRef="s04_price" />
    <b:sequenceFlow id="s04_f5" sourceRef="s04_price" targetRef="s04_pay_req" />
    <b:sequenceFlow id="s04_f6" sourceRef="s04_pay_req" targetRef="s04_ebg" />
    <b:sequenceFlow id="s04_f6a" sourceRef="s04_ebg" targetRef="s04_pay_recv" name="ответ" />
    <b:sequenceFlow id="s04_f6b" sourceRef="s04_ebg" targetRef="s04_timeout" name="TTL" />
    <b:sequenceFlow id="s04_f7" sourceRef="s04_pay_recv" targetRef="s04_paid" />
    <b:sequenceFlow id="s04_f8" sourceRef="s04_paid" targetRef="s04_assign" name="Да">{cond('payment_ok = true')}</b:sequenceFlow>
    <b:sequenceFlow id="s04_f9" sourceRef="s04_assign" targetRef="s04_confirm" />
    <b:sequenceFlow id="s04_f10" sourceRef="s04_confirm" targetRef="s04_ok" />
    <b:sequenceFlow id="s04_f11" sourceRef="s04_found" targetRef="s04_refuse_search" name="Нет" />
    <b:sequenceFlow id="s04_f12" sourceRef="s04_refuse_search" targetRef="s04_end_search" />
    <b:sequenceFlow id="s04_f13" sourceRef="s04_paid" targetRef="s04_release" name="Нет" />
    <b:sequenceFlow id="s04_f13t" sourceRef="s04_timeout" targetRef="s04_release" />
    <b:sequenceFlow id="s04_f14" sourceRef="s04_release" targetRef="s04_refuse_pay" />
    <b:sequenceFlow id="s04_f15" sourceRef="s04_refuse_pay" targetRef="s04_end_pay" />
  </b:process>
  <b:process id="p_payment_04" name="Платёжный провайдер" isExecutable="false">
    <b:startEvent id="pay04_start" name="Запрос оплаты">
      <b:outgoing>pay04_f1</b:outgoing>
      <b:messageEventDefinition id="msgdef_pay04_start" messageRef="msg04_pay" />
    </b:startEvent>
    <b:serviceTask id="pay04_run" name="Провести платёж"><b:incoming>pay04_f1</b:incoming><b:outgoing>pay04_f2</b:outgoing></b:serviceTask>
    <b:sendTask id="pay04_send" name="Вернуть результат" messageRef="msg04_pay_res"><b:incoming>pay04_f2</b:incoming><b:outgoing>pay04_f3</b:outgoing></b:sendTask>
    <b:endEvent id="pay04_end" name="Платёж обработан"><b:incoming>pay04_f3</b:incoming></b:endEvent>
    <b:sequenceFlow id="pay04_f1" sourceRef="pay04_start" targetRef="pay04_run" />
    <b:sequenceFlow id="pay04_f2" sourceRef="pay04_run" targetRef="pay04_send" />
    <b:sequenceFlow id="pay04_f3" sourceRef="pay04_send" targetRef="pay04_end" />
  </b:process>
  <b:collaboration id="collab_dispatcher_order" name="Диспетчерский заказ">
    <b:participant id="participant_dispatcher_04" name="Диспетчер" processRef="p_dispatcher_04" />
    <b:participant id="participant_system_04" name="Система заказа" processRef="p_system_04" />
    <b:participant id="participant_payment_04" name="Платёжный провайдер" processRef="p_payment_04" />
    <b:messageFlow id="m04_request" name="Запрос поездки" sourceRef="d04_send" targetRef="s04_start" messageRef="msg04_request" />
    <b:messageFlow id="m04_pay" name="Запрос оплаты" sourceRef="s04_pay_req" targetRef="pay04_start" messageRef="msg04_pay" />
    <b:messageFlow id="m04_pay_res" name="Результат оплаты" sourceRef="pay04_send" targetRef="s04_pay_recv" messageRef="msg04_pay_res" />
    <b:messageFlow id="m04_notify" name="Уведомление" sourceRef="s04_confirm" targetRef="d04_notify" messageRef="msg04_notify" />
    <b:messageFlow id="m04_refuse_search" name="Отказ поиска" sourceRef="s04_refuse_search" targetRef="d04_notify" messageRef="msg04_notify" />
    <b:messageFlow id="m04_refuse_pay" name="Отказ оплаты" sourceRef="s04_refuse_pay" targetRef="d04_notify" messageRef="msg04_notify" />
  </b:collaboration>
'''
    xml += write_di_plane(
        diagram_id="diagram_dispatcher_order",
        plane_id="plane_dispatcher_order",
        collab_id="collab_dispatcher_order",
        pools=D04_POOLS,
        pool_w=D04_POOL_W,
        shapes=D04_SHAPES,
        flows=D04_FLOWS,
        msg_flows=D04_MSG,
        edge_points_fn=d04_edge,
        message_points_fn=d04_msg_pts,
        nodes=D04_NODES,
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(xml, encoding="utf-8")


# ---------------------------------------------------------------------------
# 05 — Зоны и флот
# ---------------------------------------------------------------------------

D05_W, D05_H = 1900, 900
D05_POOL_W = 1820
D05_POOLS = [
    ("participant_planner_05", "Планировщик флота", 70, 420),
    ("participant_manager_05", "Руководитель / согласующий", 530, 280),
]

D05_SHAPES: dict[str, tuple[float, float, float, float]] = {
    # Planner
    "pl05_start": (120, 200, 40, 40),
    "pl05_collect": (210, 180, 180, 74),
    "pl05_draft": (440, 180, 180, 74),
    "pl05_join": (680, 192, 50, 50),
    "pl05_check": (790, 180, 190, 74),
    "pl05_send": (1030, 180, 190, 74),
    "pl05_recv": (1270, 180, 190, 74),
    "pl05_xor": (1520, 192, 50, 50),
    "pl05_publish": (1600, 100, 180, 74),
    "pl05_end_ok": (1820, 120, 40, 40),
    "pl05_fix": (1270, 320, 190, 74),
    "pl05_end_reject": (1600, 340, 40, 40),
    # Manager
    "mg05_start": (1030, 640, 40, 40),
    "mg05_decide": (1130, 620, 200, 74),
    "mg05_send": (1380, 620, 190, 74),
    "mg05_end": (1620, 640, 40, 40),
}

D05_FLOWS = [
    ("pl05_f1", "pl05_start", "pl05_collect"),
    ("pl05_f2", "pl05_collect", "pl05_draft"),
    ("pl05_f3", "pl05_draft", "pl05_join"),
    ("pl05_f4", "pl05_join", "pl05_check"),
    ("pl05_f5", "pl05_check", "pl05_send"),
    ("pl05_f6", "pl05_send", "pl05_recv"),
    ("pl05_f7", "pl05_recv", "pl05_xor"),
    ("pl05_f8", "pl05_xor", "pl05_publish", "Да"),
    ("pl05_f9", "pl05_publish", "pl05_end_ok"),
    ("pl05_f10", "pl05_xor", "pl05_fix", "Нет"),
    ("pl05_f11", "pl05_fix", "pl05_join"),
    ("pl05_f12", "pl05_xor", "pl05_end_reject", "Отказ"),
    ("mg05_f1", "mg05_start", "mg05_decide"),
    ("mg05_f2", "mg05_decide", "mg05_send"),
    ("mg05_f3", "mg05_send", "mg05_end"),
]

D05_MSG = [
    ("m05_draft", "Черновик зон", "pl05_send", "mg05_start"),
    ("m05_decision", "Решение по зонам", "mg05_send", "pl05_recv"),
]

D05_NODES = {
    "pl05_start": ("start", "Старт планирования"),
    "pl05_collect": ("service", "Собрать данные флота"),
    "pl05_draft": ("user", "Подготовить черновик зон"),
    "pl05_join": ("xor_join", "Слияние"),
    "pl05_check": ("service", "Проверить ограничения"),
    "pl05_send": ("send", "Отправить на согласование"),
    "pl05_recv": ("receive", "Получить решение"),
    "pl05_xor": ("xor", "Утверждено?"),
    "pl05_publish": ("service", "Опубликовать версию"),
    "pl05_end_ok": ("end", "Утверждено"),
    "pl05_fix": ("user", "Исправить замечания"),
    "pl05_end_reject": ("end", "Не утверждено"),
    "mg05_start": ("msg_start", "Черновик получен"),
    "mg05_decide": ("user", "Принять решение"),
    "mg05_send": ("send", "Отправить решение"),
    "mg05_end": ("end", "Решение передано"),
}


def d05_edge(src: str, dst: str):
    sbox, dbox = D05_SHAPES[src], D05_SHAPES[dst]
    if src == "pl05_xor" and dst == "pl05_publish":
        top, left = side_mid(sbox, "top"), side_mid(dbox, "left")
        return [top, (top[0], left[1]), left]
    if src == "pl05_xor" and dst == "pl05_fix":
        bot, right = side_mid(sbox, "bottom"), side_mid(dbox, "right")
        return [bot, (bot[0], right[1]), right]
    if src == "pl05_fix" and dst == "pl05_join":
        left, bot = side_mid(sbox, "left"), side_mid(dbox, "bottom")
        return [left, (bot[0], left[1]), bot]
    if src == "pl05_xor" and dst == "pl05_end_reject":
        return default_edge_points(D05_SHAPES, src, dst)
    return default_edge_points(D05_SHAPES, src, dst)


def d05_msg_pts(src: str, dst: str):
    sbox, dbox = D05_SHAPES[src], D05_SHAPES[dst]
    if src == "pl05_send" and dst == "mg05_start":
        a, b = side_mid(sbox, "bottom"), side_mid(dbox, "top")
        return [a, (a[0], 510), (b[0], 510), b]
    if src == "mg05_send" and dst == "pl05_recv":
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], 530), (b[0], 530), b]
    return default_edge_points(D05_SHAPES, src, dst)


def write_bpmn_05(path: Path) -> None:
    messages = [
        ("msg05_draft", "Черновик зон"),
        ("msg05_decision", "Решение по зонам"),
    ]
    xml = definitions_open("defs_zones_fleet")
    xml += "".join(f'  <b:message id="{mid}" name="{escape(name)}" />\n' for mid, name in messages)
    xml += f'''  <b:process id="p_planner_05" name="Планировщик флота" isExecutable="false">
    <b:startEvent id="pl05_start" name="Старт планирования"><b:outgoing>pl05_f1</b:outgoing></b:startEvent>
    <b:serviceTask id="pl05_collect" name="Собрать данные флота"><b:incoming>pl05_f1</b:incoming><b:outgoing>pl05_f2</b:outgoing></b:serviceTask>
    <b:userTask id="pl05_draft" name="Подготовить черновик зон"><b:incoming>pl05_f2</b:incoming><b:outgoing>pl05_f3</b:outgoing></b:userTask>
    <b:exclusiveGateway id="pl05_join" name="Слияние" gatewayDirection="Converging">
      <b:incoming>pl05_f3</b:incoming><b:incoming>pl05_f11</b:incoming><b:outgoing>pl05_f4</b:outgoing>
    </b:exclusiveGateway>
    <b:serviceTask id="pl05_check" name="Проверить ограничения"><b:incoming>pl05_f4</b:incoming><b:outgoing>pl05_f5</b:outgoing></b:serviceTask>
    <b:sendTask id="pl05_send" name="Отправить на согласование" messageRef="msg05_draft"><b:incoming>pl05_f5</b:incoming><b:outgoing>pl05_f6</b:outgoing></b:sendTask>
    <b:receiveTask id="pl05_recv" name="Получить решение" messageRef="msg05_decision"><b:incoming>pl05_f6</b:incoming><b:outgoing>pl05_f7</b:outgoing></b:receiveTask>
    <b:exclusiveGateway id="pl05_xor" name="Утверждено?" gatewayDirection="Diverging" default="pl05_f10">
      <b:incoming>pl05_f7</b:incoming>
      <b:outgoing>pl05_f8</b:outgoing><b:outgoing>pl05_f10</b:outgoing><b:outgoing>pl05_f12</b:outgoing>
    </b:exclusiveGateway>
    <b:serviceTask id="pl05_publish" name="Опубликовать версию"><b:incoming>pl05_f8</b:incoming><b:outgoing>pl05_f9</b:outgoing></b:serviceTask>
    <b:endEvent id="pl05_end_ok" name="Утверждено"><b:incoming>pl05_f9</b:incoming></b:endEvent>
    <b:userTask id="pl05_fix" name="Исправить замечания"><b:incoming>pl05_f10</b:incoming><b:outgoing>pl05_f11</b:outgoing></b:userTask>
    <b:endEvent id="pl05_end_reject" name="Не утверждено"><b:incoming>pl05_f12</b:incoming></b:endEvent>
    <b:sequenceFlow id="pl05_f1" sourceRef="pl05_start" targetRef="pl05_collect" />
    <b:sequenceFlow id="pl05_f2" sourceRef="pl05_collect" targetRef="pl05_draft" />
    <b:sequenceFlow id="pl05_f3" sourceRef="pl05_draft" targetRef="pl05_join" />
    <b:sequenceFlow id="pl05_f4" sourceRef="pl05_join" targetRef="pl05_check" />
    <b:sequenceFlow id="pl05_f5" sourceRef="pl05_check" targetRef="pl05_send" />
    <b:sequenceFlow id="pl05_f6" sourceRef="pl05_send" targetRef="pl05_recv" />
    <b:sequenceFlow id="pl05_f7" sourceRef="pl05_recv" targetRef="pl05_xor" />
    <b:sequenceFlow id="pl05_f8" sourceRef="pl05_xor" targetRef="pl05_publish" name="Да">{cond('approved = true')}</b:sequenceFlow>
    <b:sequenceFlow id="pl05_f9" sourceRef="pl05_publish" targetRef="pl05_end_ok" />
    <b:sequenceFlow id="pl05_f10" sourceRef="pl05_xor" targetRef="pl05_fix" name="Нет" />
    <b:sequenceFlow id="pl05_f11" sourceRef="pl05_fix" targetRef="pl05_join" />
    <b:sequenceFlow id="pl05_f12" sourceRef="pl05_xor" targetRef="pl05_end_reject" name="Отказ">{cond('rejected = true')}</b:sequenceFlow>
  </b:process>
  <b:process id="p_manager_05" name="Руководитель / согласующий" isExecutable="false">
    <b:startEvent id="mg05_start" name="Черновик получен">
      <b:outgoing>mg05_f1</b:outgoing>
      <b:messageEventDefinition id="msgdef_mg05_start" messageRef="msg05_draft" />
    </b:startEvent>
    <b:userTask id="mg05_decide" name="Принять решение"><b:incoming>mg05_f1</b:incoming><b:outgoing>mg05_f2</b:outgoing></b:userTask>
    <b:sendTask id="mg05_send" name="Отправить решение" messageRef="msg05_decision"><b:incoming>mg05_f2</b:incoming><b:outgoing>mg05_f3</b:outgoing></b:sendTask>
    <b:endEvent id="mg05_end" name="Решение передано"><b:incoming>mg05_f3</b:incoming></b:endEvent>
    <b:sequenceFlow id="mg05_f1" sourceRef="mg05_start" targetRef="mg05_decide" />
    <b:sequenceFlow id="mg05_f2" sourceRef="mg05_decide" targetRef="mg05_send" />
    <b:sequenceFlow id="mg05_f3" sourceRef="mg05_send" targetRef="mg05_end" />
  </b:process>
  <b:collaboration id="collab_zones_fleet" name="Планирование зон и флота">
    <b:participant id="participant_planner_05" name="Планировщик флота" processRef="p_planner_05" />
    <b:participant id="participant_manager_05" name="Руководитель / согласующий" processRef="p_manager_05" />
    <b:messageFlow id="m05_draft" name="Черновик зон" sourceRef="pl05_send" targetRef="mg05_start" messageRef="msg05_draft" />
    <b:messageFlow id="m05_decision" name="Решение по зонам" sourceRef="mg05_send" targetRef="pl05_recv" messageRef="msg05_decision" />
  </b:collaboration>
'''
    xml += write_di_plane(
        diagram_id="diagram_zones_fleet",
        plane_id="plane_zones_fleet",
        collab_id="collab_zones_fleet",
        pools=D05_POOLS,
        pool_w=D05_POOL_W,
        shapes=D05_SHAPES,
        flows=D05_FLOWS,
        msg_flows=D05_MSG,
        edge_points_fn=d05_edge,
        message_points_fn=d05_msg_pts,
        nodes=D05_NODES,
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(xml, encoding="utf-8")


# ---------------------------------------------------------------------------
# Render helpers + main
# ---------------------------------------------------------------------------

SPECS = [
    {
        "stem": "02_bpmn_trip_rating",
        "img_ru": "02_выполнение_поездки.png",
        "title": "Выполнение поездки и оценка",
        "canvas": (D02_W, D02_H),
        "pools": D02_POOLS,
        "pool_w": D02_POOL_W,
        "shapes": D02_SHAPES,
        "nodes": D02_NODES,
        "flows": D02_FLOWS,
        "msg_flows": D02_MSG,
        "edge": d02_edge,
        "msg_pts": d02_msg_pts,
        "write_bpmn": write_bpmn_02,
    },
    {
        "stem": "03_bpmn_cancel_order",
        "img_ru": "03_отмена_заказа.png",
        "title": "Отмена заказа",
        "canvas": (D03_W, D03_H),
        "pools": D03_POOLS,
        "pool_w": D03_POOL_W,
        "shapes": D03_SHAPES,
        "nodes": D03_NODES,
        "flows": D03_FLOWS,
        "msg_flows": D03_MSG,
        "edge": d03_edge,
        "msg_pts": d03_msg_pts,
        "write_bpmn": write_bpmn_03,
    },
    {
        "stem": "04_bpmn_dispatcher_order",
        "img_ru": "04_диспетчерский_заказ.png",
        "title": "Диспетчерский заказ от имени пассажира",
        "canvas": (D04_W, D04_H),
        "pools": D04_POOLS,
        "pool_w": D04_POOL_W,
        "shapes": D04_SHAPES,
        "nodes": D04_NODES,
        "flows": D04_FLOWS,
        "msg_flows": D04_MSG,
        "edge": d04_edge,
        "msg_pts": d04_msg_pts,
        "write_bpmn": write_bpmn_04,
    },
    {
        "stem": "05_bpmn_zones_fleet",
        "img_ru": "05_зоны_флота.png",
        "title": "Планирование зон и каталога флота",
        "canvas": (D05_W, D05_H),
        "pools": D05_POOLS,
        "pool_w": D05_POOL_W,
        "shapes": D05_SHAPES,
        "nodes": D05_NODES,
        "flows": D05_FLOWS,
        "msg_flows": D05_MSG,
        "edge": d05_edge,
        "msg_pts": d05_msg_pts,
        "write_bpmn": write_bpmn_05,
    },
]


def generate_one(spec: dict) -> list[Path]:
    bpmn = DIAGRAMS / f"{spec['stem']}.bpmn"
    png = DIAGRAMS / f"{spec['stem']}.png"
    img_ru = IMG / spec["img_ru"]
    spec["write_bpmn"](bpmn)
    for out in (png, img_ru):
        render_diagram_png(
            out,
            canvas=spec["canvas"],
            title=spec["title"],
            pools=spec["pools"],
            pool_w=spec["pool_w"],
            shapes=spec["shapes"],
            nodes=spec["nodes"],
            flows=spec["flows"],
            msg_flows=spec["msg_flows"],
            edge_points_fn=spec["edge"],
            message_points_fn=spec["msg_pts"],
        )
    return [bpmn, png, img_ru]


def main() -> None:
    DIAGRAMS.mkdir(parents=True, exist_ok=True)
    IMG.mkdir(parents=True, exist_ok=True)
    for spec in SPECS:
        for path in generate_one(spec):
            print(f"wrote {path}")


if __name__ == "__main__":
    main()
