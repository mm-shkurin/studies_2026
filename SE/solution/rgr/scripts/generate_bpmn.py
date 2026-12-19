#!/usr/bin/env python3
"""Generate BPMN 2.0 XML + PNG for SE RGR (flower delivery order process)."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[2]
LAB6_KIT = REPO / "SE" / "solution" / "lab6" / "scripts"
sys.path.insert(0, str(LAB6_KIT))

from bpmn_kit import (  # noqa: E402
    cond,
    default_edge_points,
    definitions_open,
    down_then_into,
    render_diagram_png,
    side_mid,
    write_di_plane,
)

DIAGRAMS = ROOT / "diagrams"
IMG = ROOT / "img"

W, H = 2300, 1520
POOL_W = 2200

POOLS = [
    ("participant_client", "Клиент", 60, 280),
    ("participant_system", "Система доставки", 360, 480),
    ("participant_pay", "Платёжный провайдер", 860, 160),
    ("participant_florist", "Флорист", 1050, 180),
    ("participant_courier", "Курьер", 1260, 220),
]

SHAPES: dict[str, tuple[float, float, float, float]] = {
    # Client — payment outcome and delivery outcome are separate receives
    "c_start": (100, 150, 40, 40),
    "c_select": (170, 130, 160, 70),
    "c_send_order": (360, 130, 160, 70),
    "c_recv_pay": (550, 130, 160, 70),
    "c_pay": (740, 130, 140, 70),
    "c_send_pay": (910, 130, 160, 70),
    "c_recv_pay_out": (1100, 130, 170, 70),
    "c_xor_pay": (1310, 142, 50, 50),
    "c_recv_del": (1420, 130, 170, 70),
    "c_xor_del": (1630, 142, 50, 50),
    "c_end_ok": (1750, 150, 40, 40),
    "c_end_pay_fail": (1310, 240, 40, 40),
    "c_end_del_fail": (1630, 240, 40, 40),
    # System
    "s_start": (120, 520, 40, 40),
    "s_create": (200, 500, 170, 70),
    "s_reserve": (400, 500, 170, 70),
    "s_calc": (600, 500, 170, 70),
    "s_req_pay": (800, 500, 170, 70),
    "s_recv_pay": (1000, 500, 170, 70),
    "s_xor_pay": (1210, 512, 50, 50),
    "s_release": (1210, 620, 170, 70),
    "s_notify_fail": (1420, 620, 170, 70),
    "s_end_fail": (1640, 635, 40, 40),
    "s_paid": (1320, 500, 150, 70),
    "s_notify_paid": (1500, 500, 170, 70),
    "s_ask_assemble": (1700, 500, 170, 70),
    "s_recv_ready": (1900, 500, 160, 70),
    "s_assign": (200, 700, 180, 70),
    "s_ask_deliver": (420, 700, 180, 70),
    "s_recv_del": (640, 700, 180, 70),
    "s_xor_del": (860, 712, 50, 50),
    "s_delivered": (980, 700, 170, 70),
    "s_notify_ok": (1180, 700, 170, 70),
    "s_end_ok": (1400, 715, 40, 40),
    "s_fail_del": (860, 780, 170, 70),
    "s_notify_delfail": (1060, 780, 180, 70),
    "s_end_delfail": (1280, 795, 40, 40),
    # Payment provider
    "p_start": (1080, 910, 40, 40),
    "p_charge": (1180, 890, 180, 70),
    "p_send": (1400, 890, 180, 70),
    "p_end": (1620, 910, 40, 40),
    # Florist
    "f_start": (1700, 1100, 40, 40),
    "f_assemble": (1800, 1080, 180, 70),
    "f_send": (2010, 1080, 160, 70),
    "f_end": (2200, 1100, 40, 40),
    # Courier
    "k_start": (420, 1340, 40, 40),
    "k_deliver": (520, 1320, 180, 70),
    "k_xor": (740, 1332, 50, 50),
    "k_send_ok": (840, 1320, 180, 70),
    "k_end_ok": (1060, 1335, 40, 40),
    "k_send_fail": (740, 1420, 180, 70),
    "k_end_fail": (960, 1435, 40, 40),
}

FLOWS = [
    ("c_f1", "c_start", "c_select"),
    ("c_f2", "c_select", "c_send_order"),
    ("c_f3", "c_send_order", "c_recv_pay"),
    ("c_f4", "c_recv_pay", "c_pay"),
    ("c_f5", "c_pay", "c_send_pay"),
    ("c_f6", "c_send_pay", "c_recv_pay_out"),
    ("c_f7", "c_recv_pay_out", "c_xor_pay"),
    ("c_f8", "c_xor_pay", "c_recv_del", "Успех"),
    ("c_f9", "c_xor_pay", "c_end_pay_fail", "Отказ"),
    ("c_f10", "c_recv_del", "c_xor_del"),
    ("c_f11", "c_xor_del", "c_end_ok", "Доставлен"),
    ("c_f12", "c_xor_del", "c_end_del_fail", "Срыв"),
    ("s_f1", "s_start", "s_create"),
    ("s_f2", "s_create", "s_reserve"),
    ("s_f3", "s_reserve", "s_calc"),
    ("s_f4", "s_calc", "s_req_pay"),
    ("s_f5", "s_req_pay", "s_recv_pay"),
    ("s_f6", "s_recv_pay", "s_xor_pay"),
    ("s_f7", "s_xor_pay", "s_paid", "Да"),
    ("s_f8", "s_xor_pay", "s_release", "Нет"),
    ("s_f9", "s_release", "s_notify_fail"),
    ("s_f10", "s_notify_fail", "s_end_fail"),
    ("s_f11", "s_paid", "s_notify_paid"),
    ("s_f12", "s_notify_paid", "s_ask_assemble"),
    ("s_f13", "s_ask_assemble", "s_recv_ready"),
    ("s_f14", "s_recv_ready", "s_assign"),
    ("s_f15", "s_assign", "s_ask_deliver"),
    ("s_f16", "s_ask_deliver", "s_recv_del"),
    ("s_f17", "s_recv_del", "s_xor_del"),
    ("s_f18", "s_xor_del", "s_delivered", "Да"),
    ("s_f19", "s_xor_del", "s_fail_del", "Нет"),
    ("s_f20", "s_delivered", "s_notify_ok"),
    ("s_f21", "s_notify_ok", "s_end_ok"),
    ("s_f22", "s_fail_del", "s_notify_delfail"),
    ("s_f23", "s_notify_delfail", "s_end_delfail"),
    ("p_f1", "p_start", "p_charge"),
    ("p_f2", "p_charge", "p_send"),
    ("p_f3", "p_send", "p_end"),
    ("f_f1", "f_start", "f_assemble"),
    ("f_f2", "f_assemble", "f_send"),
    ("f_f3", "f_send", "f_end"),
    ("k_f1", "k_start", "k_deliver"),
    ("k_f2", "k_deliver", "k_xor"),
    ("k_f3", "k_xor", "k_send_ok", "Да"),
    ("k_f4", "k_xor", "k_send_fail", "Нет"),
    ("k_f5", "k_send_ok", "k_end_ok"),
    ("k_f6", "k_send_fail", "k_end_fail"),
]

MSG = [
    ("m_order", "Заказ", "c_send_order", "s_start"),
    ("m_pay_req", "Запрос оплаты", "s_req_pay", "c_recv_pay"),
    ("m_pay_data", "Данные оплаты", "c_send_pay", "p_start"),
    ("m_pay_res", "Результат оплаты", "p_send", "s_recv_pay"),
    ("m_pay_ok", "Оплата подтверждена", "s_notify_paid", "c_recv_pay_out"),
    ("m_pay_fail", "Отказ оплаты", "s_notify_fail", "c_recv_pay_out"),
    ("m_del_ok", "Заказ доставлен", "s_notify_ok", "c_recv_del"),
    ("m_del_fail_cli", "Срыв доставки", "s_notify_delfail", "c_recv_del"),
    ("m_assemble", "Собрать заказ", "s_ask_assemble", "f_start"),
    ("m_ready", "Заказ собран", "f_send", "s_recv_ready"),
    ("m_deliver", "Доставить заказ", "s_ask_deliver", "k_start"),
    ("m_del_res", "Результат доставки", "k_send_ok", "s_recv_del"),
    ("m_del_fail", "Срыв доставки", "k_send_fail", "s_recv_del"),
]

NODES = {
    "c_start": ("start", "Начало"),
    "c_select": ("user", "Выбрать позиции и слот"),
    "c_send_order": ("send", "Отправить заказ"),
    "c_recv_pay": ("receive", "Получить запрос оплаты"),
    "c_pay": ("user", "Оплатить"),
    "c_send_pay": ("send", "Передать оплату"),
    "c_recv_pay_out": ("receive", "Результат оплаты"),
    "c_xor_pay": ("xor", "Оплата ОК?"),
    "c_recv_del": ("receive", "Итог доставки"),
    "c_xor_del": ("xor", "Доставлен?"),
    "c_end_ok": ("end", "Заказ получен"),
    "c_end_pay_fail": ("end", "Заказ не оформлен"),
    "c_end_del_fail": ("end", "Доставка не удалась"),
    "s_start": ("msg_start", "Заказ получен"),
    "s_create": ("service", "Создать заказ DRAFT"),
    "s_reserve": ("service", "Резерв склада"),
    "s_calc": ("service", "Рассчитать стоимость"),
    "s_req_pay": ("send", "Запросить оплату"),
    "s_recv_pay": ("receive", "Получить результат оплаты"),
    "s_xor_pay": ("xor", "Оплата ОК?"),
    "s_release": ("service", "Снять резерв"),
    "s_notify_fail": ("send", "Уведомить об отказе оплаты"),
    "s_end_fail": ("end", "PAYMENT_FAILED"),
    "s_paid": ("service", "Статус PAID"),
    "s_notify_paid": ("send", "Подтвердить оплату клиенту"),
    "s_ask_assemble": ("send", "Передать флористу"),
    "s_recv_ready": ("receive", "Получить READY"),
    "s_assign": ("service", "Назначить курьера ASSIGNED"),
    "s_ask_deliver": ("send", "Передать курьеру"),
    "s_recv_del": ("receive", "Получить итог доставки"),
    "s_xor_del": ("xor", "Доставлен?"),
    "s_delivered": ("service", "Статус DELIVERED"),
    "s_notify_ok": ("send", "Уведомить о доставке"),
    "s_end_ok": ("end", "Успешная доставка"),
    "s_fail_del": ("service", "FAILED_DELIVERY"),
    "s_notify_delfail": ("send", "Уведомить о срыве"),
    "s_end_delfail": ("end", "Срыв доставки"),
    "p_start": ("msg_start", "Запрос списания"),
    "p_charge": ("service", "Выполнить списание"),
    "p_send": ("send", "Вернуть результат"),
    "p_end": ("end", "Оплата обработана"),
    "f_start": ("msg_start", "Задание на сборку"),
    "f_assemble": ("user", "Собрать букет ASSEMBLING"),
    "f_send": ("send", "Сообщить READY"),
    "f_end": ("end", "Сборка завершена"),
    "k_start": ("msg_start", "Задание на доставку"),
    "k_deliver": ("user", "Доставить IN_DELIVERY"),
    "k_xor": ("xor", "Получатель принял?"),
    "k_send_ok": ("send", "Доставка выполнена"),
    "k_end_ok": ("end", "Курьер завершил"),
    "k_send_fail": ("send", "Доставка не удалась"),
    "k_end_fail": ("end", "Курьер: срыв"),
}


def edge_pts(src: str, dst: str):
    if src == "c_xor_pay" and dst == "c_end_pay_fail":
        return down_then_into(SHAPES, src, dst)
    if src == "c_xor_del" and dst == "c_end_del_fail":
        return down_then_into(SHAPES, src, dst)
    if src == "s_xor_pay" and dst == "s_release":
        return down_then_into(SHAPES, src, dst)
    if src == "s_xor_del" and dst == "s_fail_del":
        return down_then_into(SHAPES, src, dst)
    if src == "k_xor" and dst == "k_send_fail":
        return down_then_into(SHAPES, src, dst)
    if src == "s_recv_ready" and dst == "s_assign":
        a = side_mid(SHAPES[src], "bottom")
        b = side_mid(SHAPES[dst], "top")
        return [a, (a[0], 660), (b[0], 660), b]
    return default_edge_points(SHAPES, src, dst)


def msg_pts(src: str, dst: str):
    sbox, dbox = SHAPES[src], SHAPES[dst]
    if src == "c_send_order" and dst == "s_start":
        a, b = side_mid(sbox, "bottom"), side_mid(dbox, "top")
        return [a, (a[0], 400), (b[0], 400), b]
    if src == "s_req_pay" and dst == "c_recv_pay":
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], 380), (b[0], 380), b]
    if src == "c_send_pay" and dst == "p_start":
        a, b = side_mid(sbox, "bottom"), side_mid(dbox, "top")
        return [a, (a[0], 850), (b[0], 850), b]
    if src == "p_send" and dst == "s_recv_pay":
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], 850), (b[0], 850), b]
    if src == "s_notify_paid" and dst == "c_recv_pay_out":
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], 320), (b[0], 320), b]
    if src == "s_notify_fail" and dst == "c_recv_pay_out":
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], 350), (b[0], 350), b]
    if src == "s_notify_ok" and dst == "c_recv_del":
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], 300), (b[0], 300), b]
    if src == "s_notify_delfail" and dst == "c_recv_del":
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], 340), (b[0], 340), b]
    if src == "s_ask_assemble" and dst == "f_start":
        a, b = side_mid(sbox, "bottom"), side_mid(dbox, "top")
        return [a, (a[0], 1040), (b[0], 1040), b]
    if src == "f_send" and dst == "s_recv_ready":
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], 1000), (b[0], 1000), b]
    if src == "s_ask_deliver" and dst == "k_start":
        a, b = side_mid(sbox, "bottom"), side_mid(dbox, "top")
        return [a, (a[0], 1250), (b[0], 1250), b]
    if src in ("k_send_ok", "k_send_fail") and dst == "s_recv_del":
        a, b = side_mid(sbox, "top"), side_mid(dbox, "bottom")
        return [a, (a[0], 1240), (b[0], 1240), b]
    return default_edge_points(SHAPES, src, dst)


def write_bpmn(path: Path) -> None:
    messages = [
        ("msg_order", "Заказ"),
        ("msg_pay_req", "Запрос оплаты"),
        ("msg_pay_data", "Данные оплаты"),
        ("msg_pay_res", "Результат оплаты"),
        ("msg_pay_ok", "Оплата подтверждена"),
        ("msg_pay_fail", "Отказ оплаты"),
        ("msg_del_ok", "Заказ доставлен"),
        ("msg_del_fail_cli", "Срыв доставки"),
        ("msg_assemble", "Собрать заказ"),
        ("msg_ready", "Заказ собран"),
        ("msg_deliver", "Доставить заказ"),
        ("msg_del_res", "Результат доставки"),
        ("msg_del_fail", "Срыв доставки (курьер)"),
    ]
    xml = definitions_open("defs_flower_order_delivery")
    xml = xml.replace(
        'targetNamespace="urn:omgtu:software-engineering:variant-10-taxipark"',
        'targetNamespace="urn:omgtu:software-engineering:rgr-flower-delivery"',
    ).replace(
        'exporter="Studies2026 lab6 generator"',
        'exporter="Studies2026 RGR flower delivery generator"',
    )
    xml += "".join(f'  <b:message id="{mid}" name="{escape(name)}" />\n' for mid, name in messages)
    xml += f'''  <b:process id="p_client" name="Клиент" isExecutable="false">
    <b:startEvent id="c_start" name="Начало"><b:outgoing>c_f1</b:outgoing></b:startEvent>
    <b:userTask id="c_select" name="Выбрать позиции и слот"><b:incoming>c_f1</b:incoming><b:outgoing>c_f2</b:outgoing></b:userTask>
    <b:sendTask id="c_send_order" name="Отправить заказ" messageRef="msg_order"><b:incoming>c_f2</b:incoming><b:outgoing>c_f3</b:outgoing></b:sendTask>
    <b:receiveTask id="c_recv_pay" name="Получить запрос оплаты" messageRef="msg_pay_req"><b:incoming>c_f3</b:incoming><b:outgoing>c_f4</b:outgoing></b:receiveTask>
    <b:userTask id="c_pay" name="Оплатить"><b:incoming>c_f4</b:incoming><b:outgoing>c_f5</b:outgoing></b:userTask>
    <b:sendTask id="c_send_pay" name="Передать оплату" messageRef="msg_pay_data"><b:incoming>c_f5</b:incoming><b:outgoing>c_f6</b:outgoing></b:sendTask>
    <b:receiveTask id="c_recv_pay_out" name="Результат оплаты" messageRef="msg_pay_ok"><b:incoming>c_f6</b:incoming><b:outgoing>c_f7</b:outgoing></b:receiveTask>
    <b:exclusiveGateway id="c_xor_pay" name="Оплата ОК?" gatewayDirection="Diverging" default="c_f9">
      <b:incoming>c_f7</b:incoming><b:outgoing>c_f8</b:outgoing><b:outgoing>c_f9</b:outgoing>
    </b:exclusiveGateway>
    <b:receiveTask id="c_recv_del" name="Итог доставки" messageRef="msg_del_ok"><b:incoming>c_f8</b:incoming><b:outgoing>c_f10</b:outgoing></b:receiveTask>
    <b:exclusiveGateway id="c_xor_del" name="Доставлен?" gatewayDirection="Diverging" default="c_f12">
      <b:incoming>c_f10</b:incoming><b:outgoing>c_f11</b:outgoing><b:outgoing>c_f12</b:outgoing>
    </b:exclusiveGateway>
    <b:endEvent id="c_end_ok" name="Заказ получен"><b:incoming>c_f11</b:incoming></b:endEvent>
    <b:endEvent id="c_end_pay_fail" name="Заказ не оформлен"><b:incoming>c_f9</b:incoming></b:endEvent>
    <b:endEvent id="c_end_del_fail" name="Доставка не удалась"><b:incoming>c_f12</b:incoming></b:endEvent>
    <b:sequenceFlow id="c_f1" sourceRef="c_start" targetRef="c_select" />
    <b:sequenceFlow id="c_f2" sourceRef="c_select" targetRef="c_send_order" />
    <b:sequenceFlow id="c_f3" sourceRef="c_send_order" targetRef="c_recv_pay" />
    <b:sequenceFlow id="c_f4" sourceRef="c_recv_pay" targetRef="c_pay" />
    <b:sequenceFlow id="c_f5" sourceRef="c_pay" targetRef="c_send_pay" />
    <b:sequenceFlow id="c_f6" sourceRef="c_send_pay" targetRef="c_recv_pay_out" />
    <b:sequenceFlow id="c_f7" sourceRef="c_recv_pay_out" targetRef="c_xor_pay" />
    <b:sequenceFlow id="c_f8" sourceRef="c_xor_pay" targetRef="c_recv_del" name="Успех">{cond("payment = success")}</b:sequenceFlow>
    <b:sequenceFlow id="c_f9" sourceRef="c_xor_pay" targetRef="c_end_pay_fail" name="Отказ" />
    <b:sequenceFlow id="c_f10" sourceRef="c_recv_del" targetRef="c_xor_del" />
    <b:sequenceFlow id="c_f11" sourceRef="c_xor_del" targetRef="c_end_ok" name="Доставлен">{cond("delivered = true")}</b:sequenceFlow>
    <b:sequenceFlow id="c_f12" sourceRef="c_xor_del" targetRef="c_end_del_fail" name="Срыв" />
  </b:process>
  <b:process id="p_system" name="Система доставки" isExecutable="false">
    <b:startEvent id="s_start" name="Заказ получен">
      <b:outgoing>s_f1</b:outgoing>
      <b:messageEventDefinition id="msgdef_s_start" messageRef="msg_order" />
    </b:startEvent>
    <b:serviceTask id="s_create" name="Создать заказ DRAFT"><b:incoming>s_f1</b:incoming><b:outgoing>s_f2</b:outgoing></b:serviceTask>
    <b:serviceTask id="s_reserve" name="Резерв склада"><b:incoming>s_f2</b:incoming><b:outgoing>s_f3</b:outgoing></b:serviceTask>
    <b:serviceTask id="s_calc" name="Рассчитать стоимость"><b:incoming>s_f3</b:incoming><b:outgoing>s_f4</b:outgoing></b:serviceTask>
    <b:sendTask id="s_req_pay" name="Запросить оплату" messageRef="msg_pay_req"><b:incoming>s_f4</b:incoming><b:outgoing>s_f5</b:outgoing></b:sendTask>
    <b:receiveTask id="s_recv_pay" name="Получить результат оплаты" messageRef="msg_pay_res"><b:incoming>s_f5</b:incoming><b:outgoing>s_f6</b:outgoing></b:receiveTask>
    <b:exclusiveGateway id="s_xor_pay" name="Оплата ОК?" gatewayDirection="Diverging" default="s_f8">
      <b:incoming>s_f6</b:incoming><b:outgoing>s_f7</b:outgoing><b:outgoing>s_f8</b:outgoing>
    </b:exclusiveGateway>
    <b:serviceTask id="s_paid" name="Статус PAID"><b:incoming>s_f7</b:incoming><b:outgoing>s_f11</b:outgoing></b:serviceTask>
    <b:sendTask id="s_notify_paid" name="Подтвердить оплату клиенту" messageRef="msg_pay_ok"><b:incoming>s_f11</b:incoming><b:outgoing>s_f12</b:outgoing></b:sendTask>
    <b:sendTask id="s_ask_assemble" name="Передать флористу" messageRef="msg_assemble"><b:incoming>s_f12</b:incoming><b:outgoing>s_f13</b:outgoing></b:sendTask>
    <b:receiveTask id="s_recv_ready" name="Получить READY" messageRef="msg_ready"><b:incoming>s_f13</b:incoming><b:outgoing>s_f14</b:outgoing></b:receiveTask>
    <b:serviceTask id="s_assign" name="Назначить курьера ASSIGNED"><b:incoming>s_f14</b:incoming><b:outgoing>s_f15</b:outgoing></b:serviceTask>
    <b:sendTask id="s_ask_deliver" name="Передать курьеру" messageRef="msg_deliver"><b:incoming>s_f15</b:incoming><b:outgoing>s_f16</b:outgoing></b:sendTask>
    <b:receiveTask id="s_recv_del" name="Получить итог доставки" messageRef="msg_del_res"><b:incoming>s_f16</b:incoming><b:outgoing>s_f17</b:outgoing></b:receiveTask>
    <b:exclusiveGateway id="s_xor_del" name="Доставлен?" gatewayDirection="Diverging" default="s_f19">
      <b:incoming>s_f17</b:incoming><b:outgoing>s_f18</b:outgoing><b:outgoing>s_f19</b:outgoing>
    </b:exclusiveGateway>
    <b:serviceTask id="s_delivered" name="Статус DELIVERED"><b:incoming>s_f18</b:incoming><b:outgoing>s_f20</b:outgoing></b:serviceTask>
    <b:sendTask id="s_notify_ok" name="Уведомить о доставке" messageRef="msg_del_ok"><b:incoming>s_f20</b:incoming><b:outgoing>s_f21</b:outgoing></b:sendTask>
    <b:endEvent id="s_end_ok" name="Успешная доставка"><b:incoming>s_f21</b:incoming></b:endEvent>
    <b:serviceTask id="s_release" name="Снять резерв"><b:incoming>s_f8</b:incoming><b:outgoing>s_f9</b:outgoing></b:serviceTask>
    <b:sendTask id="s_notify_fail" name="Уведомить об отказе оплаты" messageRef="msg_pay_fail"><b:incoming>s_f9</b:incoming><b:outgoing>s_f10</b:outgoing></b:sendTask>
    <b:endEvent id="s_end_fail" name="PAYMENT_FAILED"><b:incoming>s_f10</b:incoming></b:endEvent>
    <b:serviceTask id="s_fail_del" name="FAILED_DELIVERY"><b:incoming>s_f19</b:incoming><b:outgoing>s_f22</b:outgoing></b:serviceTask>
    <b:sendTask id="s_notify_delfail" name="Уведомить о срыве" messageRef="msg_del_fail_cli"><b:incoming>s_f22</b:incoming><b:outgoing>s_f23</b:outgoing></b:sendTask>
    <b:endEvent id="s_end_delfail" name="Срыв доставки"><b:incoming>s_f23</b:incoming></b:endEvent>
    <b:sequenceFlow id="s_f1" sourceRef="s_start" targetRef="s_create" />
    <b:sequenceFlow id="s_f2" sourceRef="s_create" targetRef="s_reserve" />
    <b:sequenceFlow id="s_f3" sourceRef="s_reserve" targetRef="s_calc" />
    <b:sequenceFlow id="s_f4" sourceRef="s_calc" targetRef="s_req_pay" />
    <b:sequenceFlow id="s_f5" sourceRef="s_req_pay" targetRef="s_recv_pay" />
    <b:sequenceFlow id="s_f6" sourceRef="s_recv_pay" targetRef="s_xor_pay" />
    <b:sequenceFlow id="s_f7" sourceRef="s_xor_pay" targetRef="s_paid" name="Да">{cond("payment = success")}</b:sequenceFlow>
    <b:sequenceFlow id="s_f8" sourceRef="s_xor_pay" targetRef="s_release" name="Нет" />
    <b:sequenceFlow id="s_f9" sourceRef="s_release" targetRef="s_notify_fail" />
    <b:sequenceFlow id="s_f10" sourceRef="s_notify_fail" targetRef="s_end_fail" />
    <b:sequenceFlow id="s_f11" sourceRef="s_paid" targetRef="s_notify_paid" />
    <b:sequenceFlow id="s_f12" sourceRef="s_notify_paid" targetRef="s_ask_assemble" />
    <b:sequenceFlow id="s_f13" sourceRef="s_ask_assemble" targetRef="s_recv_ready" />
    <b:sequenceFlow id="s_f14" sourceRef="s_recv_ready" targetRef="s_assign" />
    <b:sequenceFlow id="s_f15" sourceRef="s_assign" targetRef="s_ask_deliver" />
    <b:sequenceFlow id="s_f16" sourceRef="s_ask_deliver" targetRef="s_recv_del" />
    <b:sequenceFlow id="s_f17" sourceRef="s_recv_del" targetRef="s_xor_del" />
    <b:sequenceFlow id="s_f18" sourceRef="s_xor_del" targetRef="s_delivered" name="Да">{cond("delivered = true")}</b:sequenceFlow>
    <b:sequenceFlow id="s_f19" sourceRef="s_xor_del" targetRef="s_fail_del" name="Нет" />
    <b:sequenceFlow id="s_f20" sourceRef="s_delivered" targetRef="s_notify_ok" />
    <b:sequenceFlow id="s_f21" sourceRef="s_notify_ok" targetRef="s_end_ok" />
    <b:sequenceFlow id="s_f22" sourceRef="s_fail_del" targetRef="s_notify_delfail" />
    <b:sequenceFlow id="s_f23" sourceRef="s_notify_delfail" targetRef="s_end_delfail" />
  </b:process>
  <b:process id="p_pay" name="Платёжный провайдер" isExecutable="false">
    <b:startEvent id="p_start" name="Запрос списания">
      <b:outgoing>p_f1</b:outgoing>
      <b:messageEventDefinition id="msgdef_p_start" messageRef="msg_pay_data" />
    </b:startEvent>
    <b:serviceTask id="p_charge" name="Выполнить списание"><b:incoming>p_f1</b:incoming><b:outgoing>p_f2</b:outgoing></b:serviceTask>
    <b:sendTask id="p_send" name="Вернуть результат" messageRef="msg_pay_res"><b:incoming>p_f2</b:incoming><b:outgoing>p_f3</b:outgoing></b:sendTask>
    <b:endEvent id="p_end" name="Оплата обработана"><b:incoming>p_f3</b:incoming></b:endEvent>
    <b:sequenceFlow id="p_f1" sourceRef="p_start" targetRef="p_charge" />
    <b:sequenceFlow id="p_f2" sourceRef="p_charge" targetRef="p_send" />
    <b:sequenceFlow id="p_f3" sourceRef="p_send" targetRef="p_end" />
  </b:process>
  <b:process id="p_florist" name="Флорист" isExecutable="false">
    <b:startEvent id="f_start" name="Задание на сборку">
      <b:outgoing>f_f1</b:outgoing>
      <b:messageEventDefinition id="msgdef_f_start" messageRef="msg_assemble" />
    </b:startEvent>
    <b:userTask id="f_assemble" name="Собрать букет ASSEMBLING"><b:incoming>f_f1</b:incoming><b:outgoing>f_f2</b:outgoing></b:userTask>
    <b:sendTask id="f_send" name="Сообщить READY" messageRef="msg_ready"><b:incoming>f_f2</b:incoming><b:outgoing>f_f3</b:outgoing></b:sendTask>
    <b:endEvent id="f_end" name="Сборка завершена"><b:incoming>f_f3</b:incoming></b:endEvent>
    <b:sequenceFlow id="f_f1" sourceRef="f_start" targetRef="f_assemble" />
    <b:sequenceFlow id="f_f2" sourceRef="f_assemble" targetRef="f_send" />
    <b:sequenceFlow id="f_f3" sourceRef="f_send" targetRef="f_end" />
  </b:process>
  <b:process id="p_courier" name="Курьер" isExecutable="false">
    <b:startEvent id="k_start" name="Задание на доставку">
      <b:outgoing>k_f1</b:outgoing>
      <b:messageEventDefinition id="msgdef_k_start" messageRef="msg_deliver" />
    </b:startEvent>
    <b:userTask id="k_deliver" name="Доставить IN_DELIVERY"><b:incoming>k_f1</b:incoming><b:outgoing>k_f2</b:outgoing></b:userTask>
    <b:exclusiveGateway id="k_xor" name="Получатель принял?" gatewayDirection="Diverging" default="k_f4">
      <b:incoming>k_f2</b:incoming><b:outgoing>k_f3</b:outgoing><b:outgoing>k_f4</b:outgoing>
    </b:exclusiveGateway>
    <b:sendTask id="k_send_ok" name="Доставка выполнена" messageRef="msg_del_res"><b:incoming>k_f3</b:incoming><b:outgoing>k_f5</b:outgoing></b:sendTask>
    <b:sendTask id="k_send_fail" name="Доставка не удалась" messageRef="msg_del_fail"><b:incoming>k_f4</b:incoming><b:outgoing>k_f6</b:outgoing></b:sendTask>
    <b:endEvent id="k_end_ok" name="Курьер завершил"><b:incoming>k_f5</b:incoming></b:endEvent>
    <b:endEvent id="k_end_fail" name="Курьер: срыв"><b:incoming>k_f6</b:incoming></b:endEvent>
    <b:sequenceFlow id="k_f1" sourceRef="k_start" targetRef="k_deliver" />
    <b:sequenceFlow id="k_f2" sourceRef="k_deliver" targetRef="k_xor" />
    <b:sequenceFlow id="k_f3" sourceRef="k_xor" targetRef="k_send_ok" name="Да">{cond("accepted = true")}</b:sequenceFlow>
    <b:sequenceFlow id="k_f4" sourceRef="k_xor" targetRef="k_send_fail" name="Нет" />
    <b:sequenceFlow id="k_f5" sourceRef="k_send_ok" targetRef="k_end_ok" />
    <b:sequenceFlow id="k_f6" sourceRef="k_send_fail" targetRef="k_end_fail" />
  </b:process>
  <b:collaboration id="collab_flower">
    <b:participant id="participant_client" name="Клиент" processRef="p_client" />
    <b:participant id="participant_system" name="Система доставки" processRef="p_system" />
    <b:participant id="participant_pay" name="Платёжный провайдер" processRef="p_pay" />
    <b:participant id="participant_florist" name="Флорист" processRef="p_florist" />
    <b:participant id="participant_courier" name="Курьер" processRef="p_courier" />
    <b:messageFlow id="m_order" name="Заказ" sourceRef="c_send_order" targetRef="s_start" />
    <b:messageFlow id="m_pay_req" name="Запрос оплаты" sourceRef="s_req_pay" targetRef="c_recv_pay" />
    <b:messageFlow id="m_pay_data" name="Данные оплаты" sourceRef="c_send_pay" targetRef="p_start" />
    <b:messageFlow id="m_pay_res" name="Результат оплаты" sourceRef="p_send" targetRef="s_recv_pay" />
    <b:messageFlow id="m_pay_ok" name="Оплата подтверждена" sourceRef="s_notify_paid" targetRef="c_recv_pay_out" />
    <b:messageFlow id="m_pay_fail" name="Отказ оплаты" sourceRef="s_notify_fail" targetRef="c_recv_pay_out" />
    <b:messageFlow id="m_del_ok" name="Заказ доставлен" sourceRef="s_notify_ok" targetRef="c_recv_del" />
    <b:messageFlow id="m_del_fail_cli" name="Срыв доставки" sourceRef="s_notify_delfail" targetRef="c_recv_del" />
    <b:messageFlow id="m_assemble" name="Собрать заказ" sourceRef="s_ask_assemble" targetRef="f_start" />
    <b:messageFlow id="m_ready" name="Заказ собран" sourceRef="f_send" targetRef="s_recv_ready" />
    <b:messageFlow id="m_deliver" name="Доставить заказ" sourceRef="s_ask_deliver" targetRef="k_start" />
    <b:messageFlow id="m_del_res" name="Результат доставки" sourceRef="k_send_ok" targetRef="s_recv_del" />
    <b:messageFlow id="m_del_fail" name="Срыв доставки" sourceRef="k_send_fail" targetRef="s_recv_del" />
  </b:collaboration>
'''
    xml += write_di_plane(
        diagram_id="diagram_flower",
        plane_id="plane_flower",
        collab_id="collab_flower",
        pools=POOLS,
        pool_w=POOL_W,
        shapes=SHAPES,
        flows=FLOWS,
        msg_flows=MSG,
        edge_points_fn=edge_pts,
        message_points_fn=msg_pts,
        nodes=NODES,
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(xml, encoding="utf-8")


def main() -> None:
    DIAGRAMS.mkdir(parents=True, exist_ok=True)
    IMG.mkdir(parents=True, exist_ok=True)
    bpmn_path = DIAGRAMS / "01_bpmn_order_delivery.bpmn"
    png_path = DIAGRAMS / "01_bpmn_order_delivery.png"
    write_bpmn(bpmn_path)
    render_diagram_png(
        png_path,
        canvas=(W, H),
        title="BPMN: оформление, оплата, сборка и доставка заказа цветов",
        pools=POOLS,
        pool_w=POOL_W,
        shapes=SHAPES,
        nodes=NODES,
        flows=FLOWS,
        msg_flows=MSG,
        edge_points_fn=edge_pts,
        message_points_fn=msg_pts,
    )
    img_copy = IMG / "01_bpmn_oformlenie_dostavka.png"
    shutil.copy2(png_path, img_copy)
    print(f"Wrote {bpmn_path}")
    print(f"Wrote {png_path}")
    print(f"Copied {img_copy}")


if __name__ == "__main__":
    main()
