"""
data_cleaning.py
----------------
Step-by-step data cleaning pipeline for raw_sales_data.csv.
Handles: missing values, duplicates, outliers, inconsistent formatting.
"""

import pandas as pd
import numpy as np

# ── 1. Load ──────────────────────────────────────────────────────────────────
df = pd.read_csv("data/raw_sales_data.csv")
print("=" * 55)
print("STEP 1 – Raw Data Overview")
print("=" * 55)
print(f"Shape      : {df.shape}")
print(f"Columns    : {list(df.columns)}")
print(f"\nMissing values:\n{df.isnull().sum()}")
print(f"\nDuplicates : {df.duplicated().sum()}")
print(f"\nData types:\n{df.dtypes}")

# ── 2. Fix inconsistent text values ──────────────────────────────────────────
print("\n" + "=" * 55)
print("STEP 2 – Fix Inconsistent Text")
print("=" * 55)
before_cat = df["category"].unique()
df["category"]     = df["category"].str.strip().str.title()
df["payment_mode"] = df["payment_mode"].str.strip().str.title()
df["city"]         = df["city"].str.strip().str.title()
print(f"Category unique before : {before_cat}")
print(f"Category unique after  : {df['category'].unique()}")

# ── 3. Remove duplicates ─────────────────────────────────────────────────────
print("\n" + "=" * 55)
print("STEP 3 – Remove Duplicates")
print("=" * 55)
dup_count = df.duplicated().sum()
df.drop_duplicates(inplace=True)
df.reset_index(drop=True, inplace=True)
print(f"Duplicates removed : {dup_count} | Remaining rows : {len(df)}")

# ── 4. Handle missing values ─────────────────────────────────────────────────
print("\n" + "=" * 55)
print("STEP 4 – Handle Missing Values")
print("=" * 55)
df["age"]          = df["age"].fillna(df["age"].median())
df["quantity"]     = df["quantity"].fillna(df["quantity"].median())
df["discount_pct"] = df["discount_pct"].fillna(0.0)
df["city"]         = df["city"].fillna("Unknown")
print("Missing values after fix:")
print(df.isnull().sum())

# ── 5. Remove / fix outliers ─────────────────────────────────────────────────
print("\n" + "=" * 55)
print("STEP 5 – Handle Outliers")
print("=" * 55)

# Age: valid range 18–90
out_age = df[(df["age"] < 18) | (df["age"] > 90)]
print(f"Age outliers found    : {len(out_age)}")
df = df[(df["age"] >= 18) & (df["age"] <= 90)]

# Quantity: must be positive
out_qty = df[df["quantity"] <= 0]
print(f"Quantity outliers     : {len(out_qty)}")
df = df[df["quantity"] > 0]

# unit_price: IQR method
Q1 = df["unit_price"].quantile(0.25)
Q3 = df["unit_price"].quantile(0.75)
IQR = Q3 - Q1
lower, upper = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR
out_price = df[(df["unit_price"] < lower) | (df["unit_price"] > upper)]
print(f"Unit price outliers   : {len(out_price)} (IQR bounds [{lower:.0f}, {upper:.0f}])")
df = df[(df["unit_price"] >= lower) & (df["unit_price"] <= upper)]

# total_price: must be positive
df = df[df["total_price"] > 0]

df.reset_index(drop=True, inplace=True)
print(f"Clean dataset shape   : {df.shape}")

# ── 6. Feature engineering ───────────────────────────────────────────────────
print("\n" + "=" * 55)
print("STEP 6 – Feature Engineering")
print("=" * 55)
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"]      = df["order_date"].dt.month_name()
df["month_num"]  = df["order_date"].dt.month
df["age_group"]  = pd.cut(df["age"],
                           bins=[18, 30, 45, 60, 90],
                           labels=["18-30", "31-45", "46-60", "60+"])
# Recalculate total_price to ensure consistency
df["total_price"] = round(df["unit_price"] * df["quantity"] * (1 - df["discount_pct"] / 100), 2)
print("New columns added: month, month_num, age_group")
print(df[["order_date", "month", "age_group", "total_price"]].head())

# ── 7. Save cleaned data ─────────────────────────────────────────────────────
df.to_csv("data/cleaned_sales_data.csv", index=False)
print("\n✅ Cleaned data saved → data/cleaned_sales_data.csv")
print(f"Final shape: {df.shape}")
