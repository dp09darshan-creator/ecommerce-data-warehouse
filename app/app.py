import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="E-Commerce Customer Analytics",
    page_icon="🛒",
    layout="wide"
)

# =====================================================
# DATABASE CONNECTION
# =====================================================

@st.cache_data
def load_data():

    conn = sqlite3.connect(
        "database/ecommerce_warehouse.db"
    )

    query = """
    SELECT
        f.Fact_ID,
        c.Customer_ID,
        c.Age,
        c.Income,
        c.Total_Children,
        c.Recency,
        e.Education,
        m.Marital_Status,
        d.Year,
        d.Quarter,
        d.Month_Name,
        f.MntWines,
        f.MntFruits,
        f.MntMeatProducts,
        f.MntFishProducts,
        f.MntSweetProducts,
        f.MntGoldProds,
        f.NumWebPurchases,
        f.NumCatalogPurchases,
        f.NumStorePurchases,
        f.NumDealsPurchases,
        f.NumWebVisitsMonth,
        f.Total_Spending,
        f.Total_Purchases,
        f.Response,
        f.Complain

    FROM FactCustomerAnalysis f

    JOIN DimCustomer c
        ON f.Customer_ID = c.Customer_ID

    JOIN DimEducation e
        ON f.Education_Key = e.Education_Key

    JOIN DimMaritalStatus m
        ON f.Marital_Key = m.Marital_Key

    JOIN DimDate d
        ON f.Date_Key = d.Date_Key
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df


df = load_data()


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("🛒 E-Commerce DW")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Customer Analysis",
        "Purchase Analysis",
        "OLAP Analysis",
        "Data Explorer"
    ]
)


# =====================================================
# DASHBOARD
# =====================================================

if page == "Dashboard":

    st.title("🛒 E-Commerce Customer Analytics")

    st.write(
        "Customer purchasing and marketing analysis "
        "using an E-Commerce Data Warehouse."
    )

    st.divider()

    # -----------------------------------------
    # KPI CALCULATIONS
    # -----------------------------------------

    total_customers = df["Customer_ID"].nunique()

    total_spending = df["Total_Spending"].sum()

    total_purchases = df["Total_Purchases"].sum()

    average_spending = df["Total_Spending"].mean()

    web_purchases = df["NumWebPurchases"].sum()

    response_rate = df["Response"].mean() * 100


    # -----------------------------------------
    # KPI CARDS
    # -----------------------------------------

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "👥 Total Customers",
            f"{total_customers:,}"
        )

    with col2:
        st.metric(
            "💰 Total Customer Spending",
            f"{total_spending:,.0f}"
        )

    with col3:
        st.metric(
            "🛒 Total Purchases",
            f"{total_purchases:,}"
        )


    col4, col5, col6 = st.columns(3)

    with col4:
        st.metric(
            "💵 Average Spending",
            f"{average_spending:,.2f}"
        )

    with col5:
        st.metric(
            "🌐 Web Purchases",
            f"{web_purchases:,}"
        )

    with col6:
        st.metric(
            "📢 Campaign Response",
            f"{response_rate:.1f}%"
        )


    st.divider()


    # =================================================
    # CHART 1 - SPENDING BY EDUCATION
    # =================================================

    education_spending = (
        df.groupby("Education")["Total_Spending"]
        .sum()
        .reset_index()
        .sort_values(
            "Total_Spending",
            ascending=False
        )
    )

    fig1 = px.bar(
        education_spending,
        x="Education",
        y="Total_Spending",
        title="Customer Spending by Education"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )


    # =================================================
    # CHART 2 - PURCHASE CHANNEL
    # =================================================

    purchase_channel = pd.DataFrame({
        "Channel": [
            "Web",
            "Catalog",
            "Store"
        ],

        "Purchases": [
            df["NumWebPurchases"].sum(),
            df["NumCatalogPurchases"].sum(),
            df["NumStorePurchases"].sum()
        ]
    })

    fig2 = px.pie(
        purchase_channel,
        names="Channel",
        values="Purchases",
        title="Purchases by Channel"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )


    # =================================================
    # CHART 3 - SPENDING BY MARITAL STATUS
    # =================================================

    marital_spending = (
        df.groupby("Marital_Status")["Total_Spending"]
        .sum()
        .reset_index()
        .sort_values(
            "Total_Spending",
            ascending=False
        )
    )

    fig3 = px.bar(
        marital_spending,
        x="Marital_Status",
        y="Total_Spending",
        title="Customer Spending by Marital Status"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )


# =====================================================
# CUSTOMER ANALYSIS
# =====================================================

elif page == "Customer Analysis":

    st.title("👥 Customer Analysis")

    st.write(
        "Analyze customer demographics, income, "
        "education and purchasing behavior."
    )

    education = (
        df.groupby("Education")
        .agg(
            Customers=("Customer_ID", "nunique"),
            Average_Income=("Income", "mean"),
            Average_Spending=("Total_Spending", "mean")
        )
        .reset_index()
    )

    st.subheader("Customers by Education")

    st.dataframe(
        education,
        use_container_width=True
    )

    fig = px.bar(
        education,
        x="Education",
        y="Customers",
        title="Number of Customers by Education"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =====================================================
# PURCHASE ANALYSIS
# =====================================================

elif page == "Purchase Analysis":

    st.title("🛍️ Purchase Analysis")

    product_spending = pd.DataFrame({

        "Product": [
            "Wines",
            "Fruits",
            "Meat",
            "Fish",
            "Sweets",
            "Gold"
        ],

        "Spending": [
            df["MntWines"].sum(),
            df["MntFruits"].sum(),
            df["MntMeatProducts"].sum(),
            df["MntFishProducts"].sum(),
            df["MntSweetProducts"].sum(),
            df["MntGoldProds"].sum()
        ]
    })

    fig = px.bar(
        product_spending,
        x="Product",
        y="Spending",
        title="Customer Spending by Product Category"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =====================================================
# OLAP ANALYSIS
# =====================================================

elif page == "OLAP Analysis":

    st.title("🔄 OLAP Analysis")

    operation = st.selectbox(
        "Select OLAP Operation",
        [
            "Roll-up",
            "Drill-down",
            "Slice",
            "Dice",
            "Pivot"
        ]
    )

    if operation == "Roll-up":

        st.subheader("Roll-up: Yearly Customer Spending")

        result = (
            df.groupby("Year")["Total_Spending"]
            .sum()
            .reset_index()
        )

        st.dataframe(
            result,
            use_container_width=True
        )


    elif operation == "Drill-down":

        st.subheader(
            "Drill-down: Year → Quarter → Month"
        )

        result = (
            df.groupby(
                ["Year", "Quarter", "Month_Name"]
            )["Total_Spending"]
            .sum()
            .reset_index()
        )

        st.dataframe(
            result,
            use_container_width=True
        )


    elif operation == "Slice":

        st.subheader("Slice by Education")

        selected_education = st.selectbox(
            "Select Education",
            sorted(df["Education"].unique())
        )

        result = df[
            df["Education"] == selected_education
        ]

        st.dataframe(
            result,
            use_container_width=True
        )


    elif operation == "Dice":

        st.subheader("Dice Analysis")

        selected_education = st.selectbox(
            "Education",
            sorted(df["Education"].unique())
        )

        selected_marital = st.selectbox(
            "Marital Status",
            sorted(df["Marital_Status"].unique())
        )

        selected_year = st.selectbox(
            "Year",
            sorted(df["Year"].unique())
        )

        result = df[
            (df["Education"] == selected_education)
            &
            (df["Marital_Status"] == selected_marital)
            &
            (df["Year"] == selected_year)
        ]

        st.write(
            "Matching Customers:",
            len(result)
        )

        st.dataframe(
            result,
            use_container_width=True
        )


    elif operation == "Pivot":

        st.subheader(
            "Pivot: Education vs Purchase Channel"
        )

        pivot = (
            df.groupby("Education")
            [
                [
                    "NumWebPurchases",
                    "NumCatalogPurchases",
                    "NumStorePurchases"
                ]
            ]
            .sum()
        )

        st.dataframe(
            pivot,
            use_container_width=True
        )


# =====================================================
# DATA EXPLORER
# =====================================================

elif page == "Data Explorer":

    st.title("📁 Data Explorer")

    st.write(
        "Explore the integrated data retrieved "
        "from the E-Commerce Data Warehouse."
    )

    st.write(
        "Total Records:",
        len(df)
    )

    st.dataframe(
        df,
        use_container_width=True
    )