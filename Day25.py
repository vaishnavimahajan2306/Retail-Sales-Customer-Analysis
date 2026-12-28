import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("retail_dataset_2000_rows.csv")

# Convert Quantity into numeric format
df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')

# Calculate revenue
df['Revenue'] = df['Quantity'] * df['Unit_Price']

# Keep valid positive quantities and prices
df_valid = df[
    (df['Quantity'] > 0) &
    (df['Unit_Price'] > 0) &
    (df['Unit_Price'].notna())
].copy()
print("---------------------------------------------Group sales by region--------------------------------------")
# Group sales by region
region_sales = df_valid.groupby('Region').agg(
    Total_Revenue=('Revenue', 'sum'),
    Order_Count=('Order_ID', 'nunique')
).reset_index()

print(region_sales)

print("-------------------------------------revenue and order counts---------------------------------------")
# Calculate revenue and order count
regional_performance = df_valid.groupby('Region').agg(
    Total_Revenue=('Revenue', 'sum'),
    Total_Orders=('Order_ID', 'nunique'),
    Total_Quantity=('Quantity', 'sum')
).reset_index()

# Sort by revenue
regional_performance = regional_performance.sort_values(
    by='Total_Revenue',
    ascending=False
)

print(regional_performance.round(2))

print("--------------------------------------------Identify high- and low-performing segments-----------------------------")
# Find highest and lowest revenue regions
highest_region = regional_performance.loc[
    regional_performance['Total_Revenue'].idxmax()
]

lowest_region = regional_performance.loc[
    regional_performance['Total_Revenue'].idxmin()
]

print("Highest Performing Region:")
print(highest_region)

print("\nLowest Performing Region:")
print(lowest_region)

print("--------------------------------------------Create comparison charts-----------------------------------------------")
import matplotlib.pyplot as plt

# Revenue comparison chart
plt.figure(figsize=(9, 5))

plt.bar(
    regional_performance['Region'],
    regional_performance['Total_Revenue']
)

plt.title('Revenue Comparison by Region')
plt.xlabel('Region')
plt.ylabel('Total Revenue')
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


# Order count comparison chart
plt.figure(figsize=(9, 5))

plt.bar(
    regional_performance['Region'],
    regional_performance['Total_Orders']
)

plt.title('Order Count Comparison by Region')
plt.xlabel('Region')
plt.ylabel('Total Orders')
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()

print("------------------------------------Investigate possible differences in product mix or order volume---------------------")
# Compare product sales across regions
product_analysis = df_valid.groupby(
    ['Region', 'Product']
).agg(
    Total_Quantity=('Quantity', 'sum'),
    Total_Revenue=('Revenue', 'sum'),
    Total_Orders=('Order_ID', 'nunique')
).reset_index()

print(product_analysis.sort_values(
    by='Total_Revenue',
    ascending=False
).head(10))

print("--------------------------------------limitations in the available data-----------------------------------------")
# Check data limitations

print("Missing Values:")
print(df.isnull().sum())

print("\nInvalid Quantity Values:")
print(pd.to_numeric(
    df['Quantity'],
    errors='coerce'
).isna().sum())

print("\nDuplicate Order IDs:")
print(df['Order_ID'].duplicated().sum())

print("\nAvailable Regions:")
print(df['Region'].unique())

print("-----------------------------------------------Day 26----------------------------------------------------")
print("-----------------Compare relevant categories, regions, periods, or order characteristics.---------------------")
df["Quantity"] = pd.to_numeric(
    df["Quantity"], errors="coerce"
)
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"], errors="coerce"
)
df = df.dropna(
    subset=["Category", "Quantity",
            "Unit_Price", "Order_Date"]
)
df = df[
    (df["Quantity"] > 0) &
    (df["Unit_Price"] > 0)
]
df["Sales"] = df["Quantity"] * df["Unit_Price"]

comparison = df.groupby("Category").agg(
    Total_Orders=("Order_ID", "count"),
    Total_Quantity=("Quantity", "sum"),
    Total_Sales=("Sales", "sum"),
    Average_Sales=("Sales", "mean")
)

print(comparison.round(2))

print("--------------------------------- Use grouped summaries and appropriate statistical methods.------------------------")
from scipy.stats import f_oneway

electronics = df[
    df["Category"] == "Electronics"
]["Sales"]

furniture = df[
    df["Category"] == "Furniture"
]["Sales"]

accessories = df[
    df["Category"] == "Accessories"
]["Sales"]

f_stat, p_value = f_oneway(
    electronics,
    furniture,
    accessories
)

print("F-statistic:", round(f_stat, 2))
print("P-value:", p_value)

if p_value < 0.05:
    print("Reject Null Hypothesis")
    print("Significant difference exists.")
else:
    print("Fail to Reject Null Hypothesis")
    print("No significant difference found.")


print("----------------------------------------Day 28-------------------------------------------------")
print("--------------------------------------Check calculation")
import pandas as pd

df = pd.read_csv("cleaned_retail_dataset.csv")

# Calculate metrics
total_sales = df["Sales"].sum()
total_orders = df["Order_ID"].nunique()
total_quantity = df["Quantity"].sum()
average_order_value = total_sales / total_orders

print("Total Sales:", total_sales)
print("Total Orders:", total_orders)
print("Total Quantity:", total_quantity)
print("Average Order Value:", average_order_value)