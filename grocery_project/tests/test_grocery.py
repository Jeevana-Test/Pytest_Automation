from grocery_project.srcs.grocery_utils import(  add_item,
    remove_item,
    update_item,
    calculate_total,
    list_items)

import pytest
def test_add_item():
    cart={}
    result=add_item(cart,"apple",5,2.7)
    assert result =={"apple": {"quantity": 5, "price": 2.7}}
def test_remove_item():
    cart={"apple": {"quantity": 5, "price": 2.5}}
    resu=remove_item(cart,"apple")
    assert resu=={}

def test_update_item():
    cart={"apple": {"quantity": 5, "price": 2.7}}
    res=update_item(cart,"apple",10)
    assert res["apple"]["quantity"] == 10
def test_calculate_total():
    cart = {
        "apple": {"quantity": 5, "price": 2.0},
        "milk": {"quantity": 2, "price": 3.0}
    }
    result = calculate_total(cart)
    assert result == 5*2.0 + 2*3.0

def test_list_items():
    cart = {"apple": {"quantity":5, "price": 2.7}}
    result = list_items(cart)
    assert "apple" in result
    assert "quantity=5" in result
    assert "price=2.7" in result
