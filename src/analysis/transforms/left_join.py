import pandas as pd


def left_join(
    left_df: pd.DataFrame,
    right_df: pd.DataFrame,
    left_key: str,
    right_key: str | None = None
) -> pd.DataFrame:
    """
    Perform a reusable left join between two dataframes.

    Parameters
    ----------
    left_df : pd.DataFrame
        Left dataframe.

    right_df : pd.DataFrame
        Right dataframe.

    left_key : str
        Join key from the left dataframe.

    right_key : str | None, optional
        Join key from the right dataframe.
        If None, uses left_key.

    Returns
    -------
    pd.DataFrame
        Merged dataframe.
    """

    if right_key is None:
        right_key = left_key

    merged_df = left_df.merge(
        right_df,
        how="left",
        left_on=left_key,
        right_on=right_key
    )

    return merged_df