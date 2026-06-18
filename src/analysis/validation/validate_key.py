def validate_primary_key(df, key):
    """
    Validate primary key column.
    """

    nulls = df[key].isna().sum()

    duplicates = df[key].duplicated().sum()

    if nulls > 0 or duplicates > 0:

        raise ValueError(
            f"""
Primary key validation failed: {key}

Nulls: {nulls}
Duplicates: {duplicates}
"""
        )

    print(f"Primary key validated: {key}")

def validate_compound_key(df, keys):
    """
    Validate compound primary key.
    """

    nulls = (
        df[keys]
        .isna()
        .sum()
        .sum()
    )

    duplicates = (
        df[keys]
        .duplicated()
        .sum()
    )

    if nulls > 0 or duplicates > 0:

        raise ValueError(
            f"""
Compound key validation failed: {keys}

Nulls: {nulls}
Duplicates: {duplicates}
"""
        )

    print(f"Compound key validated: {keys}")