import pandas as pd
import numpy as np
df = pd.read_csv("retail_dataset_2000_rows.csv")

print(df.head())
print(df.shape)
print(df.info())

print("----------------------------Check Dataset Before Cleaning-----------------------------------------")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])
print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Records:")
print(df.duplicated().sum())
print("\nData Types:")
print(df.dtypes)

print("--------------------------Handle Missing Values-------------------------------------------------------")
# Convert numeric columns first
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["Unit_Price"] = pd.to_numeric(df["Unit_Price"], errors="coerce")

# Remove rows with missing essential values
df = df.dropna(subset=["Order_ID", "Order_Date"])

# Fill missing numeric values with median
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

# Fill missing categorical values
categorical_columns = [
    "Customer_ID", "Product", "Category",
    "Region", "Payment_Method"
]

for col in categorical_columns:
    df[col] = df[col].fillna("Unknown")

print(df.isnull().sum())

print("-------------------------Remove Duplicate Records----------------------------------")
# Check duplicate records
print("Duplicates Before:",
      df.duplicated().sum())

# Remove exact duplicate records
df = df.drop_duplicates()

# Check after removing duplicates
print("Duplicates After:",
      df.duplicated().sum())

print("-----------------------------------Standardize Inconsistent Category Names-----------------------------------")
category_columns = [
    "Product", "Category",
    "Region", "Payment_Method"
]

for col in category_columns:
    df[col] = (
        df[col]
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
        .str.title()
    )

print(df[category_columns].head())

print("--------------------------------------Convert Data Types---------------------------------------------------------")
# Convert ID columns into string
df["Order_ID"] = df["Order_ID"].astype("string")
df["Customer_ID"] = df["Customer_ID"].astype("string")

# Convert date column
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

# Convert numeric columns
df["Quantity"] = df["Quantity"].astype("Int64")

df["Unit_Price"] = pd.to_numeric(df["Unit_Price"], errors="coerce").astype(float)

# Check data types
print(df.dtypes)

print("----------------------------------Document Each Transformation---------------------------------------------")
cleaning_log = pd.DataFrame({
    "Transformation": [
        "Missing Values",
        "Duplicate Records",
        "Category Standardization",
        "Date Conversion",
        "Numeric Conversion"
    ],

    "Description": [
        "Filled missing values using median and Unknown.",
        "Removed confirmed exact duplicate records.",
        "Standardized text using strip and title case.",
        "Converted Order_Date into datetime format.",
        "Converted Quantity and Unit_Price into numeric types."
    ]
})

print(cleaning_log)

print("---------------------------------------Compare Records Before and After Cleaning-------------------------------")
# Original dataset
original_df = pd.read_csv("retail_dataset_2000_rows.csv")

before_rows = len(original_df)

# Calculate original totals
original_quantity = pd.to_numeric( original_df["Quantity"], errors="coerce").sum()

original_revenue = (
    pd.to_numeric(original_df["Quantity"], errors="coerce") *
    pd.to_numeric(original_df["Unit_Price"], errors="coerce")).sum()

# Calculate cleaned totals
after_rows = len(df)
after_quantity = df["Quantity"].sum()
df["Sales"] = df["Quantity"] * df["Unit_Price"]
after_revenue = df["Sales"].sum()

# Comparison
comparison = pd.DataFrame({
    "Metric": [
        "Total Records",
        "Total Quantity",
        "Total Revenue"
    ],

    "Before Cleaning": [
        before_rows,
        original_quantity,
        original_revenue
    ],

    "After Cleaning": [
        after_rows,
        after_quantity,
        after_revenue
    ]
})

print(comparison)

print("----------------------------------Save the Cleaned Dataset----------------------------------")
# Save cleaned dataset
df.to_csv("cleaned_retail_dataset.csv", index=False)

# Save cleaning log
cleaning_log.to_csv("cleaning_log.csv", index=False)

# Save comparison report
comparison.to_csv("before_after_comparison.csv", index=False)

print("All files saved successfully!")


print("-------------------------Total revenue using available transaction fields-------------------------")
df["Revenue"] = df["Quantity"] * df["Unit_Price"]
total_revenue = df["Revenue"].sum()
print("Total Revenue:", total_revenue)

