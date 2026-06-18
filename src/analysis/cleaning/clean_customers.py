import pandas as pd


def clean_customers(df):
    """
    Clean Adventure Works customer table.
    """

    df = df.copy()

    # Remove rows without customer key
    df = df.dropna(subset=["CustomerKey"])

    # Remove duplicated customer keys
    df = df[
        ~df["CustomerKey"].duplicated(keep=False)
    ]

    # Keep only numeric customer keys
    df = df[
        df["CustomerKey"].str.fullmatch(r"\d+")
    ]

    # Convert BirthDate to datetime
    df["BirthDate"] = pd.to_datetime(
        df["BirthDate"],
        errors="coerce"
    )

    # Convert TotalChildren to integer
    df["TotalChildren"] = (
        df["TotalChildren"]
        .astype("Int64")
    )

    return df