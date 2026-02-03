import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("sales_data.csv")

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month_name()

# Calculate Revenue & Profit
df["Revenue"] = df["Units_Sold"] * df["Unit_Price"]
df["Profit"] = df["Units_Sold"] * (df["Unit_Price"] - df["Cost_Price"])

print("\n📌 Dataset Preview:")
print(df.head())

# ---------------------------
# 1. Monthly Sales Trend
monthly_sales = df.groupby("Month")["Revenue"].sum()

plt.figure()
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graphs/monthly_sales.png")
plt.show()

# ---------------------------
# 2. Best Selling Products
product_sales = df.groupby("Product")["Units_Sold"].sum()

plt.figure()
product_sales.plot(kind="bar")
plt.title("Best Selling Products")
plt.ylabel("Units Sold")
plt.tight_layout()
plt.savefig("graphs/best_products.png")
plt.show()

# ---------------------------
# 3. Profit by Category
category_profit = df.groupby("Category")["Profit"].sum()

plt.figure()
sns.barplot(x=category_profit.index, y=category_profit.values)
plt.title("Profit by Category")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("graphs/category_profit.png")
plt.show()

print("\n✅ Analysis Completed Successfully!")
