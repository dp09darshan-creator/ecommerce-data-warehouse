import sqlite3
import pandas as pd

# Connect to the data warehouse
conn = sqlite3.connect("database/ecommerce_warehouse.db")


# =====================================================
# 1. ROLL-UP
# Group customer spending by Year
# =====================================================

print("\n========== ROLL-UP ==========")

rollup_query = """
SELECT
    d.Year,
    SUM(f.Total_Spending) AS Total_Spending
FROM FactCustomerAnalysis f
JOIN DimDate d
    ON f.Date_Key = d.Date_Key
GROUP BY d.Year
ORDER BY d.Year;
"""

rollup = pd.read_sql_query(rollup_query, conn)

print(rollup)


# =====================================================
# 2. DRILL-DOWN
# Year -> Quarter -> Month
# =====================================================

print("\n========== DRILL-DOWN ==========")

drilldown_query = """
SELECT
    d.Year,
    d.Quarter,
    d.Month_Name,
    SUM(f.Total_Spending) AS Total_Spending
FROM FactCustomerAnalysis f
JOIN DimDate d
    ON f.Date_Key = d.Date_Key
GROUP BY
    d.Year,
    d.Quarter,
    d.Month,
    d.Month_Name
ORDER BY
    d.Year,
    d.Month;
"""

drilldown = pd.read_sql_query(drilldown_query, conn)

print(drilldown.head(20))


# =====================================================
# 3. SLICE
# Only customers with Graduation education
# =====================================================

print("\n========== SLICE ==========")

slice_query = """
SELECT
    e.Education,
    COUNT(*) AS Total_Customers,
    SUM(f.Total_Spending) AS Total_Spending,
    AVG(f.Total_Spending) AS Average_Spending
FROM FactCustomerAnalysis f
JOIN DimEducation e
    ON f.Education_Key = e.Education_Key
WHERE e.Education = 'Graduation'
GROUP BY e.Education;
"""

slice_result = pd.read_sql_query(slice_query, conn)

print(slice_result)


# =====================================================
# 4. DICE
# Graduation + Married + Year condition
# =====================================================

print("\n========== DICE ==========")

dice_query = """
SELECT
    e.Education,
    m.Marital_Status,
    d.Year,
    COUNT(*) AS Total_Customers,
    SUM(f.Total_Spending) AS Total_Spending
FROM FactCustomerAnalysis f

JOIN DimEducation e
    ON f.Education_Key = e.Education_Key

JOIN DimMaritalStatus m
    ON f.Marital_Key = m.Marital_Key

JOIN DimDate d
    ON f.Date_Key = d.Date_Key

WHERE
    e.Education = 'Graduation'
    AND m.Marital_Status = 'Married'
    AND d.Year = 2013

GROUP BY
    e.Education,
    m.Marital_Status,
    d.Year;
"""

dice_result = pd.read_sql_query(dice_query, conn)

print(dice_result)


# =====================================================
# 5. PIVOT
# Education vs Purchase Channel
# =====================================================

print("\n========== PIVOT ==========")

pivot_query = """
SELECT
    e.Education,
    SUM(f.NumWebPurchases) AS Web_Purchases,
    SUM(f.NumCatalogPurchases) AS Catalog_Purchases,
    SUM(f.NumStorePurchases) AS Store_Purchases
FROM FactCustomerAnalysis f
JOIN DimEducation e
    ON f.Education_Key = e.Education_Key
GROUP BY e.Education
ORDER BY e.Education;
"""

pivot_data = pd.read_sql_query(pivot_query, conn)

print(pivot_data)


# Close database connection
conn.close()

print("\nOLAP operations completed successfully!")