"""
LSP — Liskov Substitution Principle (принцип подстановки Барбары Лисков).

Подтипы должны заменять базовый тип без нарушения ожиданий вызывающего кода.
PremiumSubscription можно передать туда, где ожидается BillableSubscription.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Subscription:
    """Базовая подписка: пополнение баланса."""

    balance: int = 0

    def top_up(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть положительной")
        self.balance += amount


class BillableSubscription(Subscription):
    """Подписка, с которой можно списывать абонентскую плату."""

    def charge(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Сумма списания должна быть положительной")
        if amount > self.balance:
            raise ValueError("Недостаточно средств на балансе")
        self.balance -= amount


class PremiumSubscription(BillableSubscription):
    """Премиум-подписка ведёт себя как BillableSubscription — LSP соблюдён."""

    pass


class TrialSubscription(Subscription):
    """Пробная подписка не поддерживает списание — не наследует charge()."""

    pass


def apply_monthly_fee(subscription: BillableSubscription, fee: int) -> None:
    """Функция работает с любым BillableSubscription, включая Premium."""
    subscription.charge(fee)


def demo_lsp() -> None:
    premium = PremiumSubscription(balance=500)
    apply_monthly_fee(premium, 99)
    print(f"Баланс премиум-подписки после списания: {premium.balance}")

    trial = TrialSubscription(balance=0)
    trial.top_up(50)
    print(f"Баланс пробной подписки после пополнения: {trial.balance}")
