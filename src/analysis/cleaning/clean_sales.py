import pandas as pd

def clean_sales(df):
    """
    Clean Adventure Works sales table.
    """

    df = df.copy()

    # Convert dates to datetime
    df["OrderDate"] = pd.to_datetime(
        df["OrderDate"]
    )

    df["StockDate"] = pd.to_datetime(
        df["StockDate"]
    )

    # Convert CustomerKey to string
    df["CustomerKey"] = (
        df["CustomerKey"]
        .astype(str)
    )

    return df