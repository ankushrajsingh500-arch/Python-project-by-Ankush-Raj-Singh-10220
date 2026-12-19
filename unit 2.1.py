import datetime

inventory = {
    101: {"name": "Laptop", "price": 40000, "stock": 5, "category": "Electronics"},
    102: {"name": "Mouse", "price": 500, "stock": 10, "category": "Accessories"},
    103: {"name": "Keyboard", "price": 1000, "stock": 8, "category": "Accessories"}
}

promo = {"Electronics", "Clothing"}
cart = []
categories = set()

while True:
    print("\nAvailable Products:")
    for code, item in inventory.items():
        print(code, item["name"], item["price"])

    try:
        code = int(input("Enter code (0 to stop): "))

        if code == 0:
            break

        if code not in inventory:
            print("Invalid code")
            continue

        qty = int(input("Enter quantity: "))

        if qty <= 0 or qty > inventory[code]["stock"]:
            print("Invalid quantity")
            continue

        item = inventory[code]
        item["stock"] -= qty
        cart.append((code, qty))
        categories.add(item["category"])

    except ValueError:
        print("Enter valid number")
        continue

total = sum(inventory[c]["price"] * q for c, q in cart)

discount = total * 0.10 if total >= 5000 else total * 0.05 if total >= 2000 else 0

gst = (total - discount) * 0.05
final = total - discount + gst

print("\n----- INVOICE -----")
for c, q in cart:
    print(inventory[c]["name"], "x", q)

print("Total:", total)
print("Discount:", discount)
print("GST:", gst)
print("Final Amount:", final)
print("Categories:", categories)
print("Promotional:", categories & promo)
print("Date:", datetime.datetime.now())