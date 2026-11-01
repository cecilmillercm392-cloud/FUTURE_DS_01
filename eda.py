
import pandas as pd
from pathlib import Path

# 1. Load cleaned dataset
file_path = Path("data/processed/cleaned_superstore.csv")

df = pd.read_csv(file_path, parse_dates=["order_date", "ship_date"])

# 2. Dataset overview
print("DATASET OVERVIEW")
print("================")
print("Rows and columns:", df.shape)

# 3. Statistical summary
print("\nDESCRIPTIVE STATISTICS")
print("======================")
print(df.describe())

# 4. Total sales and profit
print("\nKEY BUSINESS METRICS")
print("====================")

print("Total Sales:", df["sales"].sum())
print("Total Profit:", df["profit"].sum())
print("Total Orders:", df["order_id"].nunique())
print("Total Customers:", df["customer_id"].nunique())
print("Total Products:", df["product_id"].nunique())

# 5. Average order value
average_order_value = (
    df.groupby("order_id")["sales"].sum().mean()
)

print("Average Order Value:", average_order_value)

# 6. Overall profit margin
profit_margin = (
    df["profit"].sum() / df["sales"].sum()
) * 100

print("Overall Profit Margin:", round(profit_margin, 2), "%")


# ==========================================
# 7. SALES AND PROFIT BY CATEGORY
# ==========================================

print("\nSALES AND PROFIT BY CATEGORY")
print("============================")

category_analysis = df.groupby("category").agg(
    total_sales=("sales", "sum"),
    total_profit=("profit", "sum"),
    total_quantity=("quantity", "sum")
).sort_values(by="total_sales", ascending=False)

print(category_analysis.round(2))

# ==========================================
# 8. PROFIT MARGIN BY CATEGORY
# ==========================================

category_analysis["profit_margin"] = (
    category_analysis["total_profit"] /
    category_analysis["total_sales"]
) * 100

print("\nCATEGORY PROFIT MARGINS")
print("=======================")

print(category_analysis[
    ["total_sales", "total_profit", "profit_margin"]
].round(2))

# ==========================================
# 9. SALES AND PROFIT BY SUB-CATEGORY
# ==========================================

print("\nSUB-CATEGORY PERFORMANCE")
print("=========================")

subcategory_analysis = df.groupby("sub-category").agg(
    total_sales=("sales", "sum"),
    total_profit=("profit", "sum"),
    total_quantity=("quantity", "sum")
)

print(
    subcategory_analysis
    .sort_values(by="total_profit", ascending=False)
    .round(2)
)

# ==========================================
# 10. TOP 5 AND BOTTOM 5 SUB-CATEGORIES
# ==========================================

print("\nTOP 5 PROFITABLE SUB-CATEGORIES")
print("================================")

print(
    subcategory_analysis
    .nlargest(5, "total_profit")
    .round(2)
)

print("\nBOTTOM 5 SUB-CATEGORIES BY PROFIT")
print("=================================")

print(
    subcategory_analysis
    .nsmallest(5, "total_profit")
    .round(2)
)

# ==========================================
# 11. REGIONAL PERFORMANCE ANALYSIS
# ==========================================

print("\nSALES AND PROFIT BY REGION")
print("==========================")

region_analysis = df.groupby("region").agg(
    total_sales=("sales", "sum"),
    total_profit=("profit", "sum"),
    total_quantity=("quantity", "sum"),
    total_orders=("order_id", "nunique")
)

region_analysis["profit_margin"] = (
    region_analysis["total_profit"] /
    region_analysis["total_sales"]
) * 100

print(
    region_analysis
    .sort_values(by="total_sales", ascending=False)
    .round(2)
)

# ==========================================
# 12. STATE PERFORMANCE
# ==========================================

print("\nTOP 10 STATES BY SALES")
print("======================")

state_analysis = df.groupby("state").agg(
    total_sales=("sales", "sum"),
    total_profit=("profit", "sum"),
    total_orders=("order_id", "nunique")
)

print(
    state_analysis
    .sort_values(by="total_sales", ascending=False)
    .head(10)
    .round(2)
)

# ==========================================
# 13. LOWEST PERFORMING STATES
# ==========================================

print("\nBOTTOM 10 STATES BY PROFIT")
print("==========================")

print(
    state_analysis
    .sort_values(by="total_profit", ascending=True)
    .head(10)
    .round(2)
)

# ==========================================
# 14. IDENTIFY LOSS-MAKING STATES
# ==========================================

print("\nLOSS-MAKING STATES")
print("==================")

loss_making_states = state_analysis[
    state_analysis["total_profit"] < 0
].sort_values(by="total_profit")

print(loss_making_states.round(2))


# ==========================================
# 15. CUSTOMER SEGMENT ANALYSIS
# ==========================================

print("\nSALES AND PROFIT BY CUSTOMER SEGMENT")
print("====================================")

segment_analysis = df.groupby("segment").agg(
    total_sales=("sales", "sum"),
    total_profit=("profit", "sum"),
    total_orders=("order_id", "nunique"),
    total_customers=("customer_id", "nunique"),
    total_quantity=("quantity", "sum")
)

segment_analysis["profit_margin"] = (
    segment_analysis["total_profit"] /
    segment_analysis["total_sales"]
) * 100

print(
    segment_analysis
    .sort_values(by="total_sales", ascending=False)
    .round(2)
)

