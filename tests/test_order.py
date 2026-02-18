from src.restaurant import Restaurant
import pytest

def test_add_items_and_total():
    rest=Restaurant()
    rest.create_order(1)

    order=rest.get_order(1)
    order.add_item("pizza")
    order.add_item("coffee")

    assert order.get_total() == 15
    assert order.get_items() == ["pizza", "coffee"]

def test_invalid_item():
        rest = Restaurant()
        rest.create_order(2)

        order = rest.get_order(2)

        with pytest.raises(ValueError):
            order.add_item("icecream")

def test_multiple_tables():
    rest = Restaurant()

    rest.create_order(1)
    rest.create_order(2)

    order1 = rest.get_order(1)
    order2 = rest.get_order(2)

    order1.add_item("burger")
    order2.add_item("pizza")

    assert order1.get_total() == 8.0
    assert order2.get_total() == 12.0

