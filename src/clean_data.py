
import pandas as pd
from pathlib import Path

# ==========================================
# 1. DEFINE FILE LOCATIONS
# ==========================================

raw_file = Path("data/raw/Sample - Superstore.csv")
processed_folder = Path("data/processed")

# Create processed folder if it doesn't exist
processed_folder.mkdir(parents=True, exist_ok=True)

# ==========================================
# 2. LOAD ORIGINAL DATASET
# ==========================================

if not raw_file.exists():
    raise FileNotFoundError(
        f"Dataset not found: {raw_file.resolve()}"
    )

df = pd.read_csv(raw_file, encoding="cp1252")

print("Original dataset loaded successfully!")
print("Original dataset shape:", df.shape)

# ==========================================
# 3. INSPECT DATASET
# ==========================================

print("\nFirst five records:")
print(df.head())

print("\nColumn names:")
print(df.columns.tolist())

print("\nDataset information:")
df.info()

# ==========================================
# 4. CLEAN COLUMN NAMES
# ==========================================

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# ==========================================
# 5. REMOVE DUPLICATES
# ==========================================

duplicates = df.duplicated().sum()

print("\nDuplicate records found:", duplicates)

df = df.drop_duplicates()

# ==========================================
# 6. HANDLE MISSING VALUES
# ==========================================

print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Remove rows with missing values
df = df.dropna()

# ==========================================
# 7. CONVERT DATE COLUMNS
# ==========================================

date_columns = ["order_date", "ship_date"]

for column in date_columns:
    if column in df.columns:
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )

# Remove rows with invalid dates
for column in date_columns:
    if column in df.columns:
        df = df.dropna(subset=[column])

# ==========================================
# 8. CHECK DATA TYPES
# ==========================================

print("\nData types after cleaning:")
print(df.dtypes)

# ==========================================
# 9. SAVE CLEANED DATASET
# ==========================================

output_file = processed_folder / "cleaned_superstore.csv"

df.to_csv(output_file, index=False)

# ==========================================
# 10. FINAL SUMMARY
# ==========================================

print("\n================================")
print("DATA CLEANING COMPLETED!")
print("================================")

print("Original records:", duplicates + len(df))
print("Cleaned dataset shape:", df.shape)
print("Remaining duplicates:", df.duplicated().sum())
print("Remaining missing values:", df.isnull().sum().sum())
print("Cleaned file saved to:", output_file.resolve())
