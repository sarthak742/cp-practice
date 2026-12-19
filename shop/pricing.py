prices = {"apple":30 , "bread":45}
def get_price(item):
    return prices[item]*100
def apply_discount(price):
    discount = 10
    discount_amount = (price * discount) / 100
    if discount_amount < 0:
        discount_amount = 0
    final_price = price - discount_amount
    return final_price