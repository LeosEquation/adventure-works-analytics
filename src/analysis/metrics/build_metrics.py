import pandas as pd


def build_product_returns(
    returns_df: pd.DataFrame
) -> pd.DataFrame:
    """
    Build return counts by product.

    Parameters
    ----------
    returns_df : pd.DataFrame
        Returns fact table.

    Returns
    -------
    pd.DataFrame
        Product return counts.
    """

    product_returns_df = (
        returns_df.groupby("ProductName")
        .size()
        .reset_index(name="ReturnCount")
    )

    return product_returns_df


def build_sales_quantity(
    sales_df: pd.DataFrame
) -> pd.DataFrame:
    """
    Calculate total sold quantity by product.

    Parameters
    ----------
    sales_df : pd.DataFrame
        Sales fact table.

    Returns
    -------
    pd.DataFrame
        Total quantity sold per product.
    """

    sales_quantity_df = (
        sales_df.groupby("ProductKey")["OrderQuantity"]
        .sum()
        .reset_index()
    )

    return sales_quantity_df


def build_returns_quantity(
    returns_df: pd.DataFrame
) -> pd.DataFrame:
    """
    Calculate total returned quantity by product.

    Parameters
    ----------
    returns_df : pd.DataFrame
        Returns fact table.

    Returns
    -------
    pd.DataFrame
        Total returned quantity per product.
    """

    returns_quantity_df = (
        returns_df.groupby("ProductKey")["ReturnQuantity"]
        .sum()
        .reset_index()
    )

    return returns_quantity_df


def build_return_rate(
    sales_quantity_df: pd.DataFrame,
    returns_quantity_df: pd.DataFrame
) -> pd.DataFrame:
    """
    Calculate return rate by product.

    Parameters
    ----------
    sales_quantity_df : pd.DataFrame
        Sales quantity table.

    returns_quantity_df : pd.DataFrame
        Returns quantity table.

    Returns
    -------
    pd.DataFrame
        Return rate per product.
    """

    return_rate_df = sales_quantity_df.merge(
        returns_quantity_df,
        on="ProductKey",
        how="left"
    )

    return_rate_df["ReturnQuantity"] = (
        return_rate_df["ReturnQuantity"]
        .fillna(0)
    )

    return_rate_df["ReturnRate"] = (
        return_rate_df["ReturnQuantity"] /
        return_rate_df["OrderQuantity"]
    )

    return return_rate_df


def build_monthly_sales(
    sales_df: pd.DataFrame
) -> pd.DataFrame:
    """
    Build monthly sales performance metrics.

    Parameters
    ----------
    sales_df : pd.DataFrame
        Sales fact table.

    Returns
    -------
    pd.DataFrame
        Monthly aggregated sales metrics.
    """

    monthly_sales_df = (
        sales_df.groupby(
            ["Year", "Month"]
        )
        .agg({
            "Revenue": "sum",
            "Profit": "sum",
            "OrderNumber": "nunique"
        })
        .reset_index()
    )

    return monthly_sales_df


def build_product_performance(
    sales_df: pd.DataFrame
) -> pd.DataFrame:
    """
    Build product performance metrics.

    Parameters
    ----------
    sales_df : pd.DataFrame
        Sales fact table.

    Returns
    -------
    pd.DataFrame
        Product-level performance metrics.
    """

    product_performance_df = (
        sales_df.groupby(
            ["ProductName", "CategoryName"]
        )
        .agg({
            "Revenue": "sum",
            "Profit": "sum",
            "OrderQuantity": "sum"
        })
        .reset_index()
    )

    return product_performance_df


def build_regional_sales(
    sales_df: pd.DataFrame
) -> pd.DataFrame:
    """
    Build regional sales metrics.

    Parameters
    ----------
    sales_df : pd.DataFrame
        Sales fact table.

    Returns
    -------
    pd.DataFrame
        Regional sales performance metrics.
    """

    regional_sales_df = (
        sales_df.groupby(
            ["Region", "Country"]
        )
        .agg({
            "Revenue": "sum",
            "Profit": "sum"
        })
        .reset_index()
    )

    return regional_sales_df


def build_customer_sales(
    sales_df: pd.DataFrame
) -> pd.DataFrame:
    """
    Build customer occupation sales metrics.

    Parameters
    ----------
    sales_df : pd.DataFrame
        Sales fact table.

    Returns
    -------
    pd.DataFrame
        Revenue aggregated by customer occupation.
    """

    customer_sales_df = (
        sales_df.groupby("Occupation")
        .agg({
            "Revenue": "sum"
        })
        .reset_index()
    )

    return customer_sales_df