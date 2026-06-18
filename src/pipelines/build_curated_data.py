# %% [markdown]
# # Adventure Works Curated Data Pipeline
# 
# This notebook generates curated analytical datasets from the transformed
# Adventure Works star-schema tables.
# 
# ---
# 
# ## Main Tasks
# 
# - Build business KPIs
# - Generate analytical summary tables
# - Create executive reporting datasets
# - Build aggregated metrics
# - Export curated parquet datasets
# 
# ---
# 
# ## Curated Layer Purpose
# 
# The curated layer contains:
# 
# - Pre-aggregated business metrics
# - Executive KPI tables
# - Dashboard-ready datasets
# - Analytical summary tables
# 
# These datasets are optimized for:
# 
# - Power BI dashboards
# - Executive reporting
# - KPI visualization
# - Business analytics
# - High-performance BI queries

# %% [markdown]
# ## Import Curated Metric Functions
# 
# Load transformed datasets and business metric builders.

# %%
print("=" * 60)
print("IMPORTING CURATED PIPELINE MODULES")
print("=" * 60)

from analysis.upload_transformed import (
    tables,
    show_tables
)

from analysis.transforms.left_join import (
    left_join
)

from analysis.metrics.build_metrics import (
    build_customer_sales,
    build_monthly_sales,
    build_product_performance,
    build_product_returns,
    build_regional_sales,
    build_return_rate,
    build_returns_quantity,
    build_sales_quantity
)

print("Curated pipeline modules imported successfully.")

# %% [markdown]
# ## Load Transformed Tables
# 
# Load transformed star-schema datasets generated in the previous pipeline layer.

# %%
print("\n" + "=" * 60)
print("LOADING TRANSFORMED DATASETS")
print("=" * 60)

customers = tables["customers"]
products = tables["products"]
territories = tables["territories"]
calendar = tables["calendar"]
sales = tables["sales"]
returns = tables["returns"]

print("Transformed datasets loaded successfully.\n")

loaded_tables = {
    "customers": customers,
    "products": products,
    "territories": territories,
    "calendar": calendar,
    "sales": sales,
    "returns": returns
}

for table_name, df in loaded_tables.items():

    print(f"{table_name:<15} Shape: {df.shape}")

# %% [markdown]
# ## Build Master Sales Table
#
# Create a fully enriched analytical sales table by combining:
#
# - Product information
# - Customer information
# - Territory information
# - Calendar features
#
# This wide analytical table is useful for:
#
# - Exploratory analysis
# - Business validation
# - SQL analytics
# - KPI prototyping
# - Advanced reporting
#
# Unlike the normalized fact table used in the warehouse schema,
# this table intentionally contains denormalized descriptive attributes.

# %%
print("\n" + "=" * 60)
print("BUILDING MASTER SALES TABLE")
print("=" * 60)

sales = left_join(
    sales,
    products,
    "ProductKey"
)

print("Products joined successfully.")

sales = left_join(
    sales,
    customers,
    "CustomerKey"
)

print("Customers joined successfully.")

sales = left_join(
    sales,
    territories,
    "TerritoryKey"
)

print("Territories joined successfully.")

sales = left_join(
    sales,
    calendar,
    "OrderDate",
    "Date"
)

print("Calendar joined successfully.")

# Remove duplicated calendar key after join
sales = sales.drop(columns="Date")

print("\nMaster sales table built successfully.")

print("\nSales table shape:")
print(sales.shape)

# %%
print("\n" + "=" * 60)
print("BUILDING MASTER RETURNS TABLE")
print("=" * 60)

returns = left_join(
    returns,
    products,
    "ProductKey"
)

print("Products joined successfully.")

returns = left_join(
    returns,
    territories,
    "TerritoryKey"
)

print("Territories joined successfully.")

print("\nMaster returns table built successfully.")

print("\nReturns table shape:")
print(returns.shape)

# %% [markdown]
# ## Build Product Returns Table
#
# Generate return counts aggregated by product.
#
# This dataset is useful for:
#
# - Product return analysis
# - Product quality evaluation
# - Return trend dashboards

# %%
print("\n" + "=" * 60)
print("BUILDING PRODUCT RETURNS TABLE")
print("=" * 60)

product_returns = build_product_returns(
    returns
)

print("Product returns table built successfully.")

print("\nProduct Returns Shape:")
print(product_returns.shape)

# %% [markdown]
# ## Build Sales Quantity Table
#
# Calculate total quantity sold by product.
#
# This table supports:
#
# - Sales volume analysis
# - Product demand analytics
# - Inventory performance insights

# %%
print("\n" + "=" * 60)
print("BUILDING SALES QUANTITY TABLE")
print("=" * 60)

sales_quantity = build_sales_quantity(
    sales
)

print("Sales quantity table built successfully.")

print("\nSales Quantity Shape:")
print(sales_quantity.shape)

# %% [markdown]
# ## Build Returns Quantity Table
#
# Calculate total quantity returned by product.
#
# This dataset supports:
#
# - Return quantity analysis
# - Product return comparisons
# - Operational KPI tracking

# %%
print("\n" + "=" * 60)
print("BUILDING RETURNS QUANTITY TABLE")
print("=" * 60)

