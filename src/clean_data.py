import pandas as pd

# Load original dataset
df = pd.read_csv("data/raw/customer_data.csv")

print("Original Shape:", df.shape)

# -------------------------------
# 1. Remove duplicate rows
# -------------------------------
df = df.drop_duplicates()

# -------------------------------
# 2. Handle missing Income values
# -------------------------------
df["Income"] = df["Income"].fillna(df["Income"].median())

# -------------------------------
# 3. Convert date column
# -------------------------------
df["Dt_Customer"] = pd.to_datetime(
    df["Dt_Customer"],
    dayfirst=True,
    errors="coerce"
)

# -------------------------------
# 4. Create Age
# -------------------------------
# Use a fixed analysis year so results stay reproducible.
df["Age"] = 2026 - df["Year_Birth"]

# -------------------------------
# 5. Create Total Spending
# -------------------------------
df["Total_Spending"] = (
    df["MntWines"]
    + df["MntFruits"]
    + df["MntMeatProducts"]
    + df["MntFishProducts"]
    + df["MntSweetProducts"]
    + df["MntGoldProds"]
)

# -------------------------------
# 6. Create Total Purchases
# -------------------------------
df["Total_Purchases"] = (
    df["NumWebPurchases"]
    + df["NumCatalogPurchases"]
    + df["NumStorePurchases"]
)

# -------------------------------
# 7. Create Total Children
# -------------------------------
df["Total_Children"] = df["Kidhome"] + df["Teenhome"]

# -------------------------------
# 8. Create Join Year and Month
# -------------------------------
df["Join_Year"] = df["Dt_Customer"].dt.year
df["Join_Month"] = df["Dt_Customer"].dt.month_name()

# -------------------------------
# 9. Save cleaned dataset
# -------------------------------
df.to_csv(
    "data/processed/cleaned_customer_data.csv",
    index=False
)

print("\nCleaning completed successfully!")
print("Cleaned Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nFile saved:")
print("data/processed/cleaned_customer_data.csv")