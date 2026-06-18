import pandas as pd


def clean_products(df):
    """
    Clean Adventure Works products table.
    """

    df = df.copy()

    df["ProductSize"] = df["ProductSize"].replace(
        "0",
        pd.NA
    )

    df["ProductStyle"] = df["ProductStyle"].replace(
        "0",
        pd.NA
    )

    return df