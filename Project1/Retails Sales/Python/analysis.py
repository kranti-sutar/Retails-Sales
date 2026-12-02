
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "processed" / "transformed_retail_sales.csv"


def analyze_data():
    if not DATA_FILE.exists():
        print("Transformed dataset not found. Run data_transformation.py first.")
        return

    df = pd.read_csv(DATA_FILE)

    print("=" * 50)
    print("RETAIL SALES DATA ANALYSIS")
    print("=" * 50)

    print("\n1. Dataset Overview")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    print("\n2. Column Names")
    print(df.columns.tolist())

    print("\n3. Missing Values")
    print(df.isnull().sum().sort_values(ascending=False))

    print("\n4. Numerical Summary")
    print(df.describe(include="number").round(2))

    # Sales analysis
    if "Sales" in df.columns:
        print("\n5. Total Sales:", round(df["Sales"].sum(), 2))

    # Profit analysis
    if "Profit" in df.columns:
        print("Total Profit:", round(df["Profit"].sum(), 2))

    # Order analysis
    if "Order_ID" in df.columns:
        print("Unique Orders:", df["Order_ID"].nunique())

    # Customer analysis
    if "Customer_ID" in df.columns:
        print("Unique Customers:", df["Customer_ID"].nunique())

    # Category analysis
    if "Category" in df.columns and "Sales" in df.columns:
        print("\n6. Sales by Category")
        print(
            df.groupby("Category")["Sales"]
            .sum()
            .sort_values(ascending=False)
            .round(2)
        )

    # Region analysis
    if "Region" in df.columns and "Sales" in df.columns:
        print("\n7. Sales by Region")
        print(
            df.groupby("Region")["Sales"]
            .sum()
            .sort_values(ascending=False)
            .round(2)
        )

    # Top 10 products
    if "Product_Name" in df.columns and "Sales" in df.columns:
        print("\n8. Top 10 Products by Sales")
        print(
            df.groupby("Product_Name")["Sales"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .round(2)
        )

    print("\nAnalysis completed!")


if __name__ == "__main__":
    analyze_data()
