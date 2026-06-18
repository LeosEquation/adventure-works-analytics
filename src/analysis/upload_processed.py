from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "data" / "processed"


tables = {
    "customers": pd.read_parquet(DATA_DIR / "customers.parquet"),
    "products": pd.read_parquet(DATA_DIR / "products.parquet"),
    "territories": pd.read_parquet(DATA_DIR / "territories.parquet"),
    "calendar": pd.read_parquet(DATA_DIR / "calendar.parquet"),
    "categories": pd.read_parquet(DATA_DIR / "categories.parquet"),
    "subcategories": pd.read_parquet(DATA_DIR / "subcategories.parquet"),
    "returns": pd.read_parquet(DATA_DIR / "returns.parquet"),
    "sales": pd.read_parquet(DATA_DIR / "sales.parquet")
}

def show_tables():
    print("Available tables:\n")

    for name in tables:
        print(f"- {name}")

