"""Unit-тесты для лабораторной работы 1."""

from decimal import Decimal

import pytest

from app import OrderItem, calculate_order, money


def test_order_item_total() -> None:
    item = OrderItem("Книга", Decimal("250.50"), 3)
    assert item.total == Decimal("751.50")


def test_calculate_order_without_discount_and_tax() -> None:
    result = calculate_order([OrderItem("Товар", Decimal("100"), 2)])
    assert result.subtotal == Decimal("200.00")
    assert result.total == Decimal("200.00")


def test_calculate_order_with_discount_tax_and_delivery() -> None:
    items = [OrderItem("Товар 1", Decimal("1000"), 1), OrderItem("Товар 2", Decimal("500"), 2)]
    result = calculate_order(items, discount_percent=10, tax_percent=5, delivery=150)
    assert result.subtotal == Decimal("2000.00")
    assert result.discount == Decimal("200.00")
    assert result.tax == Decimal("90.00")
    assert result.delivery == Decimal("150.00")
    assert result.total == Decimal("2040.00")


def test_money_rounding() -> None:
    assert money("10.235") == Decimal("10.24")


def test_empty_order_raises_error() -> None:
    with pytest.raises(ValueError, match="хотя бы одна"):
        calculate_order([])


def test_invalid_discount_raises_error() -> None:
    with pytest.raises(ValueError, match="Скидка"):
        calculate_order([OrderItem("Товар", Decimal("100"))], discount_percent=120)


def test_negative_price_raises_error() -> None:
    with pytest.raises(ValueError, match="Цена"):
        OrderItem("Ошибка", Decimal("-1"))


def test_zero_quantity_raises_error() -> None:
    with pytest.raises(ValueError, match="Количество"):
        OrderItem("Ошибка", Decimal("100"), 0)
