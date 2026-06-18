# %% [markdown]
# # Adventure Works Data Transformation Pipeline
# 
# This notebook transforms the processed Adventure Works datasets into a
# star-schema-ready analytical layer for Business Intelligence and Power BI.
# 
# ---
# 
# ## Main Tasks
# 
# - Enrich dimension tables
# - Build fact tables
# - Calculate business metrics
# - Validate transformed datasets
# - Export transformed parquet files
# 
# ---
# 
# ## Star Schema Design
# 
# ### Dimension Tables
# 
# - products
# - territories
# - calendar
# 
# ### Fact Tables
# 
# - sales
# - returns
# 
# The transformed layer is optimized for:
# 
# - Power BI dashboards
# - Star schema modeling
# - DAX calculations
# - Interactive analytics
# - Executive reporting

# %% [markdown]
# ## Import Libraries and Transformation Functions

# %%
print("=" * 60)
print("IMPORTING TRANSFORMATION MODULES")
print("=" * 60)

from analysis.upload_processed import tables

from analysis.transforms.enrich_territories import (
    add_territory_features
)

from analysis.transforms.left_join import (
    left_join
)

from analysis.transforms.enrich_calendar import (
    add_calendar_features
)

from analysis.transforms.enrich_sales import (
    add_sales_metrics
)

print("Transformation modules imported successfully.")

# %% [markdown]
# ## Load Processed Tables
# 
# Load validated processed datasets generated in the previous pipeline layer.

# %%
print("\n" + "=" * 60)
print("LOADING PROCESSED TABLES")
print("=" * 60)

customers = tables["customers"]
products = tables["products"]
territories = tables["territories"]
categories = tables["categories"]
subcategories = tables["subcategories"]
calendar = tables["calendar"]
sales = tables["sales"]
returns = tables["returns"]

print("Processed tables loaded successfully.\n")

loaded_tables = {
    "customers": customers,
    "products": products,
    "territories": territories,
    "categories": categories,
    "subcategories": subcategories,
    "calendar": calendar,
    "sales": sales,
    "returns": returns
}

for table_name, df in loaded_tables.items():

    print(f"{table_name:<15} Shape: {df.shape}")

# %% [markdown]
# ## Enrich Calendar Dimension
# 
# Add temporal analytical features for:
# 
# - Year
# - Month
# - Quarter
# - Weekday
# - Weekend flags

# %%
print("\n" + "=" * 60)
print("BUILDING CALENDAR DIMENSION")
print("=" * 60)

calendar = add_calendar_features(calendar)

print("Calendar dimension enriched successfully.")

print("\nCalendar columns:")
print(calendar.columns.tolist())

# %% [markdown]
# ## Enrich Territory Dimension
# 
# Add geographical analytical features for:
# 
# - Region
# - Country
# - Continent
# - Continent groups

# %%
print("\n" + "=" * 60)
print("BUILDING TERRITORY DIMENSION")
print("=" * 60)

territories = add_territory_features(
    territories
)

print("Territory dimension enriched successfully.")

print("\nTerritory columns:")
print(territories.columns.tolist())

# %% [markdown]
# ## Build Product Dimension
# 
# Enrich product dimension with:
# 
# - Product categories
# - Product subcategories
# 
# This dimension will be used for:
# 
# - Product segmentation
# - Category analytics
# - Revenue by category
# - Product drill-down analysis

# %%
print("\n" + "=" * 60)
print("BUILDING PRODUCT DIMENSION")
print("=" * 60)

products = left_join(
    products,
    subcategories,
    "ProductSubcategoryKey"
)

products = left_join(
    products,
    categories,
    "ProductCategoryKey"
)

print("Product dimension built successfully.")

# print("\nProducts shape:", products.shape)

print("\nProducts columns:")
print(products.columns.tolist())

# %% [markdown]
# ## Build Sales Fact Table
# 
# The sales fact table follows a star schema design:
# 
# ### Includes
# 
# - Transaction keys
# - Quantitative business metrics
# 
# ### Excludes
# 
# - Descriptive dimension attributes
# 
# Business metrics are calculated using temporary enriched joins and then
# written back into the normalized fact table.

# %%
print("\n" + "=" * 60)
print("BUILDING SALES FACT TABLE")
print("=" * 60)

print("\nCreating temporary enriched sales table...")

sales_enriched = sales.copy()

sales_enriched = left_join(
    sales_enriched,
    products,
    "ProductKey"
)

sales_enriched = left_join(
    sales_enriched,
    customers,
    "CustomerKey"
)

sales_enriched = left_join(
    sales_enriched,
    territories,
    "TerritoryKey"
)

