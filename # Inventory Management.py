# Inventory Management

# Sample list of product stock quantities
stock = [25, 0, 8, 15, 3, 0, 50, 7, 12]

print("Original Stock Quantities:")
print(stock)

# 1️⃣ Remove items with 0 stock
available_stock = [item for item in stock if item > 0]

print("\nAfter Removing Out-of-Stock Items:")
print(available_stock)

# 2️⃣ Add restock (add 50 units) to items below 10
for i in range(len(available_stock)):
    if available_stock[i] < 10:
        available_stock[i] += 50

print("\nAfter Restocking Items Below 10 Units:")
print(available_stock)

# 3️⃣ Find total inventory count
total_inventory = sum(available_stock)

print("\nTotal Inventory Count:", total_inventory)