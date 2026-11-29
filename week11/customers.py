# Question 1
# I would use .get() when a dictionary key might not exist and I want to
# avoid an error by providing a default value. I would use bracket notation
# when I know the key exists and need its value. My rule of thumb is to use
# .get() for optional information and brackets for required information.

# Question 2
# Exercise 8 reminds me of Excel's SUMIF or SUMIFS functions because both
# calculate totals based on categories such as region. Python is more useful
# for large datasets because it can automate calculations, process large
# amounts of data, and handle more complex operations without manually
# editing formulas or cells.

# ==========================================
# EXERCISE 1 - One Customer
# ==========================================

customer = {
    "name": "Alice",
    "email": "alice@email.com",
    "tier": "gold",
    "ytd_spend": 1250
}

print("EXERCISE 1")

print(customer["name"])
print(customer["email"])
print(customer["tier"])
print(customer["ytd_spend"])

print(customer)


# ==========================================
# EXERCISE 2 - Update and Add
# ==========================================

print("\nEXERCISE 2")

# Add phone field
customer["phone"] = "555-123-4567"
print(customer)

# Update tier
customer["tier"] = "platinum"
print(customer)

# Delete email field
del customer["email"]
print(customer)


# ==========================================
# EXERCISE 3 - Safe Lookup
# ==========================================

print("\nEXERCISE 3")

# .get() returns the default if the key doesn't exist
email = customer.get("email", "no email on file")
print(email)

# Bracket notation raises a KeyError
try:
    print(customer["email"])
except KeyError:
    print("KeyError: email does not exist in the dictionary")


# ==========================================
# EXERCISE 4 - Iterate
# ==========================================

print("\nEXERCISE 4")

# .items() returns both keys and values
for key, value in customer.items():
    print(f"{key}: {value}")

# Without .items(), the loop only returns keys
for key in customer:
    print(key)


# ==========================================
# EXERCISE 5 - Lookup Table
# ==========================================

print("\nEXERCISE 5")

tier_discounts = {
    "bronze": 0,
    "silver": 0.05,
    "gold": 0.10,
    "platinum": 0.15
}

tier = customer["tier"]

# Look up discount, defaulting to 0
discount = tier_discounts.get(tier, 0)

purchase_price = 200
final_price = purchase_price * (1 - discount)

print(f"Tier: {tier}")
print(f"Discount rate: {discount:.0%}")
print(f"Final price: ${final_price:.2f}")


# ==========================================
# EXERCISE 6 - List of Dictionaries
# ==========================================

print("\nEXERCISE 6")

customers = [
    {"name": "Alice", "tier": "platinum"},
    {"name": "Bob", "tier": "gold"},
    {"name": "Charlie", "tier": "silver"}
]

purchase_price = 300

for customer_info in customers:
    name = customer_info["name"]
    tier = customer_info["tier"]

    discount_rate = tier_discounts.get(tier, 0)
    discount_amount = purchase_price * discount_rate

    print(
        f"Name: {name} | "
        f"Tier: {tier} | "
        f"Discount: ${discount_amount:.2f}"
    )


# ==========================================
# EXERCISE 7 - Nested Catalog
# ==========================================

print("\nEXERCISE 7")

catalog = {
    "Widget A": {
        "price": 9.99,
        "stock": 150
    },
    "Gadget C": {
        "price": 49.99,
        "stock": 8
    }
}

for product, details in catalog.items():
    if details["stock"] < 20:
        print(
            f"LOW STOCK: {product} "
            f"(Only {details['stock']} remaining)"
        )


# ==========================================
# EXERCISE 8 - Sales by Region
# ==========================================

print("\nEXERCISE 8")

transactions = [
    {"region": "South", "amount": 300},
    {"region": "North", "amount": 150},
    {"region": "South", "amount": 200}
]

sales_summary = {}

# Accumulate sales by region
for transaction in transactions:
    region = transaction["region"]
    amount = transaction["amount"]

    sales_summary[region] = sales_summary.get(region, 0) + amount

# Print summary sorted alphabetically by region
for region in sorted(sales_summary):
    print(f"{region}: ${sales_summary[region]:.2f}")
