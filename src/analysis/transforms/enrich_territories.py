def add_territory_features(df):

    df = df.copy()

    df["ContinentGroup"] = (
        df["Continent"]
        .replace({
            "North America": "America",
            "South America": "America",
            "Pacific": "Oceania"
        })
    )

    return df