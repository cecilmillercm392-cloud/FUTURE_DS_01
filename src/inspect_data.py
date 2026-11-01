
import pandas as pd
from pathlib import Path

# 1. Locate the raw dataset
data_folder = Path("data/raw")

files = list(data_folder.glob("*.csv")) + list(data_folder.glob("*.xlsx"))

if len(files) == 0:
    raise FileNotFoundError(
        "No CSV or Excel dataset found inside data/raw"
    )

if len(files) > 1:
    raise ValueError(
        "More than one dataset found. Keep only the original dataset in data/raw."
    )

file_path = files[0]

# 2. Load the dataset
if file_path.suffix.lower() == ".csv":
    df = pd.read_csv(file_path, encoding="cp1252")
else:
    df = pd.read_excel(file_path)

# 3. Display basic information
print("\n========== DATASET OVERVIEW ==========")

print("\nFirst five records:")
print(df.head())

print("\nDataset dimensions:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

# 4. Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# 5. Check duplicates
print("\nDuplicate rows:", df.duplicated().sum())

if "Row ID" in df.columns:
    print("Duplicate Row IDs:", df["Row ID"].duplicated().sum())

# 6. Check unique business entities
for column in ["Order ID", "Customer ID", "Product ID"]:
    if column in df.columns:
        print(f"Unique {column}: {df[column].nunique()}")

# 7. Basic financial summary
print("\n========== FINANCIAL SUMMARY ==========")
print(df[["Sales", "Profit", "Quantity", "Discount"]].describe())

print("\n========== INSPECTION COMPLETE ==========")


# 8. Validate dates and numerical values

print("\n========== DATA VALIDATION ==========")

# Convert dates into proper datetime format
df["Order Date"] = pd.to_datetime(
    df["Order Date"], errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], errors="coerce"
)

# Check invalid dates
print("\nInvalid Order Dates:",
      df["Order Date"].isnull().sum())

print("Invalid Ship Dates:",
      df["Ship Date"].isnull().sum())

# Check date range
print("\nOrder Date Range:")
print("Earliest:", df["Order Date"].min())
print("Latest:", df["Order Date"].max())

# Numerical validation
print("\nNumerical ranges:")

for column in ["Sales", "Profit", "Quantity", "Discount"]:
    print(f"\n{column}")
    print("Minimum:", df[column].min())
    print("Maximum:", df[column].max())

# Check unusual values
print("\nNegative Sales:", (df["Sales"] < 0).sum())
print("Negative Quantity:", (df["Quantity"] < 0).sum())
print("Negative Discounts:", (df["Discount"] < 0).sum())
print("Discounts above 100%:", (df["Discount"] > 1).sum())

# Check shipping dates
print("\nShipping before ordering:",
      (df["Ship Date"] < df["Order Date"]).sum())

print("\n========== VALIDATION COMPLETE ==========")
