import pandas as pd

def clean_calendar(df):

    df = df.copy()

    df["Date"] = pd.to_datetime(
        df["Date"]
    )

    return df