sales_enriched = left_join(
    sales_enriched,
    calendar,
    "OrderDate",
    "Date"
)

print("Temporary enriched sales table created.")

# %%
print("\nCalculating business metrics...")

sales_enriched = add_sales_metrics(
    sales_enriched
)

print("Business metrics calculated successfully.")

# %%
print("\nBuilding normalized fact table...")

sales["Revenue"] = sales_enriched["Revenue"]
sales["Cost"] = sales_enriched["Cost"]
sales["Profit"] = sales_enriched["Profit"]
sales["ProfitMargin"] = sales_enriched["ProfitMargin"]

print("Sales fact table built successfully.")

# print("\nSales fact shape:", sales.shape)

print("\nSales fact columns:")
print(sales.columns.tolist())

# %% [markdown]
# ## Build Returns Fact Table
# 
# The returns fact table contains:
# 
# - Return transaction keys
# - Return quantities
# 
# Descriptive attributes are intentionally excluded to preserve
# star schema normalization.

# %%
print("\n" + "=" * 60)
print("BUILDING RETURNS FACT TABLE")
print("=" * 60)

## Nothing

print("Returns fact table built successfully.")
print("\nReturns columns:")
print(returns.columns.tolist())

# %% [markdown]
# ## Validation Checks
# 
# Validate transformed datasets before export.

# %% [markdown]
# ### Dataset Shapes

# %%
print("\n" + "=" * 60)
print("DATASET SHAPES")
print("=" * 60)

print(f"Sales Fact Table:       {sales.shape}")
print(f"Returns Fact Table:     {returns.shape}")
print(f"Products Dimension:     {products.shape}")
print(f"Territories Dimension:  {territories.shape}")
print(f"Calendar Dimension:     {calendar.shape}")

# %% [markdown]
# ### Null Value Validation
# 
# Validate critical business metrics.

# %%
print("\n" + "=" * 60)
print("NULL VALUE VALIDATION")
print("=" * 60)

null_validation = sales[[
    "Revenue",
    "Cost",
    "Profit",
    "ProfitMargin"
]].isnull().sum()

print(null_validation)

# %% [markdown]
# ### Data Type Validation

# %%
print("\n" + "=" * 60)
print("SALES FACT TABLE INFO")
print("=" * 60)

sales.info()

# %% [markdown]
# ### Revenue and Profit Validation
# 
# Validate global business metrics.

# %%
print("\n" + "=" * 60)
print("BUSINESS METRIC VALIDATION")
print("=" * 60)

print("\nTotal Revenue:")
print(round(sales["Revenue"].sum(), 2))

print("\nTotal Profit:")
print(round(sales["Profit"].sum(), 2))

# %% [markdown]
# ### Revenue by Product
# 
# Validate revenue aggregation behavior within the fact table.

# %%
print("\n" + "=" * 60)
print("TOP PRODUCTS BY REVENUE")
print("=" * 60)

sales_by_product = (
    sales
    .groupby("ProductKey")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print(sales_by_product.head(10))

# %% [markdown]
# ### Revenue by Category
# 
# Validate dimensional relationships using the product dimension.

# %%
print("\n" + "=" * 60)
print("REVENUE BY CATEGORY")
print("=" * 60)

sales_by_category = (
    sales
    .merge(
        products[
            ["ProductKey", "CategoryName"]
        ],
        on="ProductKey",
        how="left"
    )
    .groupby("CategoryName")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print(sales_by_category)

# %% [markdown]
# ## Export Transformed Tables
# 
# Export star-schema-ready datasets to parquet format.

# %%
print("\n" + "=" * 60)
print("EXPORTING TRANSFORMED DATASETS")
print("=" * 60)

transformed_tables = {
    "customers": customers,
    "products": products,
    "territories": territories,
    "calendar": calendar,
    "returns": returns,
    "sales": sales
}

for table_name, df in transformed_tables.items():

    print("\n" + "-" * 60)
    print(f"Saving: {table_name}.parquet")
    print("-" * 60)

    df.to_parquet(
        f"data/transformed/{table_name}.parquet",
        index=False
    )

    print(f"{table_name}.parquet saved successfully.")

print("\nAll transformed datasets exported successfully.")

# %% [markdown]
# ## Transformation Pipeline Completed
# 
# All transformed datasets were successfully generated and exported
# to the transformed analytical layer.
# 
# These datasets are now ready for:
# 
# - PostgreSQL warehouse loading
# - Power BI star schema modeling
# - Dashboard development
# - DAX analytics
# - KPI reporting

# %%
print("\n" + "=" * 60)
print("TRANSFORMATION PIPELINE COMPLETED")
print("=" * 60)


