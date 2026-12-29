"""
Интернет-магазин получает события об изменении статусов заказов из нескольких микросервисов.
Из-за задержек сети старое событие может прийти позже нового. 
У каждого события есть номер версии.
Необходимо восстановить актуальный статус каждого заказа, 
используя событие с максимальной версией. 
При одинаковых версиях сохраняется первое полученное событие.

Входные данные:
    events = [
        (101, "CREATED", 1),
        (102, "CREATED", 1),
        (101, "DELIVERED", 4),
        (101, "PAID", 2),
        (102, "CANCELLED", 3),
        (102, "PAID", 2),
        (103, "CREATED", 1)
    ]


expected result:
    {
        101: "DELIVERED",
        102: "CANCELLED",
        103: "CREATED",
    }
"""
from pprint import pprint

def events_checker(events: list) -> dict:
    orders = {}
    for order_id, status, version in events:
        if order_id not in orders or version > orders[order_id]["version"]:
            orders[order_id] = {
                "status": status,
                "version": version
            }

    result = {}
    for order_id, data in orders.items():
        result[order_id] = data["status"]

    return result


events = [
    (101, "CREATED", 1),
    (102, "CREATED", 1),
    (101, "DELIVERED", 4),
    (101, "PAID", 2),
    (102, "CANCELLED", 3),
    (102, "PAID", 2),
    (103, "CREATED", 1)
]

pprint(events_checker(events))
