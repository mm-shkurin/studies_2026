# Инструкция: ЛР 2 в Visual Paradigm (вариант 10 — Таксопарк)

## Цель
Перенести согласованные PlantUML-диаграммы из `diagrams/*.puml` в Visual Paradigm. Все девять диаграмм используют одну модель классов (см. VOPC).

## Что нужно построить

1. Диаграмма вариантов использования
2. Диаграмма трассировки прецедентов
3. Диаграмма классов анализа VOPC
4. Диаграммы последовательности — 4 фазы сценария Order Ride
5. Диаграмма кооперации (communication) того же сценария
6. Диаграмма ключевых абстракций

Источник правды: `diagrams/*.puml` и PNG в `img/`.

## Пакеты в Project Browser

```
Design Model
└── Use-Case Realizations
    ├── OrderRideRealization
    └── ExecuteRideRealization
```

## 1. Диаграмма вариантов использования

Элементы:
- Граница: `Система заказа такси`
- Актёры: Пассажир, Водитель, Диспетчер, Платёжная система
- Прецеденты: Заказать такси, Поиск свободных машин, Назначить водителя, Рассчитать стоимость, Оплатить поездку, Выполнить поездку, Отменить заказ, Оценить поездку

Связи:
- Пассажир → Заказать такси, Выполнить поездку, Оценить поездку
- Водитель → Выполнить поездку
- Диспетчер → Заказать такси
- Платёжная система → Оплатить поездку
- Заказать такси «include» → Поиск / Назначить / Рассчитать / Оплатить
- Отменить заказ «extend» → Заказать такси
- Оценить поездку «extend» → Выполнить поездку

Справка: `diagrams/01_use_case_diagram.puml`

## 2. Трассировка

- Use Cases: Заказать такси, Выполнить поездку
- Realizations: OrderRideRealization, ExecuteRideRealization
- Design Model: RideController, Ride, Driver, Vehicle, Payment, Rating

Связи «trace»: realization → use case.  
OrderRideRealization → RideController, Ride, Driver, Vehicle, Payment  
ExecuteRideRealization → RideController, Ride, Rating

Справка: `diagrams/02_traceabilities_diagram.puml`

## 3. VOPC (внутри OrderRideRealization)

Классы:
- «Boundary» RideUI
- «Control» RideController
- «Entity» Ride, Driver, Vehicle, Location, Payment, Rating, Passenger

Связи как в `diagrams/03_vopc_analysis_diagram.puml` (у Ride две ассоциации к Location: pickup и dropoff).  
Не добавлять PaymentGateway / LocationService / DriverRepository — их нет в этой модели.

## 4. Последовательности

| Фаза | Название | Участники | Суть |
|---|---|---|---|
| 1 | Search | Пассажир, RideUI, RideController, Driver, Location | поиск водителей |
| 2 | Create & cost | Пассажир, RideUI, RideController, Ride, Driver | createRide + calculateCost |
| 3 | Pay & assign | Пассажир, RideUI, RideController, Ride, Payment, Driver | оплата, затем assign |
| 4 | Execute & rate | Водитель, Пассажир, RideUI, RideController, Ride, Rating | старт, завершение, оценка |

Сообщения — дословно из `diagrams/04`…`07_sequence_*.puml`.

## 5. Кооперация

Те же объекты, что в VOPC (без Vehicle и Passenger на диаграмме сообщений — как в `08_collaboration_diagram.puml`): нумерованные сообщения 1–6.

## 6. Ключевые абстракции

Классы предметной области без лишних обратных ассоциаций; у Ride роли pickup и dropoff к Location.  
Справка: `diagrams/09_key_abstractions.puml`

## Экспорт

Скриншоты положить в `solution/lab2/img/` с именами `01_варианты_использования` … `09_ключевые_абстракции` (можно поверх PlantUML-PNG после проверки layout в VP).

## Готовый .vpp

Файл `vp/TaxiPark.vpp` мог остаться от старой модели. После правок PlantUML либо импортировать заново из `diagrams/*.puml`, либо править диаграммы вручную по этой инструкции.
