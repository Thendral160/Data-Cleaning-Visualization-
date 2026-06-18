"""
visualization.py
----------------
Generates a full visual report from the cleaned sales dataset.
All charts saved to the outputs/ folder.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

# ── Setup ─────────────────────────────────────────────────────────────────────
df = pd.read_csv("data/cleaned_sales_data.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

PALETTE = "Set2"
sns.set_theme(style="whitegrid", palette=PALETTE)
plt.rcParams.update({"font.size": 11, "axes.titlesize": 13, "axes.titleweight": "bold"})

# ── 1. Dashboard (6-panel summary) ────────────────────────────────────────────
fig = plt.figure(figsize=(18, 12))
fig.suptitle("Sales Data – Cleaning & Visualization Dashboard", fontsize=17, fontweight="bold", y=1.01)
gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.45, wspace=0.35)

# 1a – Sales by Category (bar)
ax1 = fig.add_subplot(gs[0, 0])
cat_sales = df.groupby("category")["total_price"].sum().sort_values(ascending=False)
ax1.bar(cat_sales.index, cat_sales.values / 1000, color=sns.color_palette(PALETTE, len(cat_sales)))
ax1.set_title("Total Sales by Category")
ax1.set_ylabel("Sales (₹ thousands)")
ax1.set_xlabel("")
ax1.tick_params(axis="x", rotation=20)

# 1b – Sales by City (horizontal bar)
ax2 = fig.add_subplot(gs[0, 1])
city_sales = df.groupby("city")["total_price"].sum().sort_values()
ax2.barh(city_sales.index, city_sales.values / 1000, color=sns.color_palette(PALETTE, len(city_sales)))
ax2.set_title("Total Sales by City")
ax2.set_xlabel("Sales (₹ thousands)")

# 1c – Payment Mode (pie)
ax3 = fig.add_subplot(gs[0, 2])
pay = df["payment_mode"].value_counts()
ax3.pie(pay.values, labels=pay.index, autopct="%1.1f%%",
        colors=sns.color_palette(PALETTE, len(pay)), startangle=140)
ax3.set_title("Payment Mode Distribution")

# 1d – Monthly Revenue trend
ax4 = fig.add_subplot(gs[1, 0])
monthly = df.groupby("month_num")["total_price"].sum().reset_index()
ax4.plot(monthly["month_num"], monthly["total_price"] / 1000, marker="o", color="#2e86ab", linewidth=2)
ax4.fill_between(monthly["month_num"], monthly["total_price"] / 1000, alpha=0.15, color="#2e86ab")
ax4.set_title("Monthly Revenue Trend")
ax4.set_xlabel("Month")
ax4.set_ylabel("Revenue (₹ thousands)")

# 1e – Age group vs Total price (box)
ax5 = fig.add_subplot(gs[1, 1])
df["age_group"] = pd.Categorical(df["age_group"], categories=["18-30", "31-45", "46-60", "60+"], ordered=True)
df_sorted = df.sort_values("age_group")
sns.boxplot(data=df_sorted, x="age_group", y="total_price", ax=ax5, palette=PALETTE)
ax5.set_title("Order Value by Age Group")
ax5.set_xlabel("Age Group")
ax5.set_ylabel("Order Value (₹)")

# 1f – Category count (countplot)
ax6 = fig.add_subplot(gs[1, 2])
order_counts = df["category"].value_counts()
ax6.bar(order_counts.index, order_counts.values, color=sns.color_palette(PALETTE, len(order_counts)))
ax6.set_title("Number of Orders by Category")
ax6.set_ylabel("Count")
ax6.tick_params(axis="x", rotation=20)

plt.savefig("outputs/01_dashboard.png", dpi=150, bbox_inches="tight")
plt.close()
print("✅ Saved outputs/01_dashboard.png")

# ── 2. Correlation Heatmap ────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(8, 6))
num_cols = ["age", "quantity", "unit_price", "discount_pct", "total_price"]
corr = df[num_cols].corr()
mask = pd.DataFrame(False, index=corr.index, columns=corr.columns)
for i in range(len(corr)):
    mask.iloc[i, i] = True
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", ax=ax,
            linewidths=0.5, square=True, vmin=-1, vmax=1)
ax.set_title("Correlation Heatmap – Numerical Features", pad=15)
plt.tight_layout()
plt.savefig("outputs/02_correlation_heatmap.png", dpi=150, bbox_inches="tight")
plt.close()
print("✅ Saved outputs/02_correlation_heatmap.png")

# ── 3. Outlier Detection (Before vs After) ────────────────────────────────────
raw = pd.read_csv("data/raw_sales_data.csv")
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle("Outlier Detection – Unit Price (Before vs After Cleaning)", fontsize=14, fontweight="bold")

for ax, data, title, color in zip(
    axes,
    [raw["unit_price"], df["unit_price"]],
    ["Raw Data (with outliers)", "Cleaned Data (outliers removed)"],
    ["#e74c3c", "#27ae60"]
):
    ax.boxplot(data.dropna(), patch_artist=True,
               boxprops=dict(facecolor=color, alpha=0.5),
               medianprops=dict(color="black", linewidth=2))
    ax.set_title(title)
    ax.set_ylabel("Unit Price (₹)")

plt.tight_layout()
plt.savefig("outputs/03_outlier_detection.png", dpi=150, bbox_inches="tight")
plt.close()
print("✅ Saved outputs/03_outlier_detection.png")

# ── 4. Distribution Plots ─────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(15, 5))
fig.suptitle("Distribution of Key Numerical Features", fontsize=14, fontweight="bold")

for ax, col, color in zip(axes,
                           ["age", "unit_price", "total_price"],
                           ["#3498db", "#e67e22", "#9b59b6"]):
    sns.histplot(df[col], kde=True, ax=ax, color=color, bins=25)
    ax.set_title(f"Distribution of {col.replace('_', ' ').title()}")
    ax.set_xlabel("")

plt.tight_layout()
plt.savefig("outputs/04_distributions.png", dpi=150, bbox_inches="tight")
plt.close()
print("✅ Saved outputs/04_distributions.png")

# ── 5. Missing Value Summary (visual) ─────────────────────────────────────────
fig, ax = plt.subplots(figsize=(9, 5))
missing = raw.isnull().sum().sort_values(ascending=False)
missing = missing[missing > 0]
bars = ax.bar(missing.index, missing.values, color=["#e74c3c" if v > 10 else "#f39c12" for v in missing.values])
ax.set_title("Missing Values per Column – Raw Dataset", fontsize=14, fontweight="bold")
ax.set_ylabel("Missing Count")
for bar, val in zip(bars, missing.values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.2,
            str(val), ha="center", fontweight="bold")
plt.tight_layout()
plt.savefig("outputs/05_missing_values.png", dpi=150, bbox_inches="tight")
plt.close()
print("✅ Saved outputs/05_missing_values.png")

print("\n🎉 All visualizations saved to outputs/ folder!")
