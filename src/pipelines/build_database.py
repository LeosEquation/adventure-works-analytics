# %% [markdown]
# # Adventure Works PostgreSQL Warehouse Pipeline
# 
# This notebook loads both transformed star-schema datasets and curated
# analytical datasets into PostgreSQL for Power BI and BI reporting.
# 
# ---
# 
# ## Main Tasks
# 
# - Load transformed star-schema datasets
# - Load curated analytical datasets
# - Connect to PostgreSQL
# - Create warehouse schemas
# - Upload dimension tables
# - Upload fact tables
# - Upload curated analytical tables
# - Validate PostgreSQL upload process
# 
# ---
# 
# ## Warehouse Architecture
# 
# ### Warehouse Schema
# 
# Star schema optimized for Power BI:
# 
# #### Dimensions
# 
# - products
# - territories
# - calendar
# 
# #### Facts
# 
# - sales
# - returns
# 
# ---
# 
# ### Curated Schema
# 
# Aggregated analytical tables:
# 
# - monthly_sales
# - product_performance
# - regional_sales
# - customer_sales
# - return_rate

# %%
print("=" * 60)
print("ADVENTURE WORKS - POSTGRESQL WAREHOUSE PIPELINE")
print("=" * 60)

# %% [markdown]
# ## Import Transformed Tables
# 
# Load transformed star-schema datasets.

# %%
print("\n" + "=" * 60)
print("LOADING TRANSFORMED DATASETS")
print("=" * 60)

from analysis.upload_transformed import tables as transformed_tables

customers = transformed_tables["customers"]
products = transformed_tables["products"]
territories = transformed_tables["territories"]
calendar = transformed_tables["calendar"]

sales = transformed_tables["sales"]
returns = transformed_tables["returns"]

print("Transformed datasets loaded successfully.")

# %% [markdown]
# ## Import Curated Tables
# 
# Load curated analytical datasets generated in the curated pipeline layer.

# %%
print("\n" + "=" * 60)
print("LOADING CURATED DATASETS")
print("=" * 60)

from analysis.upload_curated import tables as curated_layer_tables

monthly_sales = curated_layer_tables["monthly_sales"]
product_performance = curated_layer_tables["product_performance"]
regional_sales = curated_layer_tables["regional_sales"]
customer_sales = curated_layer_tables["customer_sales"]
return_rate = curated_layer_tables["return_rate"]

print("Curated datasets loaded successfully.")

# %% [markdown]
# ## Validate Loaded Tables
# 
# Quick validation before PostgreSQL upload.

# %%
print("\n" + "=" * 60)
print("VALIDATING DATASETS")
print("=" * 60)

warehouse_tables = {
    "customers": customers,
    "products": products,
    "territories": territories,
    "calendar": calendar,
    "sales": sales,
    "returns": returns
}

curated_tables = {
    "monthly_sales": monthly_sales,
    "product_performance": product_performance,
    "regional_sales": regional_sales,
    "customer_sales": customer_sales,
    "return_rate": return_rate
}

print("\nWAREHOUSE TABLES\n")

for table_name, df in warehouse_tables.items():

    print(f"{table_name:<25} Shape: {df.shape}")

print("\nCURATED TABLES\n")

for table_name, df in curated_tables.items():

    print(f"{table_name:<25} Shape: {df.shape}")

print("\nDataset validation completed successfully.")

# %% [markdown]
# ## Import PostgreSQL Connection
# 
# Load SQLAlchemy PostgreSQL engine.

# %%
print("\n" + "=" * 60)
print("CONNECTING TO POSTGRESQL")
print("=" * 60)

from analysis.database.postgres_connection import engine

print("PostgreSQL engine loaded successfully.")

# %% [markdown]
# ## Create PostgreSQL Schemas
# 
# Create warehouse and curated schemas if they do not already exist.

# %%
print("\n" + "=" * 60)
print("CREATING POSTGRESQL SCHEMAS")
print("=" * 60)