print("------------------------Calculate the number of orders---------------------------------------")
total_orders = df["Order_ID"].nunique()
print("Total Orders:", total_orders)

print("------------------------Calculate Average Order Value------------------------------------------")
average_order_value = total_revenue / total_orders
print("Average Order Value:", average_order_value)

print("------------------------Calculate total units sold---------------------------------------------")
total_units_sold = df["Quantity"].sum()
print("Total Units Sold:", total_units_sold)

print("------------------------Calculate revenue by product and category-------------------------------")
product_revenue = df.groupby("Product")["Revenue"].sum() # product wise revenue
print(product_revenue)
category_revenue = df.groupby("Category")["Revenue"].sum() # category wise revenue
print(category_revenue)

print("--------------------------Create monthly and quarterly date fields-------------------------------")
# Convert Order_Date into datetime format
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Create Year column
df["Year"] = df["Order_Date"].dt.year

# Create Month column
df["Month"] = df["Order_Date"].dt.month

# Create Month Name
df["Month_Name"] = df["Order_Date"].dt.month_name()

# Create Year-Month column
df["Year_Month"] = df["Order_Date"].dt.to_period("M").astype(str)

# Create Quarter column
df["Quarter"] = df["Order_Date"].dt.quarter

# Create Year-Quarter column
df["Year_Quarter"] = (
    df["Order_Date"].dt.to_period("Q").astype(str)
)

print(df[[
    "Order_Date",
    "Year",
    "Month",
    "Month_Name",
    "Year_Month",
    "Quarter",
    "Year_Quarter"
]].head())

# Save analysis-ready dataset
df.to_csv("Day20_Analysis_Ready_Dataset.csv", index=False)

print("\nAnalysis-ready dataset saved successfully!")

print("--------------Day 22------------------------------------")
print("--------------Group Sales by Day, Month, or Quarter-------------------------")
print("------------------------------Group Sales by Day-------------------------------------")
daily_sales = df.groupby(
    df['Order_Date'].dt.date
).agg(
    Total_Revenue=('Revenue', 'sum'),
    Total_Orders=('Order_ID', 'nunique')
).reset_index()
print("Daily Sales:")
print(daily_sales.head(10))

print("-----------------------------Group Sales by Month-------------------------------------")
monthly_sales = df.groupby(
    df['Order_Date'].dt.to_period('M')
).agg(
    Total_Revenue=('Revenue', 'sum'),
    Total_Orders=('Order_ID', 'nunique')
).reset_index()

print("Monthly Sales:")
print(monthly_sales)
print("----------------------Group Sales by Quarter--------------------------------------")
quarterly_sales = df.groupby(
    df['Order_Date'].dt.to_period('Q')
).agg(
    Total_Revenue=('Revenue', 'sum'),
    Total_Orders=('Order_ID', 'nunique')
).reset_index()

print("Quarterly Sales:")
print(quarterly_sales)

print("------------------------Calculate Revenue-------------------------------------------")
# Convert Order_Date into datetime
df['Order_Date'] = pd.to_datetime(
    df['Order_Date'], errors='coerce'
)

# Create Day, Month and Quarter columns
df['Day'] = df['Order_Date'].dt.strftime('%Y-%m-%d')

df['Month'] = df['Order_Date'].dt.to_period('M')

df['Quarter'] = df['Order_Date'].dt.to_period('Q')

# Calculate Revenue
df['Revenue'] = df['Quantity'] * df['Unit_Price']

print("Daily Sales:")
print(daily_sales.head(10))

print("\nMonthly Sales:")
print(monthly_sales)

print("\nQuarterly Sales:")
print(quarterly_sales)

print("-----------------------------------create line chart-----------------------------------")

import matplotlib.pyplot as plt

plt.figure(figsize=(14, 6))

plt.plot(
    monthly_sales['Order_Date'].astype(str),
    monthly_sales['Total_Revenue'],
    marker='o',
    linestyle='-',
    label='Monthly Sales'
)

plt.title('Monthly Sales Trend Analysis')
plt.xlabel('Month')
plt.ylabel('Total Revenue')

plt.xticks(rotation=45)

plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()

print("--------------------------------Identify High and Low Sales--------------------------------------")

