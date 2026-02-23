# E-Commerce Cart System

# Sample list of product prices in cart
cart = [1500, 2000, 1500, 800, 1200, 2000]

print("Original Cart Prices:")
print(cart)

# 1️⃣ Remove duplicate items
unique_cart = list(set(cart))
print("\nCart After Removing Duplicates:")
print(unique_cart)

# 2️⃣ Calculate total
total = sum(unique_cart)
print("\nTotal Before Discount: ₹", total)

# 3️⃣ Apply 10% discount if total > 5000
if total > 5000:
    discount = total * 0.10
    total -= discount
    print("Discount Applied (10%): ₹", discount)
else:
    print("No Discount Applied")

# 4️⃣ Add GST 18%
gst = total * 0.18
final_amount = total + gst

print("GST (18%): ₹", round(gst, 2))
print("Final Payable Amount: ₹", round(final_amount, 2))