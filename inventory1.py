#smart retail inventory manangement

import csv

# Product Data
products = [
    {
        "product_id": "P101",
        "name": "Laptop",
        "category": "Electronics",
        "opening_stock": 100,
        "units_sold": 40,
        "units_returned": 5,
        "lead_time": 4,
        "unit_cost": 50000,
        "selling_price": 60000,
        "previous_sales": [30, 35, 40]
    },

    {
        "product_id": "P102",
        "name": "Mobile",
        "category": "Electronics",
        "opening_stock": 150,
        "units_sold": 80,
        "units_returned": 10,
        "lead_time": 3,
        "unit_cost": 20000,
        "selling_price": 28000,
        "previous_sales": [60, 70, 80]
    },

    {
        "product_id": "P103",
        "name": "Shampoo",
        "category": "Cosmetics",
        "opening_stock": 200,
        "units_sold": 90,
        "units_returned": 8,
        "lead_time": 2,
        "unit_cost": 100,
        "selling_price": 180,
        "previous_sales": [70, 80, 90]
    },

    {
        "product_id": "P104",
        "name": "Soap",
        "category": "Cosmetics",
        "opening_stock": 250,
        "units_sold": 120,
        "units_returned": 10,
        "lead_time": 3,
        "unit_cost": 40,
        "selling_price": 75,
        "previous_sales": [100, 110, 120]
    }
]

# -------------------------------------
# Calculating stock, profit and demand
# -------------------------------------

category_profit = {}

for product in products:

    current_stock = (
        product["opening_stock"]
        - product["units_sold"]
        + product["units_returned"]
    )

    profit = (
        product["selling_price"]
        - product["unit_cost"]
    ) * product["units_sold"]

    turnover_ratio = (
        product["units_sold"]
        / product["opening_stock"]
    )

    next_month_demand = (
        sum(product["previous_sales"])
        / len(product["previous_sales"])
    )

    product["current_stock"] = current_stock
    product["profit"] = profit
    product["turnover_ratio"] = turnover_ratio
    product["predicted_demand"] = next_month_demand

    print("\n--------------------------------")
    print("Product Name:", product["name"])
    print("Current Stock:", current_stock)
    print("Profit:", profit)
    print("Turnover Ratio:", round(turnover_ratio, 2))
    print("Predicted Demand:", round(next_month_demand))

    if current_stock < 50:
        print("Reorder Required")

    category = product["category"]

    if category not in category_profit:
        category_profit[category] = 0

    category_profit[category] += profit

# -------------------------------------
# Highest profit product
# -------------------------------------

highest_profit_product = max(
    products,
    key=lambda x: x["profit"]
)

print("\n================================")
print("Highest Profit Product")
print("================================")

print(highest_profit_product["name"])
print("Profit:", highest_profit_product["profit"])

# -------------------------------------
# Category-wise profit
# -------------------------------------

print("\n================================")
print("Category-wise Profit")
print("================================")

for category, value in category_profit.items():
    print(category, ":", value)

# -------------------------------------
# Sort products according to profit
# -------------------------------------

products.sort(
    key=lambda x: x["profit"],
    reverse=True
)

print("\n================================")
print("Products Sorted by Profit")
print("================================")

for product in products:
    print(product["name"], "-", product["profit"])

# -------------------------------------
# Export data to CSV
# -------------------------------------

with open("inventory_report.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Product ID",
        "Name",
        "Category",
        "Current Stock",
        "Profit",
        "Predicted Demand"
    ])

    for product in products:
        writer.writerow([
            product["product_id"],
            product["name"],
            product["category"],
            product["current_stock"],
            product["profit"],
            product["predicted_demand"]
        ])

print("\nCSV file created successfully.")

# -------------------------------------
# Read the CSV file
# -------------------------------------

print("\n================================")
print("Top Five Profitable Products")
print("================================")

with open("inventory_report.csv", "r") as file:

    reader = csv.reader(file)

    next(reader)

    data = list(reader)

    data.sort(
        key=lambda x: float(x[4]),
        reverse=True
    )

    for row in data[:5]:
        print(row)
