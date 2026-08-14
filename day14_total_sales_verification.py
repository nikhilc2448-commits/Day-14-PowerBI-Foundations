import pandas as pd

# Load the data
customers = pd.read_csv("Capstone Customers.csv")
orders = pd.read_csv("Capstone Orders.csv")


# Clean customer data
customers = customers.drop_duplicates()

for col in ["Region", "Segment"]:
    customers[col] = (
        customers[col]
        .astype("string")
        .str.strip()
        .str.title()
    )

customers = customers.dropna(subset=["Region", "Segment"])


# Clean order data
orders = orders.drop_duplicates()

orders["Category"] = (
    orders["Category"]
    .astype("string")
    .str.strip()
    .str.title()
)

# Keep orders linked to valid customers
valid_customer_ids = customers["CustomerID"].dropna().unique()

filtered_orders = orders[
    orders["CustomerID"].isin(valid_customer_ids)
]


# Check Power BI requirements
print("Day 14 - Power BI Verification")
print("--------------------------------")

print("Region values =", customers["Region"].nunique())
print("Category values =", filtered_orders["Category"].nunique())


# Calculate Total Sales
total_sales = filtered_orders["Sales"].sum()

print("Python Total Sales =", round(total_sales, 2))
print("Power BI Total Sales = 103644.70")

if round(total_sales, 2) == 103644.70:
    print("PASS: Python and Power BI Total Sales match.")
else:
    print("CHECK: Total Sales does not match.")