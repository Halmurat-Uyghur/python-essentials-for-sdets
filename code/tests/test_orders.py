import pytest

from shop import Money, OutOfStockError


def test_subtotal_sums_line_items(order, catalog):
    order.add(catalog["BOOK"], 2)
    order.add(catalog["PEN"], 3)
    assert order.subtotal() == Money(4200 * 2 + 250 * 3)


def test_empty_order_subtotal_is_zero(order):
    assert order.subtotal() == Money(0)


def test_adding_out_of_stock_raises(order, catalog):
    with pytest.raises(OutOfStockError, match="MUG: requested 1 but only 0 in stock"):
        order.add(catalog["MUG"], 1)


def test_add_defaults_to_one(order, catalog):
    order.add(catalog["BOOK"])
    assert order.line_count == 1
