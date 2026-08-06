import csv

# -----------------------------------
# Stock data
# -----------------------------------

stocks = [
    {
        "investor_id": 1,
        "stock_symbol": "AAPL",
        "quantity": 20,
        "buy_price": 150,
        "current_price": 180,
        "sector": "Technology",
        "dividend": 200
    },

    {
        "investor_id": 2,
        "stock_symbol": "MSFT",
        "quantity": 15,
        "buy_price": 250,
        "current_price": 300,
        "sector": "Technology",
        "dividend": 150
    },

    {
        "investor_id": 3,
        "stock_symbol": "TSLA",
        "quantity": 10,
        "buy_price": 700,
        "current_price": 800,
        "sector": "Automobile",
        "dividend": 100
    },

    {
        "investor_id": 4,
        "stock_symbol": "INFY",
        "quantity": 30,
        "buy_price": 1400,
        "current_price": 1600,
        "sector": "Information Technology",
        "dividend": 250
    }
]

# -----------------------------------
# Calculations
# -----------------------------------

sector_exposure = {}

for stock in stocks:

    investment_value = (
        stock["quantity"] *
        stock["buy_price"]
    )

    current_value = (
        stock["quantity"] *
        stock["current_price"]
    )

    profit = (
        current_value -
        investment_value +
        stock["dividend"]
    )

    percentage_return = (
        profit / investment_value
    ) * 100

    stock["investment_value"] = investment_value
    stock["current_value"] = current_value
    stock["profit"] = profit
    stock["percentage_return"] = percentage_return

    print("\n--------------------------------")
    print("Investor ID:", stock["investor_id"])
    print("Stock Symbol:", stock["stock_symbol"])
    print("Investment Value:", investment_value)
    print("Current Value:", current_value)
    print("Profit:", profit)
    print("Percentage Return:",
          round(percentage_return, 2), "%")

    sector = stock["sector"]

    if sector not in sector_exposure:
        sector_exposure[sector] = 0

    sector_exposure[sector] += current_value

# -----------------------------------
# Best-performing stock
# -----------------------------------

best_stock = max(
    stocks,
    key=lambda x: x["profit"]
)

print("\n================================")
print("BEST-PERFORMING STOCK")
print("================================")

print(best_stock["stock_symbol"])
print("Profit:", best_stock["profit"])

# -----------------------------------
# Worst-performing stock
# -----------------------------------

worst_stock = min(
    stocks,
    key=lambda x: x["profit"]
)

print("\n================================")
print("WORST-PERFORMING STOCK")
print("================================")

print(worst_stock["stock_symbol"])
print("Profit:", worst_stock["profit"])

# -----------------------------------
# Sector-wise exposure
# -----------------------------------

print("\n================================")
print("SECTOR-WISE EXPOSURE")
print("================================")

for sector, value in sector_exposure.items():
    print(sector, ":", value)

# -----------------------------------
# Rank investors
# -----------------------------------

stocks.sort(
    key=lambda x: x["percentage_return"],
    reverse=True
)

print("\n================================")
print("INVESTOR RANKING")
print("================================")

rank = 1

for stock in stocks:
    print(
        rank,
        stock["investor_id"],
        stock["stock_symbol"],
        round(stock["percentage_return"], 2),
        "%"
    )

    rank += 1

# -----------------------------------
# Create CSV report
# -----------------------------------

with open(
        "portfolio_report.csv",
        "w",
        newline=""
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "Investor ID",
        "Stock Symbol",
        "Investment Value",
        "Current Value",
        "Profit",
        "Percentage Return"
    ])

    for stock in stocks:
        writer.writerow([
            stock["investor_id"],
            stock["stock_symbol"],
            stock["investment_value"],
            stock["current_value"],
            stock["profit"],
            round(stock["percentage_return"], 2)
        ])

print("\nPortfolio report created successfully.")

# -----------------------------------
# Read the report
# -----------------------------------

print("\n================================")
print("PORTFOLIO REPORT")
print("================================")

with open("portfolio_report.csv", "r") as file:

    reader = csv.reader(file)

    for row in reader:
        print(row)
