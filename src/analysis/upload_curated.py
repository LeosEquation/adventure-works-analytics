from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "data" / "curated"


tables = {
    "customer_sales": pd.read_parquet(DATA_DIR / "customer_sales.parquet"),
    "monthly_sales": pd.read_parquet(DATA_DIR / "monthly_sales.parquet"),
    "product_performance": pd.read_parquet(DATA_DIR / "product_performance.parquet"),
    "product_returns": pd.read_parquet(DATA_DIR / "product_returns.parquet"),
    "regional_sales": pd.read_parquet(DATA_DIR / "regional_sales.parquet"),
    "return_rate": pd.read_parquet(DATA_DIR / "return_rate.parquet"),
    "returns_quantity": pd.read_parquet(DATA_DIR / "returns_quantity.parquet"),
    "sales_quantity": pd.read_parquet(DATA_DIR / "sales_quantity.parquet")
}

def show_tables():
    print("Available tables:\n")

    for name in tables:
        print(f"- {name}")
