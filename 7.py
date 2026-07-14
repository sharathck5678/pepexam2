products = [
    {"name": "Laptop", "price": 50000, "category": "Electronics", "quantity": 4},
    {"name": "Mouse", "price": 800, "category": "Electronics", "quantity": 15},
    {"name": "Keyboard", "price": 1500, "category": "Electronics", "quantity": 3},
    {"name": "Chair", "price": 2500, "category": "Furniture", "quantity": 8},
    {"name": "Table", "price": 6000, "category": "Furniture", "quantity": 2},
    {"name": "Notebook", "price": 100, "category": "Stationery", "quantity": 25}
]

def low_stock(products, threshold=5):
    for product in products:
        if product["quantity"] < threshold:
            yield product

def expensive_items(products, min_price=1000):
    for product in products:
        if product["price"] > min_price:
            yield product

updated_products = list(
    map(
        lambda p: {
            "name": p["name"],
            "price": p["price"] * 1.10,
            "category": p["category"],
            "quantity": p["quantity"]
        },
        products
    )
)

print("Products after 10% price increase:")
for item in updated_products:
    print(item)

in_stock = list(filter(lambda p: p["quantity"] > 0, updated_products))

print("In-stock Products:")
for item in in_stock:
    print(item)

print("Low Stock Products:")
for item in low_stock(updated_products):
    print(item)

print("Expensive Products:")
for item in expensive_items(updated_products):
    print(item)