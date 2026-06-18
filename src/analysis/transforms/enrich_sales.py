import pandas as pd

def add_sales_metrics(
    sales_df: pd.DataFrame
) -> pd.DataFrame:
    """
    Create business metrics for the sales dataframe.

    Metrics created
    ---------------
    - Revenue
    - Cost
    - Profit
    - ProfitMargin

    Parameters
    ----------
    sales_df : pd.DataFrame
        Sales dataframe containing quantity, price and cost columns.

    Returns
    -------
    pd.DataFrame
        Sales dataframe enriched with business metrics.
    """

    sales_df = sales_df.copy()

    sales_df["Revenue"] = (
        sales_df["OrderQuantity"] *
        sales_df["ProductPrice"]
    )

    sales_df["Cost"] = (
        sales_df["OrderQuantity"] *
        sales_df["ProductCost"]
    )

    sales_df["Profit"] = (
        sales_df["Revenue"] -
        sales_df["Cost"]
    )

    sales_df["ProfitMargin"] = (
        sales_df["Profit"] /
        sales_df["Revenue"]
    ).fillna(0)

    sales_df["MonthNumber"] = sales_df["OrderDate"].dt.month

    sales_df["WeekdayNumber"] = sales_df["OrderDate"].dt.weekday + 1

    sales_df["Year"] = sales_df["OrderDate"].dt.year

    return sales_df