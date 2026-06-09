from __future__ import annotations

from dataclasses import dataclass

from .catalog import Product
from .errors import OutOfStockError
from .money import Money


@dataclass
class LineItem:
    product: Product
    quantity: int

    @property
    def total(self) -> Money:
        return Money(self.product.price.cents * self.quantity)


class Order:
    def __init__(self) -> None:
        self._items: list[LineItem] = []

    def add(self, product: Product, quantity: int = 1) -> None:
        if quantity > product.stock:
            raise OutOfStockError(product.sku, quantity, product.stock)
        self._items.append(LineItem(product, quantity))

    @property
    def line_count(self) -> int:
        return len(self._items)

    def subtotal(self) -> Money:
        return sum((item.total for item in self._items), start=Money(0))