returns_quantity = build_returns_quantity(
    returns
)

print("Returns quantity table built successfully.")

print("\nReturns Quantity Shape:")
print(returns_quantity.shape)

# %% [markdown]
# ## Build Return Rate Table
#
# Calculate return rate per product.
#
# Return rate is calculated using:
#
# - Sold quantity
# - Returned quantity
#
# This KPI is useful for:
#
# - Product quality analysis
# - Return monitoring
# - Operational performance dashboards

# %%
print("\n" + "=" * 60)
print("BUILDING RETURN RATE TABLE")
print("=" * 60)

return_rate = build_return_rate(
    sales_quantity,
    returns_quantity
)

print("Return rate table built successfully.")

print("\nReturn Rate Shape:")
print(return_rate.shape)

# %% [markdown]
# ## Build Monthly Sales Table
#
# Generate monthly sales performance metrics.
#
# This dataset supports:
#
# - Revenue trends
# - Monthly performance analysis
# - Time-series dashboards
# - Executive reporting

# %%
print("\n" + "=" * 60)
print("BUILDING MONTHLY SALES TABLE")
print("=" * 60)

monthly_sales = build_monthly_sales(
    sales
)

print("Monthly sales table built successfully.")

print("\nMonthly Sales Shape:")
print(monthly_sales.shape)

# %% [markdown]
# ## Build Product Performance Table
#
# Generate product-level business metrics.
#
# Metrics include:
#
# - Revenue
# - Profit
# - Profit margin
#
# This dataset supports:
#
# - Product ranking
# - Revenue analysis
# - Product profitability dashboards

# %%
print("\n" + "=" * 60)
print("BUILDING PRODUCT PERFORMANCE TABLE")
print("=" * 60)

product_performance = build_product_performance(
    sales
)

print("Product performance table built successfully.")

print("\nProduct Performance Shape:")
print(product_performance.shape)

# %% [markdown]
# ## Build Regional Sales Table
#
# Generate regional revenue and profit metrics.
#
# This dataset supports:
#
# - Regional performance analysis
# - Geographic dashboards
# - Country and continent comparisons

# %%
print("\n" + "=" * 60)
print("BUILDING REGIONAL SALES TABLE")
print("=" * 60)

regional_sales = build_regional_sales(
    sales
)

print("Regional sales table built successfully.")

print("\nRegional Sales Shape:")
print(regional_sales.shape)

# %% [markdown]
# ## Build Customer Sales Table
#
# Generate customer revenue metrics segmented by:
#
# - Occupation
# - Demographics
# - Customer characteristics
#
# This dataset supports:
#
# - Customer segmentation
# - Demographic analytics
# - Executive customer dashboards

# %%
print("\n" + "=" * 60)
print("BUILDING CUSTOMER SALES TABLE")
print("=" * 60)

customer_sales = build_customer_sales(
    sales
)

print("Customer sales table built successfully.")

print("\nCustomer Sales Shape:")
print(customer_sales.shape)

# %% [markdown]
# ## Curated Dataset Validation
#
# Validate generated analytical datasets before export.

# %%
print("\n" + "=" * 60)
print("VALIDATING CURATED DATASETS")
print("=" * 60)

curated_tables = {
    "product_returns": product_returns,
    "sales_quantity": sales_quantity,
    "returns_quantity": returns_quantity,
    "return_rate": return_rate,
    "monthly_sales": monthly_sales,
    "product_performance": product_performance,
    "regional_sales": regional_sales,
    "customer_sales": customer_sales
}

for table_name, df in curated_tables.items():

    print(f"{table_name:<25} Shape: {df.shape}")

print("\nCurated dataset validation completed successfully.")

# %% [markdown]
# ## Business KPI Validation
#
# Validate important global business metrics.

# %%
print("\n" + "=" * 60)
print("BUSINESS KPI VALIDATION")
print("=" * 60)

print("\nTotal Revenue:")
print(round(sales["Revenue"].sum(), 2))

print("\nTotal Profit:")
print(round(sales["Profit"].sum(), 2))

print("\nAverage Profit Margin:")
print(round(sales["ProfitMargin"].mean(), 4))

# %% [markdown]
# ## Export Curated Tables
#
# Export curated analytical datasets into parquet format.

# %%
print("\n" + "=" * 60)
print("EXPORTING CURATED DATASETS")
print("=" * 60)

for table_name, df in curated_tables.items():

    print("\n" + "-" * 60)
    print(f"Saving dataset: {table_name}.parquet")
    print("-" * 60)

    df.to_parquet(
        f"data/curated/{table_name}.parquet",
        index=False
    )

    print(f"{table_name}.parquet saved successfully.")

print("\nAll curated datasets exported successfully.")

# %% [markdown]
# ## Curated Pipeline Completed
#
# All curated analytical datasets were successfully generated
# and exported to the curated data layer.
#
# These datasets are now ready for:
#
# - PostgreSQL warehouse loading
# - Power BI dashboards
# - KPI reporting
# - Executive analytics
# - Interactive BI visualization

# %%
print("\n" + "=" * 60)
print("CURATED PIPELINE COMPLETED")
print("=" * 60)