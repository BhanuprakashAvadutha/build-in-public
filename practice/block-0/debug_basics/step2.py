def add_gst(price: int) -> int:
    gst = 18
    return price + gst

tea = 100
bill = add_gst(tea)
print(bill)