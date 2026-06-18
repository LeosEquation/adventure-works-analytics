import pandas as pd

def clean_returns(df):

    df = df.copy()

    df["ReturnDate"] = pd.to_datetime(
        df["ReturnDate"]
    )

    return df