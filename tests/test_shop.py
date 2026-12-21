from shop.utils import format_money
from shop.checkout import total
from shop.inventory import get_stock
from shop.pricing import get_price, apply_discount

def test_format_money():
    assert format_money(3) == "₹3.00"
def test_get_stock():
    assert get_stock("apple") == 30
def test_get_price():   
    assert get_price("bread") == 45
def test_apply_discount():
    assert apply_discount(200) == 180.0
def test_total():
    cart = ["apple", "bread"]
    assert total(cart) == 67.5
