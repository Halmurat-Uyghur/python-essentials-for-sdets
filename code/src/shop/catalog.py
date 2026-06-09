from __future__ import annotations

import json
from pathlib import Path

from .money import Money


class Product:
    def __init__(self, sku: str, name: str, price: Money, tags: set[str], stock: int) -> None:
        self.sku = sku
        self.name = name
        self.price = price
        self.tags = tags
        self.stock = stock

    def __repr__(self) -> str:
        return f"Product(sku={self.sku!r}, price={self.price}, stock={self.stock})"


def load_catalog(path: Path) -> dict[str, Product]:
    """Read a JSON catalog file and return products keyed by SKU."""
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    return {
        item["sku"]: Product(
            sku=item["sku"],
            name=item["name"],
            price=Money(item["price_cents"]),
            tags=set(item["tags"]),
            stock=item["stock"],
        )
        for item in raw["products"]
    }
