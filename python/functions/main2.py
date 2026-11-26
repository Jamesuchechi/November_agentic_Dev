def add_vat(amount):
    return amount * 1.075

def create_receipt(item, price):
    final_price = add_vat(price)  
    return f"Item: {item} | Total (with VAT): ₦{final_price:,.2f}"

print(create_receipt("Wireless Mouse", 15000))

