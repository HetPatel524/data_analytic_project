# ============================
#   Superstore Sales Analysis
# ============================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# --------------------------------------
# 1. LOAD DATA
# --------------------------------------
print("Loading dataset...")
df = pd.read_csv(r"C:\Users\mitki\Desktop\Superstore-Analysis\Data\superstore_sales.csv", encoding="latin1")

print("\nFirst 5 rows:")
print(df.head())
print("\nDataset info:")
print(df.info())


# --------------------------------------
# 2. CLEAN THE DATA
# --------------------------------------
print("\nCleaning dataset...")

# Convert to datetime
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# Remove duplicates
df.drop_duplicates(inplace=True)

# Create profit margin
df["Profit Margin"] = df["Profit"] / df["Sales"]

# Create shipping delay
df["Shipping Delay (Days)"] = (df["Ship Date"] - df["Order Date"]).dt.days

print("\nCleaning complete!")
print(df.head())


# --------------------------------------
# 3. EXPLORATORY DATA ANALYSIS (EDA)
# --------------------------------------

print("\nRunning EDA...")

# ---------------- Sales Trend ----------------
df["Month"] = df["Order Date"].dt.to_period("M")
monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(12, 6))
monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.savefig(r"C:\Users\mitki\Desktop\Superstore-Analysis\visuals/monthly_sales.png")
plt.close()


# ---------------- Profit by Category ----------------
plt.figure(figsize=(8, 5))
df.groupby("Category")["Profit"].sum().plot(kind="bar", color="teal")
plt.title("Profit by Category")
plt.ylabel("Profit")
plt.savefig(r"C:\Users\mitki\Desktop\Superstore-Analysis\visuals/profit_by_category.png")
plt.close()


# ---------------- Sales by Region ----------------
plt.figure(figsize=(8, 5))
df.groupby("Region")["Sales"].sum().plot(kind="bar", color="orange")
plt.title("Sales by Region")
plt.ylabel("Sales")
plt.savefig(r"C:\Users\mitki\Desktop\Superstore-Analysis\visuals/sales_by_region.png")
plt.close()


# ---------------- Top 10 Products ----------------
top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 6))
top_products.plot(kind="barh", color="purple")
plt.title("Top 10 Best-Selling Products")
plt.xlabel("Sales")
plt.savefig(r"C:\Users\mitki\Desktop\Superstore-Analysis\visuals/top_products.png")
plt.close()


# ---------------- Shipping Delay ----------------
plt.figure(figsize=(8, 5))
sns.boxplot(df["Shipping Delay (Days)"])
plt.title("Shipping Delay Distribution")
plt.savefig(r"C:\Users\mitki\Desktop\Superstore-Analysis\visuals/shipping_delay.png")
plt.close()


print("\nEDA complete! Visuals saved in /visuals folder.")


# --------------------------------------
# 4. EXPORT CLEANED DATA
# --------------------------------------
df.to_csv(r"C:\Users\mitki\Desktop\Superstore-Analysis\Data/superstore_cleaned.csv", index=False)
print("Cleaned dataset exported to data/superstore_cleaned.csv")

print("\nAll tasks complete!")
