import pandas as pd
import numpy as np

df = pd.read_csv("retail_dataset_2000_rows.csv")

print(df)
print("-------------------------------------------------------------------")
print("First 5 Rows:")
print(df.head())

print("Total Rows and Columns:")
print(df.shape)

print("Column Names:")
print(df.columns)
print("-------------Check Data type------------------------------")
print(df.dtypes)
print("--------------Check Data range-----------------------------")
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"], errors="coerce"
)

print("Start Date:", df["Order_Date"].min())
print("End Date:", df["Order_Date"].max())
print("--------------Check dataset information--------------------")
df.info()

print("--------------------Create Data Dictionary------------------------")
data_dictionary = {
    "Order_ID": "Unique order number",
    "Customer_ID": "Customer identification",
    "Product": "Product name",
    "Category": "Product category",
    "Quantity": "Number of products",
    "Unit_Price": "Price per product",
    "Order_Date": "Date of order",
    "Region": "Sales location",
    "Payment_Method": "Payment type"
}

for column, description in data_dictionary.items():
    print(column, ":", description)

print("----------------------------Record the dataset----------------------------------------------------")
source_info = {
    "Dataset Name": "Retail Sales Dataset",
    "Dataset Source": "Generated for educational practice",
    "Total Records": len(df),
    "Total Columns": len(df.columns),
    "Data Type": "Synthetic Data",
    "Purpose": "Data Analysis and Data Quality Audit",
    "Usage Conditions": "Educational and Internship Practice",
    "Original Dataset": "Preserved unchanged"
}

for key, value in source_info.items():
    print(key, ":", value)

print("---------------------------------------Check number of records and columns---------------------------------")
print("Total Records:", df.shape[0])
print("Total Columns:", df.shape[1])

print("Dataset Shape:", df.shape)
print("-----------------Check missing values------------------------")
print(df.isnull().sum())

print("-----------------Check duplicate records----------------------")
print("Duplicate Records:",
      df.duplicated().sum())

print("---------------Check invalid dates----------------------------")
print("Invalid Dates:",
      df["Order_Date"].isnull().sum())

print("--------------Check negative prices----------------------------")
price = pd.to_numeric(df["Unit_Price"], errors="coerce")

print("Negative Prices:",
      (price < 0).sum())

print("----------------Check unusual values--------------------------")
quantity = pd.to_numeric(df["Quantity"], errors="coerce")
price = pd.to_numeric(df["Unit_Price"], errors="coerce")
dates = pd.to_datetime(df["Order_Date"], errors="coerce")
print("High Quantity:")
print((quantity > 100).sum())

print("High Price:")
print((price > 90000).sum())

print("----------------------Final audit report--------------------------")
audit_report = pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.astype(str).values,
    "Missing Values": [df.isnull().sum().sum()] * len(df.columns),
    "Duplicate Records": [df.duplicated().sum()] * len(df.columns),
    "Invalid Dates": [dates.isnull().sum()] * len(df.columns),
    "Negative Quantity": [(quantity < 0).sum()] * len(df.columns),
    "Zero Quantity": [(quantity == 0).sum()] * len(df.columns),
    "High Quantity": [(quantity > 100).sum()] * len(df.columns),
    "Negative Price": [(price < 0).sum()] * len(df.columns),
    "High Price": [(price > 90000).sum()] * len(df.columns)

})

print(audit_report)
audit_report.to_csv("final_audit_report.csv", index=False)
print("Final Audit Report Saved Successfully!")


issues = [
    ["Missing Values", "All Columns", df.isnull().sum().sum(),
     "Some records contain missing data"],

    ["Duplicate Records", "All Columns", df.duplicated().sum(),
     "Repeated records found"],

    ["Invalid Dates", "Order_Date", dates.isnull().sum(),
     "Invalid or missing dates found"],

    ["Non-Numeric Quantity", "Quantity", quantity.isnull().sum(),
     "Quantity contains non-numeric or missing values"],

    ["Negative Quantity", "Quantity", (quantity < 0).sum(),
     "Quantity cannot be negative"],

    ["Zero Quantity", "Quantity", (quantity == 0).sum(),
     "Orders have zero quantity"],

    ["Unusual Quantity", "Quantity", (quantity > 100).sum(),
     "Quantity is unusually high"],

    ["Non-Numeric Price", "Unit_Price", price.isnull().sum(),
     "Price contains non-numeric or missing values"],

    ["Negative Price", "Unit_Price", (price < 0).sum(),
     "Price cannot be negative"],

    ["Unusual Price", "Unit_Price", (price > 90000).sum(),
     "Price is unusually high"]
]

# Convert into DataFrame
issue_table = pd.DataFrame(
    issues,
    columns=["Issue", "Column", "Count", "Description"]
)

print(issue_table)
issue_table.to_csv("data_quality_issues.csv", index=False)

print("----------------------Final audit report--------------------------")
audit_report = pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.astype(str).values,
    "Missing Values": [df.isnull().sum().sum()] * len(df.columns),
    "Duplicate Records": [df.duplicated().sum()] * len(df.columns),
    "Invalid Dates": [dates.isnull().sum()] * len(df.columns),
    "Negative Quantity": [(quantity < 0).sum()] * len(df.columns),
    "Zero Quantity": [(quantity == 0).sum()] * len(df.columns),
    "High Quantity": [(quantity > 100).sum()] * len(df.columns),
    "Negative Price": [(price < 0).sum()] * len(df.columns),
    "High Price": [(price > 90000).sum()] * len(df.columns)

})

print(audit_report)
audit_report.to_csv("final_audit_report.csv", index=False)
print("Final Audit Report Saved Successfully!")