"""
DIP — Dependency Inversion Principle (принцип инверсии зависимостей).

Высокоуровневый OrderService зависит от абстракции Storage,
а не от конкретной реализации (файл, память, облако).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class Storage(Protocol):
    """Абстракция хранилища — верхний уровень зависит от неё."""

    def save(self, key: str, value: str) -> None: ...


class InMemoryStorage:
    """Низкоуровневая реализация — хранение в оперативной памяти."""

    def __init__(self) -> None:
        self._data: dict[str, str] = {}

    def save(self, key: str, value: str) -> None:
        self._data[key] = value
        print(f"[RAM] сохранено: {key} = {value}")


class FileStorage:
    """Низкоуровневая реализация — имитация записи в файл."""

    def save(self, key: str, value: str) -> None:
        print(f"[file] orders/{key}.txt <- {value}")


class CloudStorage:
    """Низкоуровневая реализация — имитация облачного хранилища."""

    def save(self, key: str, value: str) -> None:
        print(f"[cloud] bucket/orders/{key} <- {value}")


@dataclass(frozen=True)
class Order:
    order_id: str
    product: str
    price: int


class OrderService:
    """Высокоуровневый модуль: не знает, куда именно пишутся данные."""

    def __init__(self, storage: Storage) -> None:
        self._storage = storage

    def place_order(self, order: Order) -> None:
        if order.price <= 0:
            raise ValueError("Цена заказа должна быть положительной")
        payload = f"{order.product}:{order.price}"
        self._storage.save(order.order_id, payload)


def demo_dip() -> None:
    order = Order(order_id="ORD-7", product="Учебник по архитектуре", price=1200)

    OrderService(InMemoryStorage()).place_order(order)
    OrderService(FileStorage()).place_order(order)
    OrderService(CloudStorage()).place_order(order)
