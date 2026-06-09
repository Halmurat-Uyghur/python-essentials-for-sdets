from pathlib import Path

import pytest

from shop import Order, load_catalog

DATA = Path(__file__).resolve().parent.parent / "data" / "catalog.json"


@pytest.fixture
def catalog():
    return load_catalog(DATA)


@pytest.fixture
def order():
    return Order()
