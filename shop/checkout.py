from shop.pricing import get_price,apply_discount
def total(cart):
    subtotal=0
    for item in cart:
        subtotal = subtotal + get_price(item)
    final = apply_discount(subtotal)   #discount applied
    return final