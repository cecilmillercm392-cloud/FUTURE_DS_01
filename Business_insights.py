
import pandas as pd
from pathlib import Path

# 1. Define the dataset location
data_file = Path("data/processed/cleaned_superstore.csv")

# 2. Load the cleaned dataset
df = pd.read_csv(data_file)

# 3. Display basic information
print("BUSINESS INSIGHTS ANALYSIS")
print("==========================")

print("Dataset shape:", df.shape)

print("\nAvailable columns:")
print(df.columns.tolist())

print("\nFirst five records:")
print(df.head())


# ==========================================
# 2. PRODUCT PROFITABILITY ANALYSIS
# ==========================================

# Group products by sub-category
product_profit = df.groupby("sub-category").agg(
    total_sales=("sales", "sum"),
    total_profit=("profit", "sum"),
    total_quantity=("quantity", "sum")
)

# Calculate profit margin
product_profit["profit_margin"] = (
    product_profit["total_profit"] /
    product_profit["total_sales"]
) * 100

# Sort products by profitability
product_profit = product_profit.sort_values(
    by="total_profit",
    ascending=False
)

print("\nPRODUCT PROFITABILITY ANALYSIS")
print("==============================")

print("\nMost profitable sub-categories:")
print(product_profit.head(5).round(2))

print("\nLeast profitable sub-categories:")
print(product_profit.tail(5).round(2))


# ==========================================
# 3. REGIONAL PERFORMANCE ANALYSIS
# ==========================================

regional_performance = df.groupby("region").agg(
    total_sales=("sales", "sum"),
    total_profit=("profit", "sum"),
    total_orders=("order_id", "nunique"),
    total_quantity=("quantity", "sum")
)

# Calculate regional profit margins
regional_performance["profit_margin"] = (
    regional_performance["total_profit"] /
    regional_performance["total_sales"]
) * 100

# Rank regions by total profit
regional_performance = regional_performance.sort_values(
    by="total_profit",
    ascending=False
)

print("\nREGIONAL PERFORMANCE ANALYSIS")
print("==============================")

print(regional_performance.round(2))

print("\nBest performing region:")
print(regional_performance.head(1).round(2))

print("\nLowest performing region by profit:")
print(regional_performance.tail(1).round(2))


# ==========================================
# 4. CUSTOMER SEGMENT ANALYSIS
# ==========================================

segment_performance = df.groupby("segment").agg(
    total_sales=("sales", "sum"),
    total_profit=("profit", "sum"),
    total_orders=("order_id", "nunique"),
    total_customers=("customer_id", "nunique"),
    total_quantity=("quantity", "sum")
)

# Calculate profit margins
segment_performance["profit_margin"] = (
    segment_performance["total_profit"] /
    segment_performance["total_sales"]
) * 100

# Rank segments by total sales
segment_performance = segment_performance.sort_values(
    by="total_sales",
    ascending=False
)

print("\nCUSTOMER SEGMENT ANALYSIS")
print("=========================")

print(segment_performance.round(2))

print("\nHighest revenue-generating segment:")
print(segment_performance.head(1).round(2))

print("\nHighest profit-margin segment:")
print(
    segment_performance.loc[
        [segment_performance["profit_margin"].idxmax()]
    ].round(2)
)

# ==========================================
# 5. MONTHLY SALES TREND ANALYSIS
# ==========================================

# Extract year and month from order_date
df["order_date"] = pd.to_datetime(df["order_date"])

df["year_month"] = df["order_date"].dt.to_period("M")

# Group transactions by month
monthly_performance = df.groupby("year_month").agg(
    total_sales=("sales", "sum"),
    total_profit=("profit", "sum"),
    total_orders=("order_id", "nunique")
)

# Sort months chronologically
monthly_performance = monthly_performance.sort_index()

print("\nMONTHLY SALES TREND ANALYSIS")
print("============================")

print("\nFirst 10 months:")
print(monthly_performance.head(10).round(2))

print("\nTop 5 months by sales:")
print(
    monthly_performance.nlargest(5, "total_sales").round(2)
)

print("\nLowest 5 months by sales:")
print(
    monthly_performance.nsmallest(5, "total_sales").round(2)
)

# ==========================================
# 6. OVERALL BUSINESS PERFORMANCE SUMMARY
# ==========================================

# Overall business metrics
total_sales = df["sales"].sum()
total_profit = df["profit"].sum()
total_orders = df["order_id"].nunique()
total_customers = df["customer_id"].nunique()

overall_profit_margin = (total_profit / total_sales) * 100

# Identify key performers
best_product = product_profit["total_profit"].idxmax()
worst_product = product_profit["total_profit"].idxmin()

best_region = regional_performance["total_profit"].idxmax()
worst_region = regional_performance["profit_margin"].idxmin()

best_segment_sales = segment_performance["total_sales"].idxmax()
best_segment_margin = segment_performance["profit_margin"].idxmax()

best_sales_month = monthly_performance["total_sales"].idxmax()
worst_sales_month = monthly_performance["total_sales"].idxmin()

print("\nOVERALL BUSINESS PERFORMANCE SUMMARY")
print("====================================")

print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Total Customers: {total_customers:,}")
print(f"Overall Profit Margin: {overall_profit_margin:.2f}%")

print("\nKEY BUSINESS PERFORMERS")
print("-----------------------")

print(f"Most Profitable Product: {best_product}")
print(f"Least Profitable Product: {worst_product}")

print(f"Best Region by Profit: {best_region}")
print(f"Lowest Region by Profit Margin: {worst_region}")

print(f"Highest Sales Customer Segment: {best_segment_sales}")
print(f"Highest Margin Customer Segment: {best_segment_margin}")

print(f"Highest Sales Month: {best_sales_month}")
print(f"Lowest Sales Month: {worst_sales_month}")


# ==========================================
# 7. EXPORT BUSINESS INSIGHTS
# ==========================================

# Create output directory
output_folder = Path("data/business_insights")
output_folder.mkdir(parents=True, exist_ok=True)

# Export analysis results
product_profit.to_csv(
    output_folder / "product_profitability.csv"
)

regional_performance.to_csv(
    output_folder / "regional_performance.csv"
)

segment_performance.to_csv(
    output_folder / "customer_segment_performance.csv"
)

monthly_performance.to_csv(
    output_folder / "monthly_sales_performance.csv"
)

print("\nBUSINESS INSIGHTS EXPORT")
print("========================")
print("All analysis results exported successfully!")
print("Output folder:", output_folder)

