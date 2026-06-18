def validate_foreign_key(
    child_df,
    child_key,
    parent_df,
    parent_key
):
    """
    Validate foreign key relationship.
    """

    invalid = child_df.loc[
        ~child_df[child_key].isin(
            parent_df[parent_key]
        ),
        child_key
    ]

    if len(invalid) > 0:

        invalid_values = invalid.unique()

        raise ValueError(
            f"""
Foreign key validation failed:

Child key: {child_key}
Parent key: {parent_key}

Invalid values:
{invalid_values}
"""
        )

    print(
        f"Foreign key validated: "
        f"{child_key} -> {parent_key}"
    )