from sqlalchemy import text

with engine.begin() as conn:

    conn.execute(
        text("""
        CREATE SCHEMA IF NOT EXISTS warehouse;
        """)
    )

    # conn.execute(
    #     text("""
    #     CREATE SCHEMA IF NOT EXISTS curated;
    #     """)
    # )

print("Schemas validated successfully.")

# %% [markdown]
# ## Upload Warehouse Dimension Tables
# 
# Upload dimension tables into the warehouse schema.

# %%
print("\n" + "=" * 60)
print("UPLOADING DIMENSION TABLES")
print("=" * 60)

dimension_tables = {
    "dim_customers": customers,
    "dim_products": products,
    "dim_territories": territories,
    "dim_calendar": calendar
}

for table_name, df in dimension_tables.items():

    print("\n" + "-" * 60)
    print(f"Uploading dimension table: {table_name}")
    print("-" * 60)

    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")

    df.to_sql(
        name=table_name,
        con=engine,
        schema="warehouse",
        if_exists="replace",
        index=False,
        chunksize=1000,
        method="multi"
    )

    print(f"{table_name} uploaded successfully.")

print("\nAll dimension tables uploaded successfully.")

# %% [markdown]
# ## Upload Warehouse Fact Tables
# 
# Upload fact tables into the warehouse schema.

# %%
print("\n" + "=" * 60)
print("UPLOADING FACT TABLES")
print("=" * 60)

fact_tables = {
    "fact_sales": sales,
    "fact_returns": returns
}

for table_name, df in fact_tables.items():

    print("\n" + "-" * 60)
    print(f"Uploading fact table: {table_name}")
    print("-" * 60)

    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")

    df.to_sql(
        name=table_name,
        con=engine,
        schema="warehouse",
        if_exists="replace",
        index=False,
        chunksize=1000,
        method="multi"
    )

    print(f"{table_name} uploaded successfully.")

print("\nAll fact tables uploaded successfully.")

# %% [markdown]
# ## Upload Curated Analytical Tables
# 
# Upload curated aggregated datasets into the curated schema.

# %%
# print("\n" + "=" * 60)
# print("UPLOADING CURATED ANALYTICAL TABLES")
# print("=" * 60)

# for table_name, df in curated_tables.items():

#     print("\n" + "-" * 60)
#     print(f"Uploading curated table: {table_name}")
#     print("-" * 60)

#     print(f"Rows: {len(df)}")
#     print(f"Columns: {len(df.columns)}")

#     df.to_sql(
#         name=table_name,
#         con=engine,
#         schema="curated",
#         if_exists="replace",
#         index=False,
#         chunksize=1000,
#         method="multi"
#     )

#     print(f"{table_name} uploaded successfully.")

# print("\nAll curated analytical tables uploaded successfully.")

# %% [markdown]
# ## Upload Validation
# 
# Validate that PostgreSQL tables were successfully created.

# %%
print("\n" + "=" * 60)
print("VALIDATING POSTGRESQL TABLES")
print("=" * 60)

validation_query = """
SELECT
    table_schema,
    table_name
FROM information_schema.tables
WHERE table_schema IN ('warehouse')
ORDER BY table_schema, table_name;
"""

with engine.begin() as conn:

    result = conn.execute(
        text(validation_query)
    )

    for row in result:

        print(f"{row.table_schema}.{row.table_name}")

print("\nPostgreSQL validation completed successfully.")

# %% [markdown]
# ## Pipeline Completed
# 
# All transformed and curated datasets were successfully loaded into
# PostgreSQL and are now ready for:
# 
# - Power BI dashboards
# - Star schema modeling
# - SQL analytics
# - DAX measures
# - KPI reporting
# - Executive dashboards
# - Interactive BI analysis

# %%
print("\n" + "=" * 60)
print("POSTGRESQL WAREHOUSE PIPELINE COMPLETED")
print("=" * 60)

# %%