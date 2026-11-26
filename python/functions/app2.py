def calculate_total(price, tax_rate=1.3):

    total = price * (1 + tax_rate)
    return round(total, 2)

receipt = calculate_total(1000) 
print(receipt)