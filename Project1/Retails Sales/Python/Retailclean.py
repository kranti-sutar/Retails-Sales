import pandas as pd
import numpy as np

df = pd.read_csv("retail_sales.csv")

#print("First 5 rows:")
#print(df.head())

#print("\nDataset shape:")
#print(df.shape)

#print("\nColumn names:")
#print(df.columns)

# Identify missing values
#print(df.isnull().sum())
# Convert numeric columns first
#if "Sales" in df.columns:
#    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
#    df["Sales"] = df["Sales"].fillna(df["Sales"].median())

#if "Profit" in df.columns:
#    df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")
#    df["Profit"] = df["Profit"].fillna(df["Profit"].median())

# Fill missing categorical values with mode
#if "Category" in df.columns:
#    df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

#print("\nMissing values after treatment:")
#print(df.isnull().sum())

#print("Duplicate rows:", df.duplicated().sum())

#before_rows = len(df)
#duplicate_count = df.duplicated().sum()

#df = df.drop_duplicates()

#after_rows = len(df)

#print("Before rows:", before_rows)
#print("Duplicates:", duplicate_count)
#print("After rows:", after_rows)

# Convert date column
#if "Order_Date" in df.columns:
#    df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
#elif "Date" in df.columns:
#    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Convert numeric columns
#if "Sales" in df.columns:
#    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")

#if "Profit" in df.columns:
#    df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")

#print(df.dtypes)

# Find negative sales
if "Sales" in df.columns:
    invalid_sales = df[df["Sales"] < 0]
    print("Negative / invalid sales:")
    print(invalid_sales)

    print("Number of negative sales:", (df["Sales"] < 0).sum())

#if "Sales" in df.columns:
#    df = df[df["Sales"] >= 0]

#print("Data after removing negative sales:")
#print(df)




