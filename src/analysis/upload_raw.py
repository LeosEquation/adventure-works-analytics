from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "data" / "raw"


def load_csv(filename):

    path = DATA_DIR / filename

    try:
        return pd.read_csv(path)

    except UnicodeDecodeError:
        return pd.read_csv(path, encoding="latin1")


tables = {
    "customers": load_csv("AdventureWorks Customer Lookup.csv"),
    "products": load_csv("AdventureWorks Product Lookup.csv"),
    "territories": load_csv("AdventureWorks Territory Lookup.csv"),
    "calendar": load_csv("AdventureWorks Calendar Lookup.csv"),
    "categories": load_csv("AdventureWorks Product Categories Lookup.csv"),
    "subcategories": load_csv("AdventureWorks Product Subcategories Lookup.csv"),
    "returns": load_csv("AdventureWorks Returns Data.csv"),
    "sales_2020": load_csv("AdventureWorks Sales Data 2020.csv"),
    "sales_2021": load_csv("AdventureWorks Sales Data 2021.csv"),
    "sales_2022": load_csv("AdventureWorks Sales Data 2022.csv")
}

def show_tables():
    print("Available tables:\n")

    for name in tables:
        print(f"- {name}")

