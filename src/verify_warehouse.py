import sqlite3
import pandas as pd

# Connect to the data warehouse
conn = sqlite3.connect("database/ecommerce_warehouse.db")

print("\n========== TABLES IN DATA WAREHOUSE ==========")

tables = pd.read_sql_query(
    """
    SELECT name
    FROM sqlite_master
    WHERE type='table'
    ORDER BY name;
    """,
    conn
)

print(tables)


# ---------------------------------------
# Check DimCustomer
# ---------------------------------------

print("\n========== DIM CUSTOMER ==========")

customers = pd.read_sql_query(
    "SELECT * FROM DimCustomer LIMIT 5;",
    conn
)

print(customers)


# ---------------------------------------
# Check DimEducation
# ---------------------------------------

print("\n========== DIM EDUCATION ==========")

education = pd.read_sql_query(
    "SELECT * FROM DimEducation;",
    conn
)

print(education)


# ---------------------------------------
# Check DimMaritalStatus
# ---------------------------------------

print("\n========== DIM MARITAL STATUS ==========")

marital = pd.read_sql_query(
    "SELECT * FROM DimMaritalStatus;",
    conn
)

print(marital)


# ---------------------------------------
# Check DimDate
# ---------------------------------------

print("\n========== DIM DATE ==========")

dates = pd.read_sql_query(
    "SELECT * FROM DimDate LIMIT 5;",
    conn
)

print(dates)


# ---------------------------------------
# Check Fact Table
# ---------------------------------------

print("\n========== FACT CUSTOMER ANALYSIS ==========")

fact = pd.read_sql_query(
    "SELECT * FROM FactCustomerAnalysis LIMIT 5;",
    conn
)

print(fact)


# ---------------------------------------
# Count records
# ---------------------------------------

print("\n========== RECORD COUNTS ==========")

table_names = [
    "DimCustomer",
    "DimEducation",
    "DimMaritalStatus",
    "DimDate",
    "FactCustomerAnalysis"
]

for table in table_names:

    result = pd.read_sql_query(
        f"SELECT COUNT(*) AS Total FROM {table};",
        conn
    )

    print(table, ":", result["Total"][0])


conn.close()

print("\nWarehouse verification completed successfully!")