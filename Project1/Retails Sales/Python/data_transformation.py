
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_DIR / "data" / "processed" / "cleaned_retail_sales.csv"
OUTPUT_DIR = PROJECT_DIR / "data" / "processed"
OUTPUT_FILE = OUTPUT_DIR / "transformed_retail_sales.csv"


def transform_data():
    if not INPUT_FILE.exists():
        print("Cleaned dataset not found. Run data_cleaning.py first.")
        return

    df = pd.read_csv(INPUT_FILE)

    # Convert date column if available
    date_columns = [
        col for col in df.columns
        if col.strip().lower() in ["order_date", "date", "orderdate"]
    ]

    if date_columns:
        date_col = date_columns[0]
        df[date_col] = pd.to_datetime(df[date_col], errors="coerce")
        df["Year"] = df[date_col].dt.year
        df["Month"] = df[date_col].dt.month
        df["Month_Name"] = df[date_col].dt.month_name()
        df["Quarter"] = df[date_col].dt.to_period("Q").astype(str)
        print("Date features created.")

    # Convert numeric-looking columns where possible
    for col in df.columns:
        if df[col].dtype == "object":
            converted = pd.to_numeric(df[col], errors="coerce")
            if converted.notna().sum() == df[col].notna().sum():
                df[col] = converted

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)

    print("Transformation completed successfully!")
    print("Dataset shape:", df.shape)
    print("Columns:", df.columns.tolist())
    print("Saved file:", OUTPUT_FILE)


if __name__ == "__main__":
    transform_data()