# Calculate Average Sales
average_sales = monthly_sales['Total_Revenue'].mean()

# Calculate Standard Deviation
std_sales = monthly_sales['Total_Revenue'].std()

# Set High and Low Limits
high_limit = average_sales + std_sales
low_limit = average_sales - std_sales

# Identify Sales Status
monthly_sales['Sales_Status'] = 'Normal Sales'

monthly_sales.loc[
    monthly_sales['Total_Revenue'] > high_limit,
    'Sales_Status'
] = 'High Sales'

monthly_sales.loc[
    monthly_sales['Total_Revenue'] < low_limit,
    'Sales_Status'
] = 'Low Sales'

# Display Results
print("Average Sales:", average_sales)

print("\nSales Analysis:")
print(monthly_sales[
    ['Order_Date', 'Total_Revenue', 'Sales_Status']
])

# Display High Sales
print("\nHigh Sales Periods:")
print(monthly_sales[
    monthly_sales['Sales_Status'] == 'High Sales'
])

# Display Low Sales
print("\nLow Sales Periods:")
print(monthly_sales[
    monthly_sales['Sales_Status'] == 'Low Sales'
])

print("----------------------Compare changes in revenue with changes in order volume-----------------------")

# Sort data by Month
monthly_sales = monthly_sales.sort_values('Order_Date')

# Calculate Revenue Percentage Change
monthly_sales['Revenue_Change'] = (
    monthly_sales['Total_Revenue'].pct_change() * 100
)

# Calculate Order Percentage Change
monthly_sales['Order_Change'] = (
    monthly_sales['Total_Orders'].pct_change() * 100
)

# Display Comparison
print("Revenue vs Order Volume Comparison:")

print(monthly_sales[
    ['Order_Date',
     'Total_Revenue',
     'Total_Orders',
     'Revenue_Change',
     'Order_Change']
])

print("-------------------------------Three Observations-------------------------------")
# 1. Highest Revenue Month
highest_revenue = monthly_sales.loc[
    monthly_sales['Total_Revenue'].idxmax()
]

# 2. Lowest Revenue Month (excluding incomplete October 2026)
complete_months = monthly_sales[
    monthly_sales['Order_Date'].astype(str) < '2026-10'
]

lowest_revenue = complete_months.loc[
    complete_months['Total_Revenue'].idxmin()
]

# 3. Highest Order Count Month
highest_orders = monthly_sales.loc[
    monthly_sales['Total_Orders'].idxmax()
]

# Display Observations
print("OBSERVATION 1: Highest Revenue")
print(highest_revenue)

print("\nOBSERVATION 2: Lowest Revenue")
print(lowest_revenue)

print("\nOBSERVATION 3: Highest Order Count")
print(highest_orders)

print("------------------------------------Day 23------------------------------------------")
print("-----------------------------Calculate revenue and quantity by product-------------------------------")
print("------------------------------------Load and clean dataset-----------------------------------")
df_work = df.copy()

df_work["Quantity"] = pd.to_numeric(
    df_work["Quantity"], errors="coerce"
)

df_work["Unit_Price"] = pd.to_numeric(
    df_work["Unit_Price"], errors="coerce"
)

df_work["Order_Date"] = pd.to_datetime(
    df_work["Order_Date"], errors="coerce"
)

# Remove invalid records
df_work = df_work[
    df_work["Quantity"].between(1, 7) &
    (df_work["Unit_Price"] > 0) &
    df_work["Order_Date"].notna() &
    df_work["Product"].notna() &
    df_work["Category"].notna()
].copy()

# Calculate Revenue
df_work["Revenue"] = (
    df_work["Quantity"] * df_work["Unit_Price"]
)

print("--------------------------------Calculate revenue and quantity by product-----------------------------")
product_sales = df_work.groupby("Product").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum")
).reset_index()

product_sales = product_sales.sort_values(
    by="Total_Revenue", ascending=False
)

print(" Product-wise Sales and Revenue")
print(product_sales.to_string(index=False))

print("-----------------------------------Group products into categories---------------------------------------")
category_sales = df_work.groupby("Category").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum")
).reset_index()

print("\n Category-wise Performance")
print(category_sales.to_string(index=False))

