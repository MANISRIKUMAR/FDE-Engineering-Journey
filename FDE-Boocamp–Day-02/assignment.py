def calculate_bill(name, price, quantity):
    total = price * quantity
    if total>10000:
        discount=total*0.1
        total=total-discount
    return total
a=calculate_bill("Laptop", 50000, 2)
print(a)


