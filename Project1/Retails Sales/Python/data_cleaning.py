
import pandas as pd
from pathlib import Path

# Project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_FILE = PROJECT_DIR / "data" / "raw" / "retail_sales 2.csv"
OUTPUT_DIR = PROJECT_DIR / "data" / "processed"
OUTPUT_FILE = OUTPUT_DIR / "cleaned_retail_sales.csv"


def clean_data():
    # Check whether the dataset exists
    if not RAW_FILE.exists():
        print(f"Dataset not found: {RAW_FILE}")
        return

    # Load dataset
    df = pd.read_csv(RAW_FILE)

    print("Original dataset shape:", df.shape)
    print("\nMissing values before cleaning:")
    print(df.isnull().sum().sum())

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Remove extra spaces from column names
    df.columns = df.columns.str.strip()

    # Remove extra spaces from text columns
    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].apply(
            lambda value: value.strip() if isinstance(value, str) else value
        )

    # Save cleaned dataset
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)

    print("\nCleaning completed successfully!")
    print("Cleaned dataset shape:", df.shape)
    print("Missing values after cleaning:", df.isnull().sum().sum())
    print("Saved file:", OUTPUT_FILE)


if __name__ == "__main__":
    clean_data()
