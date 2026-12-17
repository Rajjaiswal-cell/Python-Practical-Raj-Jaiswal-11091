# Name: Raj Jaiswal
# Roll Number: 11091
# Unit: 5
# Question Number: 5.1

import pandas as pd
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parent

data = {
    "Order_ID": list(range(1001, 1016)),
    "Date": ["2026-12-01", "2026-12-01", "2026-12-02", "2026-12-02", "2026-12-03",
             "2026-12-03", "2026-12-04", "2026-12-04", "2026-12-05", "2026-12-05",
             "2026-12-06", "2026-12-06", "2026-12-07", "2026-12-07", "2026-12-08"],
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West",
               "North", "South", "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Clothing", "Food", "Electronics", "Food", "Clothing",
                 "Electronics", "Food", "Clothing", "Electronics", "Food", "Clothing",
                 "Electronics", "Food", "Clothing"],
    "Product": ["Phone", "Shirt", "Rice", "Laptop", "Oil", "Jeans", "Tablet", "Wheat",
                "Jacket", "Headphones", "Tea", "Shoes", "Camera", "Sugar", "Cap"],
    "Units_Sold": [2, 5, 10, 1, 8, 3, 2, 12, 2, 4, 6, 2, 1, 9, 3],
    "Unit_Price": [15000, 800, 100, 55000, 150, 1200, 18000, 60, 2500, 2000, 300, 1800, 30000, 50, 500],
}

df = pd.DataFrame(data)
df.loc[2, "Unit_Price"] = float("nan")
df.loc[5, "Units_Sold"] = float("nan")
df.loc[8, "Region"] = None
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)  # Add 2 duplicate rows

print("--- ORIGINAL DATA ---")
print(df.to_string(index=False))

df = df.drop_duplicates().copy()
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])

# Series arithmetic and index alignment
units = df["Units_Sold"]
prices = df["Unit_Price"]
df["Total_Sales"] = units * prices

print("\n--- CLEANED DATA ---")
print(df.to_string(index=False))
print("\nRows where Total_Sales > 5000 (loc):")
print(df.loc[df["Total_Sales"] > 5000, ["Order_ID", "Product", "Total_Sales"]])
print("\nFirst three rows (iloc):")
print(df.iloc[:3])

print("\n--- REGION SUMMARY ---")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n--- CATEGORY SUMMARY ---")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n--- DESCRIPTIVE STATISTICS ---")
print(df.describe(include="all"))

df.to_csv(OUTPUT_DIR / "cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
