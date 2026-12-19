from shop.utils import format_money
from shop.checkout import total
from shop.inventory import get_stock
from shop.pricing import get_price, apply_discount

def test_format_money():
    assert format_money(3) == "₹3.00"
def test_get_stock():
    assert get_stock("apple") == 30
def test_get_price():   
    assert get_price("bread") == 4500
def test_apply_discount():
    assert apply_discount(100) == 90.0
def test_total():
    cart = ["apple", "bread"]
    assert total(cart) == 6750.0
