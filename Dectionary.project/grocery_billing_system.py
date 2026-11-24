
# ==========================================
# DICTIONARY LABORATORY PROJECT
# Grocery Shop Billing System
# ==========================================

# 1. Available products and their prices

prices = {
    "rice": 75,
    "oil": 185,
    "sugar": 120,
    "milk": 95,
    "egg": 12,
    "flour": 65,
    "salt": 40,
    "lentil": 130,
    "potato": 45,
    "onion": 80,
    "tea": 250,
    "coffee": 450,
    "biscuit": 50,
    "soap": 70,
    "shampoo": 180
}

# Display available products

print("=" * 50)
print("          WELCOME TO GROCERY SHOP")
print("=" * 50)

print("\nAvailable Products:")

for item, price in prices.items():
    print(f"{item:<15} Tk {price:.2f}")


# 2. Create an empty order dictionary

order = {}

# 3. Ask the customer for number of order entries

entries = int(input("\nHow many order entries? "))


# 4. Take product names and quantities from the user

for i in range(entries):

    print(f"\nOrder Entry {i + 1}")

    item = input("Enter product name: ").lower().strip()

    # 5 and 6. Check product availability

    if item not in prices:
        print(f"{item} is not available.")
        continue

    # 7. Check whether quantity is positive

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Invalid quantity. Please enter a positive quantity.")
        continue

    # 8 and 9. Combine repeated products

    order[item] = order.get(item, 0) + quantity

    print(f"{item} added successfully.")


# 10. Display the final combined order

print("\n" + "=" * 50)
print("          FINAL COMBINED ORDER")
print("=" * 50)

print("Final order:", order)


# 11. Create a bill dictionary

bill = {}

subtotal = 0

# 12 and 13. Calculate item totals and subtotal

for item, quantity in order.items():

    unit_price = prices[item]

    total = quantity * unit_price

    bill[item] = {
        "quantity": quantity,
        "unit_price": unit_price,
        "total": total
    }

    subtotal += total


# 14. Calculate discount

if subtotal >= 1000:
    discount = subtotal * 0.05
else:
    discount = 0


# 15. Calculate VAT after discount

vat = (subtotal - discount) * 0.02


# 16. Calculate final payable amount

final_amount = subtotal - discount + vat


# 17. Display the itemised grocery bill

print("\n")
print("=" * 55)
print("                 GROCERY SHOP BILL")
print("=" * 55)

print(f"{'Item':<15}{'Quantity':<10}{'Unit Price':<15}{'Total'}")

print("-" * 55)

for item, details in bill.items():

    print(
        f"{item:<15}"
        f"{details['quantity']:<10}"
        f"{details['unit_price']:<15.2f}"
        f"{details['total']:.2f}"
    )

print("-" * 55)


# 18. Display monetary values with two decimal places

print(f"{'Subtotal:':<30} Tk {subtotal:.2f}")

print(f"{'Discount (5%):':<30} Tk {discount:.2f}")

print(f"{'VAT (2%):':<30} Tk {vat:.2f}")

print("-" * 55)

print(f"{'Final amount:':<30} Tk {final_amount:.2f}")

print("=" * 55)


# Display complete bill dictionary

print("\nComplete Bill Dictionary:")
print(bill)

print("\nThank you for shopping with us!")
