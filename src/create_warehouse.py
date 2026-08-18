import pandas as pd
import sqlite3
import os

# -----------------------------------
# 1. Load cleaned dataset
# -----------------------------------

df = pd.read_csv("data/processed/cleaned_customer_data.csv")

print("Cleaned dataset loaded successfully.")
print("Rows:", len(df))

# -----------------------------------
# 2. Create DimCustomer
# -----------------------------------

dim_customer = df[
    [
        "ID",
        "Year_Birth",
        "Age",
        "Income",
        "Kidhome",
        "Teenhome",
        "Total_Children",
        "Recency"
    ]
].copy()

dim_customer = dim_customer.rename(
    columns={"ID": "Customer_ID"}
)

# -----------------------------------
# 3. Create DimEducation
# -----------------------------------

dim_education = (
    df[["Education"]]
    .drop_duplicates()
    .reset_index(drop=True)
)

dim_education.insert(
    0,
    "Education_Key",
    range(1, len(dim_education) + 1)
)

# -----------------------------------
# 4. Create DimMaritalStatus
# -----------------------------------

dim_marital = (
    df[["Marital_Status"]]
    .drop_duplicates()
    .reset_index(drop=True)
)

dim_marital.insert(
    0,
    "Marital_Key",
    range(1, len(dim_marital) + 1)
)

# -----------------------------------
# 5. Create DimDate
# -----------------------------------

df["Dt_Customer"] = pd.to_datetime(
    df["Dt_Customer"],
    errors="coerce"
)

dim_date = (
    df[["Dt_Customer"]]
    .dropna()
    .drop_duplicates()
    .sort_values("Dt_Customer")
    .reset_index(drop=True)
)

dim_date = dim_date.rename(
    columns={"Dt_Customer": "Date"}
)

dim_date["Date_Key"] = (
    dim_date["Date"]
    .dt.strftime("%Y%m%d")
    .astype(int)
)

dim_date["Day"] = dim_date["Date"].dt.day
dim_date["Month"] = dim_date["Date"].dt.month
dim_date["Month_Name"] = dim_date["Date"].dt.month_name()
dim_date["Quarter"] = "Q" + dim_date["Date"].dt.quarter.astype(str)
dim_date["Year"] = dim_date["Date"].dt.year

# -----------------------------------
# 6. Add dimension keys
# -----------------------------------

df = df.merge(
    dim_education,
    on="Education",
    how="left"
)

df = df.merge(
    dim_marital,
    on="Marital_Status",
    how="left"
)

df["Date_Key"] = (
    df["Dt_Customer"]
    .dt.strftime("%Y%m%d")
    .astype(int)
)

# -----------------------------------
# 7. Create Fact Table
# -----------------------------------

fact_customer = df[
    [
        "ID",
        "Education_Key",
        "Marital_Key",
        "Date_Key",
        "MntWines",
        "MntFruits",
        "MntMeatProducts",
        "MntFishProducts",
        "MntSweetProducts",
        "MntGoldProds",
        "NumDealsPurchases",
        "NumWebPurchases",
        "NumCatalogPurchases",
        "NumStorePurchases",
        "NumWebVisitsMonth",
        "Total_Spending",
        "Total_Purchases",
        "AcceptedCmp1",
        "AcceptedCmp2",
        "AcceptedCmp3",
        "AcceptedCmp4",
        "AcceptedCmp5",
        "Complain",
        "Response"
    ]
].copy()

fact_customer = fact_customer.rename(
    columns={"ID": "Customer_ID"}
)

fact_customer.insert(
    0,
    "Fact_ID",
    range(1, len(fact_customer) + 1)
)

# -----------------------------------
# 8. Create database folder if needed
# -----------------------------------

os.makedirs("database", exist_ok=True)

# -----------------------------------
# 9. Connect to SQLite database
# -----------------------------------

conn = sqlite3.connect(
    "database/ecommerce_warehouse.db"
)

# -----------------------------------
# 10. Load tables into warehouse
# -----------------------------------

dim_customer.to_sql(
    "DimCustomer",
    conn,
    if_exists="replace",
    index=False
)

dim_education.to_sql(
    "DimEducation",
    conn,
    if_exists="replace",
    index=False
)

dim_marital.to_sql(
    "DimMaritalStatus",
    conn,
    if_exists="replace",
    index=False
)

dim_date.to_sql(
    "DimDate",
    conn,
    if_exists="replace",
    index=False
)

fact_customer.to_sql(
    "FactCustomerAnalysis",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("\nDATA WAREHOUSE CREATED SUCCESSFULLY!")

print("\nTables created:")
print("1. DimCustomer")
print("2. DimEducation")
print("3. DimMaritalStatus")
print("4. DimDate")
print("5. FactCustomerAnalysis")

print("\nDatabase file:")
print("database/ecommerce_warehouse.db")