print("-----------------------------------Rank highest and lowest revenue products----------------------------")
product_sales["Rank"] = (
    product_sales["Total_Revenue"]
    .rank(method="dense", ascending=False)
    .astype(int)
)

print("\n Product Revenue Ranking")
print(product_sales.to_string(index=False))

highest_product = product_sales.iloc[0]
lowest_product = product_sales.iloc[-1]

print("\nHighest Revenue Product:")
print(highest_product)

print("\nLowest Revenue Product:")
print(lowest_product)

print("--------------------------------------Create Bar Charts----------------------------------")

# Product Revenue Chart
plt.figure(figsize=(10, 5))
plt.bar(
    product_sales["Product"],
    product_sales["Total_Revenue"]
)
plt.title("Product-wise Total Revenue")
plt.xlabel("Product")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Product Quantity Chart
plt.figure(figsize=(10, 5))
plt.bar(
    product_sales["Product"],
    product_sales["Total_Quantity"]
)
plt.title("Product-wise Quantity Sold")
plt.xlabel("Product")
plt.ylabel("Total Quantity")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Category Revenue Chart
plt.figure(figsize=(8, 5))
plt.bar(
    category_sales["Category"],
    category_sales["Total_Revenue"]
)
plt.title("Category-wise Total Revenue")
plt.xlabel("Category")
plt.ylabel("Total Revenue")
plt.tight_layout()
plt.show()

print("----------------------------------Compare Product Volume with Revenue Contribution-----------------------------")
product_sales["Revenue_Contribution"] = (
    product_sales["Total_Revenue"] /
    product_sales["Total_Revenue"].sum()
) * 100

product_sales["Quantity_Contribution"] = (
    product_sales["Total_Quantity"] /
    product_sales["Total_Quantity"].sum()
) * 100

comparison = product_sales[
    [
        "Product",
        "Total_Quantity",
        "Total_Revenue",
        "Quantity_Contribution",
        "Revenue_Contribution"
    ]
]

print("\n Product Volume vs Revenue Contribution")
print(comparison.round(2).to_string(index=False))


print("-----------------------------------------Recommendations--------------------------------------------")
print("\n Business Recommendations")
print("1. Focus on high-revenue products like Laptop and Mobile.")
print("2. Maintain sufficient inventory of high-performing products.")
print("3. Improve marketing strategies for low-revenue products.")
print("4. Analyze customer demand before increasing stock.")
print("5. Focus on improving sales of Accessories.")

print("-------------------------Day 24---------------------------------------------")
print("------------------------------------Calculate total purchases per customer------------------------------")
# Calculate Order Amount
df['Order_Amount'] = df['Quantity'] * df['Unit_Price']
print(df.head())

total_purchases = df.groupby('Customer_ID')['Order_Amount'].sum()
print(total_purchases)

print("----------------------------Count orders per customer----------------------------------------")
order_count = df.groupby('Customer_ID')['Order_ID'].nunique()

print(order_count)

print("------------------------------------Calculate average order value------------------------------------")
total = df.groupby('Customer_ID')['Order_Amount'].sum()
orders = df.groupby('Customer_ID')['Order_ID'].nunique()

avg_order_value = total / orders

print(avg_order_value)

print("---------------------------------------Identify repeat customers--------------------------------------")
customer_orders = df.groupby('Customer_ID')['Order_ID'].nunique()
repeat_customers = customer_orders[customer_orders > 1]

print("Repeat Customers:")
print(repeat_customers)

print("--------------------------------------Compare purchasing patterns across customer groups-----------------------------------")
customer_orders = df.groupby('Customer_ID')['Order_ID'].nunique()

customer_group = pd.cut(
    customer_orders,
    bins=[0, 1, 3, float('inf')],
    labels=['One-Time', 'Repeat', 'Frequent']
)

customer_analysis = pd.DataFrame({
    'Total_Orders': customer_orders,
    'Customer_Group': customer_group
})

print(customer_analysis)

print("----------------------------------------Protect customer privacy--------------------------------------------------")
# Create a copy for sharing the report

df_private = df.copy()

df_private['Customer_ID'] = [
    f'Customer_{i+1}'
    for i in range(len(df_private))
]

print(df_private.head())