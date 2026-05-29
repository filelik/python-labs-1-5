"""
Лабораторная работа 1.
Тема: отладка и тестирование программного обеспечения.

Улучшенная версия: расчет стоимости заказа выполняется с помощью dataclass,
Decimal и отдельной функции calculate_order. Такой код удобно отлаживать
пошагово и проверять unit-тестами.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP

MONEY = Decimal("0.01")


@dataclass(frozen=True)
class OrderItem:
    """Позиция заказа."""

    name: str
    price: Decimal
    quantity: int = 1

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Название товара не должно быть пустым")
        if self.price < 0:
            raise ValueError("Цена товара не может быть отрицательной")
        if self.quantity <= 0:
            raise ValueError("Количество товара должно быть больше нуля")

    @property
    def total(self) -> Decimal:
        """Стоимость позиции без скидки."""
        return self.price * self.quantity


@dataclass(frozen=True)
class OrderTotal:
    """Итоговые значения заказа."""

    subtotal: Decimal
    discount: Decimal
    tax: Decimal
    delivery: Decimal
    total: Decimal


def money(value: Decimal | int | float | str) -> Decimal:
    """Округляет денежное значение до копеек."""
    return Decimal(str(value)).quantize(MONEY, rounding=ROUND_HALF_UP)


def calculate_order(
    items: list[OrderItem],
    discount_percent: Decimal | int | float | str = 0,
    tax_percent: Decimal | int | float | str = 0,
    delivery: Decimal | int | float | str = 0,
) -> OrderTotal:
    """Рассчитывает сумму заказа с учетом скидки, налога и доставки."""
    if not items:
        raise ValueError("В заказе должна быть хотя бы одна позиция")

    discount_percent = Decimal(str(discount_percent))
    tax_percent = Decimal(str(tax_percent))
    delivery = Decimal(str(delivery))

    if not Decimal("0") <= discount_percent <= Decimal("100"):
        raise ValueError("Скидка должна быть в диапазоне от 0 до 100")
    if not Decimal("0") <= tax_percent <= Decimal("100"):
        raise ValueError("Налог должен быть в диапазоне от 0 до 100")
    if delivery < 0:
        raise ValueError("Стоимость доставки не может быть отрицательной")

    subtotal = sum((item.total for item in items), Decimal("0"))
    discount = subtotal * discount_percent / Decimal("100")
    taxable_amount = subtotal - discount
    tax = taxable_amount * tax_percent / Decimal("100")
    total = taxable_amount + tax + delivery

    return OrderTotal(
        subtotal=money(subtotal),
        discount=money(discount),
        tax=money(tax),
        delivery=money(delivery),
        total=money(total),
    )


def main() -> None:
    """Демонстрационный запуск программы."""
    items = [
        OrderItem("Ноутбук", Decimal("45000"), 1),
        OrderItem("Мышь", Decimal("1200"), 2),
        OrderItem("Клавиатура", Decimal("3500"), 1),
    ]

    # Точка останова для отладки: поставьте breakpoint на следующей строке.
    result = calculate_order(items, discount_percent=10, tax_percent=5, delivery=300)

    print("Лабораторная 1: отладка и тестирование")
    print("Состав заказа:")
    for item in items:
        print(f"- {item.name}: {item.quantity} x {item.price} = {item.total} руб.")
    print(f"Сумма без скидки: {result.subtotal} руб.")
    print(f"Скидка: {result.discount} руб.")
    print(f"Налог: {result.tax} руб.")
    print(f"Доставка: {result.delivery} руб.")
    print(f"Итого к оплате: {result.total} руб.")


if __name__ == "__main__":
    main()
