from shop import Money


def test_catalog_is_keyed_by_sku(catalog):
    assert set(catalog) == {"BOOK", "PEN", "MUG"}


def test_catalog_loads_prices_as_money(catalog):
    assert catalog["BOOK"].price == Money(4200)


def test_catalog_tags_are_a_set(catalog):
    assert "bestseller" in catalog["BOOK"].tags


def test_bestsellers_via_comprehension(catalog):
    bestsellers = [p.sku for p in catalog.values() if "bestseller" in p.tags]
    assert bestsellers == ["BOOK", "MUG"]
