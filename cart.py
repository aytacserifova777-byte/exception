cart = [("alma", "1.5", "6"), ("çörək", "0.8", "2"), ("süd", "iki", "1"), ("pendir", "9.5", "1")]

prices = {}

for product, price, quantity in cart:
    try:
        price = float(price)
        quantity = int(quantity)
        prices[product] = price * quantity
    except ValueError:
        print(f"{product}: məlumat səhvdir")

print("Məhsullar:", prices)

expensive = []

for product, amount in prices.items():
    if amount > 5:
        expensive.append(product)

print("5 AZN-dən çox olanlar:", expensive)

def total(prices):
    return sum(prices.values())

amount = total(prices)
print("Ümumi məbləğ:", amount)

if amount > 20:
    discount = amount * 0.10
    final_amount = amount - discount
    print("10% endirim:", discount)
    print("Endirimdən sonra:", final_amount)
else:
    print("Endirim yoxdur")