def clean_territories(df):

    df = df.copy()

    df = df.rename(
        columns={
            "SalesTerritoryKey": "TerritoryKey"
        }
    )

    return df