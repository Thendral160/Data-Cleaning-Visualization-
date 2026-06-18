"""
Script to generate raw_sales_data.csv with realistic data quality issues.
Run this once to create the dataset.
"""

import pandas as pd
import numpy as np
import random

np.random.seed(42)
random.seed(42)

n = 300

cities = ["Chennai", "Mumbai", "Delhi", "Bangalore", "Hyderabad", "Pune", "Kolkata"]
categories = ["Electronics", "Clothing", "Furniture", "Groceries", "Books"]
payment_modes = ["Cash", "Card", "UPI", "Net Banking"]

data = {
    "order_id":    list(range(1001, 1001 + n)),
    "customer_name": [f"Customer_{i}" for i in range(n)],
    "age":         np.random.randint(18, 65, n).astype(float),
    "city":        [random.choice(cities) for _ in range(n)],
    "category":    [random.choice(categories) for _ in range(n)],
    "quantity":    np.random.randint(1, 10, n).astype(float),
    "unit_price":  np.round(np.random.uniform(50, 5000, n), 2),
    "discount_pct":np.round(np.random.uniform(0, 30, n), 1),
    "payment_mode":[random.choice(payment_modes) for _ in range(n)],
    "order_date":  pd.date_range("2024-01-01", periods=n, freq="1D").strftime("%Y-%m-%d").tolist(),
}

df = pd.DataFrame(data)
df["total_price"] = np.round(df["unit_price"] * df["quantity"] * (1 - df["discount_pct"] / 100), 2)

# Introduce missing values
for col in ["age", "city", "quantity", "discount_pct"]:
    idx = np.random.choice(df.index, size=15, replace=False)
    df.loc[idx, col] = np.nan

# Introduce duplicates
dup_idx = np.random.choice(df.index, size=10, replace=False)
df = pd.concat([df, df.loc[dup_idx]], ignore_index=True)

# Introduce outliers
df.loc[5,  "unit_price"] = 99999
df.loc[15, "age"]        = 150
df.loc[25, "quantity"]   = -5
df.loc[35, "total_price"]= -800

# Inconsistent categories
df.loc[10, "category"] = "electronics"
df.loc[20, "category"] = "CLOTHING"
df.loc[30, "payment_mode"] = "cash"

df.to_csv("data/raw_sales_data.csv", index=False)
print(f"Dataset created: {len(df)} rows, {len(df.columns)} columns")
print(df.head())
