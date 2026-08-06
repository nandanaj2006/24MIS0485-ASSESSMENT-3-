import csv

# -----------------------------------
# Train data
# -----------------------------------

trains = [
    {
        "train_number": 101,
        "route": "Chennai-Bangalore",
        "total_seats": 500,
        "booked_seats": 450,
        "waiting_list": 30,
        "ticket_fare": 500,
        "cancellation_count": 20,
        "distance": 350
    },

    {
        "train_number": 102,
        "route": "Chennai-Coimbatore",
        "total_seats": 400,
        "booked_seats": 250,
        "waiting_list": 10,
        "ticket_fare": 450,
        "cancellation_count": 15,
        "distance": 500
    },

    {
        "train_number": 103,
        "route": "Chennai-Madurai",
        "total_seats": 600,
        "booked_seats": 550,
        "waiting_list": 45,
        "ticket_fare": 600,
        "cancellation_count": 25,
        "distance": 450
    },

    {
        "train_number": 104,
        "route": "Chennai-Trichy",
        "total_seats": 300,
        "booked_seats": 120,
        "waiting_list": 5,
        "ticket_fare": 350,
        "cancellation_count": 10,
        "distance": 330
    }
]

# -----------------------------------
# Revenue calculations
# -----------------------------------

for train in trains:

    occupancy_ratio = (
        train["booked_seats"] /
        train["total_seats"]
    ) * 100

    actual_revenue = (
        train["booked_seats"] -
        train["cancellation_count"]
    ) * train["ticket_fare"]

    revenue_per_km = (
        actual_revenue /
        train["distance"]
    )

    train["occupancy_ratio"] = occupancy_ratio
    train["actual_revenue"] = actual_revenue
    train["revenue_per_km"] = revenue_per_km

    print("\n-----------------------------------")
    print("Train Number:", train["train_number"])
    print("Route:", train["route"])
    print("Occupancy Ratio:", round(occupancy_ratio, 2))
    print("Revenue:", actual_revenue)
    print("Revenue per kilometre:",
          round(revenue_per_km, 2))

# -----------------------------------
# High-demand trains
# -----------------------------------

print("\n===================================")
print("HIGH-DEMAND TRAINS")
print("===================================")

for train in trains:
    if train["waiting_list"] > 20:
        print(train["route"])

# -----------------------------------
# Occupancy below 50%
# -----------------------------------

print("\n===================================")
print("TRAINS BELOW 50% OCCUPANCY")
print("===================================")

for train in trains:
    if train["occupancy_ratio"] < 50:
        print(train["route"])

# -----------------------------------
# Route with maximum revenue
# -----------------------------------

highest_revenue_train = max(
    trains,
    key=lambda x: x["actual_revenue"]
)

print("\n===================================")
print("ROUTE WITH MAXIMUM REVENUE")
print("===================================")

print("Route:", highest_revenue_train["route"])
print("Revenue:",
      highest_revenue_train["actual_revenue"])

# -----------------------------------
# Sort trains by revenue
# -----------------------------------

trains.sort(
    key=lambda x: x["actual_revenue"],
    reverse=True
)

print("\n===================================")
print("TRAINS SORTED BY REVENUE")
print("===================================")

for train in trains:
    print(
        train["route"],
        "-",
        train["actual_revenue"]
    )

# -----------------------------------
# Generate CSV report
# -----------------------------------

with open(
        "railway_report.csv",
        "w",
        newline=""
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "Train Number",
        "Route",
        "Occupancy Ratio",
        "Revenue",
        "Revenue per KM"
    ])

    for train in trains:
        writer.writerow([
            train["train_number"],
            train["route"],
            round(train["occupancy_ratio"], 2),
            train["actual_revenue"],
            round(train["revenue_per_km"], 2)
        ])

print("\nCSV report created successfully.")

# -----------------------------------
# Read CSV file
# -----------------------------------

print("\n===================================")
print("TOP THREE REVENUE-GENERATING TRAINS")
print("===================================")

with open("railway_report.csv", "r") as file:

    reader = csv.reader(file)

    next(reader)

    data = list(reader)

    data.sort(
        key=lambda x: float(x[3]),
        reverse=True
    )

    for row in data[:3]:
        print(row)
