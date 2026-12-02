import pandas as pd

# Read CSV file
df = pd.read_csv("retail_sails_analytical.csv", sep="\t")

#print("Column names:")
#print(df.columns.tolist())

#print("\nFirst 5 rows:")
#print(df.head())

# Convert OrderDate to datetime
df["OrderDate"] = pd.to_datetime(df["OrderDate"])

# Create analytical columns
df["Year"] = df["OrderDate"].dt.year
df["Month"] = df["OrderDate"].dt.month
df["Quarter"] = df["OrderDate"].dt.quarter

# Profit Margin
df["Profit_Margin"] = (df["Profit"] / df["Sales"]) * 100

# Order Value
df["Order_Value"] = df["Sales"]

# Customer Segment
df["Customer_Segment"] = df["Sales"].apply(
    lambda x: "High Value" if x >= 5000
    else "Medium Value" if x >= 2000
    else "Low Value"
)

print("\n===== RETAIL SALES ANALYSIS =====")

print("\nFirst 5 rows:")
print(df.head())

print("\nShape:")
print(df.shape)

print("\nAnalytical Columns:")
print(df[[
    "Year",
    "Month",
    "Quarter",
    "Profit_Margin",
    "Order_Value",
    "Customer_Segment"
]].head())

# Save cleaned/analytical data
df.to_csv("retail_sails_analytical.csv", index=False)

print("\nAnalytical CSV file created successfully!")