# ==========================================
# 16. TOP 10 CUSTOMERS BY SALES
# ==========================================

print("\nTOP 10 CUSTOMERS BY SALES")
print("=========================")

customer_analysis = df.groupby(
    ["customer_id", "customer_name"]
).agg(
    total_sales=("sales", "sum"),
    total_profit=("profit", "sum"),
    total_orders=("order_id", "nunique")
)

print(
    customer_analysis
    .sort_values(by="total_sales", ascending=False)
    .head(10)
    .round(2)
)

# ==========================================
# 17. CUSTOMER ORDER FREQUENCY
# ==========================================

print("\nCUSTOMER ORDER FREQUENCY")
print("========================")

customer_frequency = df.groupby("customer_id").agg(
    total_orders=("order_id", "nunique"),
    total_sales=("sales", "sum")
)

print(customer_frequency.describe().round(2))

# ==========================================
# 18. REPEAT CUSTOMER ANALYSIS
# ==========================================

repeat_customers = (
    customer_frequency["total_orders"] > 1
).sum()

total_customers = df["customer_id"].nunique()

repeat_percentage = (
    repeat_customers / total_customers
) * 100

print("\nREPEAT CUSTOMER METRICS")
print("=======================")

print("Total Customers:", total_customers)
print("Repeat Customers:", repeat_customers)
print("Repeat Customer Percentage:", round(repeat_percentage, 2), "%")


# ==========================================
# 19. YEARLY SALES AND PROFIT ANALYSIS
# ==========================================

print("\nYEARLY SALES AND PROFIT")
print("=======================")

df["year"] = df["order_date"].dt.year

yearly_analysis = df.groupby("year").agg(
    total_sales=("sales", "sum"),
    total_profit=("profit", "sum"),
    total_orders=("order_id", "nunique")
)

print(yearly_analysis.round(2))

# ==========================================
# 20. MONTHLY SALES AND PROFIT ANALYSIS
# ==========================================

print("\nMONTHLY SALES AND PROFIT")
print("========================")

df["month"] = df["order_date"].dt.month

monthly_analysis = df.groupby("month").agg(
    total_sales=("sales", "sum"),
    total_profit=("profit", "sum"),
    total_orders=("order_id", "nunique")
)

print(monthly_analysis.round(2))

# ==========================================
# 21. MONTHLY TRENDS ACROSS YEARS
# ==========================================

print("\nMONTHLY SALES TRENDS BY YEAR")
print("============================")

df["year_month"] = df["order_date"].dt.to_period("M")

monthly_trends = df.groupby("year_month").agg(
    total_sales=("sales", "sum"),
    total_profit=("profit", "sum"),
    total_orders=("order_id", "nunique")
)

print(monthly_trends.round(2))

# ==========================================
# 22. BEST AND WORST SALES MONTHS
# ==========================================

print("\nTOP 5 MONTHS BY SALES")
print("=====================")

print(
    monthly_trends
    .nlargest(5, "total_sales")
    .round(2)
)

print("\nBOTTOM 5 MONTHS BY SALES")
print("=======================")

print(
    monthly_trends
    .nsmallest(5, "total_sales")
    .round(2)
)

# ==========================================
# 23. BEST YEAR
# ==========================================

best_year = yearly_analysis["total_sales"].idxmax()

print("\nBEST PERFORMING YEAR:", best_year)

# ==========================================
# 24. BEST MONTH BY TOTAL SALES
# ==========================================

best_month = monthly_analysis["total_sales"].idxmax()

print("BEST SALES MONTH:", best_month)



import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# 25. CREATE VISUALIZATION FOLDER
# ==========================================

visual_folder = Path("visualizations")
visual_folder.mkdir(exist_ok=True)

# ==========================================
# 26. MONTHLY SALES TREND
# ==========================================

plt.figure(figsize=(14, 6))

plt.plot(
    monthly_trends.index.astype(str),
    monthly_trends["total_sales"],
    marker="o"
)

plt.title("Monthly Sales Trend (2014–2017)")
plt.xlabel("Month")
plt.ylabel("Total Sales ($)")
plt.xticks(rotation=90)
plt.grid(True)

plt.tight_layout()
plt.savefig(visual_folder / "monthly_sales_trend.png")
plt.show()

# ==========================================
# 27. SALES BY CATEGORY
# ==========================================

plt.figure(figsize=(9, 5))

category_analysis["total_sales"].plot(
    kind="bar"
)

plt.title("Total Sales by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Sales ($)")
plt.xticks(rotation=0)
plt.grid(axis="y")

plt.tight_layout()
plt.savefig(visual_folder / "sales_by_category.png")
plt.show()

# ==========================================
# 28. PROFIT BY SUB-CATEGORY
# ==========================================

profit_data = subcategory_analysis.sort_values(
    by="total_profit"
)

plt.figure(figsize=(11, 8))

profit_data["total_profit"].plot(
    kind="barh"
)

plt.title("Profit by Product Sub-Category")
plt.xlabel("Total Profit ($)")
plt.ylabel("Sub-Category")
plt.axvline(x=0, linestyle="--")
plt.grid(axis="x")

plt.tight_layout()
plt.savefig(visual_folder / "profit_by_subcategory.png")
plt.show()

print("\nVISUALIZATIONS CREATED SUCCESSFULLY!")

