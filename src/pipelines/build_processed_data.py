# %% [markdown]
# # Adventure Works Data Quality Pipeline
# 
# This notebook validates and prepares the Adventure Works dataset
# for analytics and BI usage.
# 
# Main tasks:
# - Data cleaning
# - Primary key validation
# - Foreign key validation
# - Feature enrichment
# - Processed data export

# %%
import pandas as pd

from analysis.upload_raw import tables
from analysis.cleaning.clean_customers import clean_customers
from analysis.cleaning.clean_products import clean_products
from analysis.cleaning.clean_territories import clean_territories
from analysis.cleaning.clean_calendar import clean_calendar
from analysis.cleaning.clean_sales import clean_sales
from analysis.cleaning.clean_returns import clean_returns

from analysis.validation.validate_relationship import (
    validate_foreign_key
)

from analysis.validation.validate_key import (
    validate_primary_key,
    validate_compound_key
)

# %% [markdown]
# ## Load and clean dimension tables

# %%
customers = clean_customers(tables["customers"])

products = clean_products(tables["products"])

territories = clean_territories(tables["territories"])

categories = tables["categories"]

subcategories = tables["subcategories"]

calendar = clean_calendar(tables["calendar"])

# %% [markdown]
# ## Validate dimension tables

# %%
print("Validating customers...")
validate_primary_key(
    customers,
    "CustomerKey"
)

print("Validating products...")
validate_primary_key(
    products,
    "ProductKey"
)

validate_primary_key(
    products,
    "ProductSKU"
)

print("Validating territories...")
validate_primary_key(
    territories,
    "TerritoryKey"
)

print("Validating categories...")
validate_primary_key(
    categories,
    "ProductCategoryKey"
)

print("Validating subcategories...")
validate_primary_key(
    subcategories,
    "ProductSubcategoryKey"
)

print("Validating calendar...")
validate_primary_key(
    calendar,
    "Date"
)

# %% [markdown]
# ## Validate dimension relationships

# %%
print("Validating product subcategory keys...")
validate_foreign_key(
    products,
    "ProductSubcategoryKey",
    subcategories,
    "ProductSubcategoryKey"
)

print("Validating subcategory category keys...")
validate_foreign_key(
    subcategories,
    "ProductCategoryKey",
    categories,
    "ProductCategoryKey"
)

# %% [markdown]
# ## Load and validate returns fact table

# %%
returns = clean_returns(
    tables["returns"]
)

print("Validating returns calendar keys...")
validate_foreign_key(
    returns,
    "ReturnDate",
    calendar,
    "Date"
)

print("Validating returns territory keys...")
validate_foreign_key(
    returns,
    "TerritoryKey",
    territories,
    "TerritoryKey"
)

print("Validating returns product keys...")
validate_foreign_key(
    returns,
    "ProductKey",
    products,
    "ProductKey"
)

# %% [markdown]
# ## Load and validate sales fact table

# %%
sales20 = clean_sales(
    tables["sales_2020"]
)

sales21 = clean_sales(
    tables["sales_2021"]
)

sales22 = clean_sales(
    tables["sales_2022"]
)

sales = pd.concat(
    [sales20, sales21, sales22],
    ignore_index=True
)

# %%
print("Validating sales customer keys...")
validate_foreign_key(
    sales,
    "CustomerKey",
    customers,
    "CustomerKey"
)

print("Validating sales product keys...")
validate_foreign_key(
    sales,
    "ProductKey",
    products,
    "ProductKey"
)

print("Validating sales territory keys...")
validate_foreign_key(
    sales,
    "TerritoryKey",
    territories,
    "TerritoryKey"
)

print("Validating sales orderdate keys...")
validate_foreign_key(
    sales,
    "OrderDate",
    calendar,
    "Date"
)

# %% [markdown]
# ## Validate sales compound key

# %%
print("Validating sales compound order key...")
validate_compound_key(
    sales,
    ["OrderNumber", "OrderLineItem"]
)

# %% [markdown]
# ## Export processed datasets

# %%
print("Saving processed data...")

customers.to_parquet(
    "data/processed/customers.parquet",
    index=False
)

products.to_parquet(
    "data/processed/products.parquet",
    index=False
)

territories.to_parquet(
    "data/processed/territories.parquet",
    index=False
)

calendar.to_parquet(
    "data/processed/calendar.parquet",
    index=False
)

categories.to_parquet(
    "data/processed/categories.parquet",
    index=False
)

subcategories.to_parquet(
    "data/processed/subcategories.parquet",
    index=False
)

returns.to_parquet(
    "data/processed/returns.parquet",
    index=False
)

sales.to_parquet(
    "data/processed/sales.parquet",
    index=False
)

print("Data successfully processed.")
# %%



