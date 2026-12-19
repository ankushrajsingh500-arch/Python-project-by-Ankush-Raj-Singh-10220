import pandas as pd
import numpy as np

data = {
    "Order_ID": range(1, 16),
    "Date": ["2026-12-01"] * 15,
    "Region": ["North", "South", "East", "West", "North",
               "South", "East", "West", "North", "South",
               "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Clothing", "Food", "Electronics",
                 "Clothing", "Food", "Electronics", "Clothing",
                 "Food", "Electronics", "Clothing", "Food",
                 "Electronics", "Clothing", "Food"],
    "Product": ["Laptop", "Shirt", "Rice", "Mouse", "Jeans",
                "Wheat", "Mobile", "Shoes", "Sugar", "Keyboard",
                "Jacket", "Oil", "Tablet", "Tshirt", "Tea"],
    "Units_Sold": [2, 3, 5, 4, 2, 6, np.nan, 3, 5, 2, 4, 3, 1, 2, 5],
    "Unit_Price": [40000, 500, 100, 500, 800, 60, 15000,
                   1200, 50, 1000, 1500, np.nan, 20000, 400, 200]
}

df = pd.DataFrame(data)

# Add duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Data:")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

# Calculate total sales
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCleaned Data:")
print(df)

# loc and iloc
print("\nUsing loc:")
print(df.loc[df["Region"] == "North"])

print("\nUsing iloc:")
print(df.iloc[0:5])

# Group by Region
print("\nRegion Summary:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

# Group by Category
print("\nCategory Summary:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

# Statistics
print("\nDescription:")
print(df.describe())