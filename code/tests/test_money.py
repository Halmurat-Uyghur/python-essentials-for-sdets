from shop import Money


def test_money_equality_is_by_value():
    assert Money(4200) == Money(4200)


def test_money_repr_is_readable():
    assert repr(Money(4200)) == "Money(cents=4200)"


def test_money_str_formats_dollars():
    assert str(Money(4200)) == "$42.00"


def test_money_orders_by_amount():
    assert Money(250) < Money(4200)


def test_money_is_hashable():
    prices = {Money(250), Money(250), Money(4200)}
    assert len(prices) == 2


def test_money_of_dollars():
    assert Money.of(42) == Money(4200)


def test_money_adds():
    assert Money(250) + Money(4200) == Money(4450)
