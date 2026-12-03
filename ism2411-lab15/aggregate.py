import os
import matplotlib.pyplot as plt
import pandas as pd

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("clean_sales.csv")
region_rev = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values(by="revenue", ascending=False)
)

plt.figure(figsize=(8, 5))
plt.bar(region_rev["region"], region_rev["revenue"], color="#2b5c8f")

plt.title("Total Revenue by Region", fontsize=14, pad=12)
plt.xlabel("Region", fontsize=11)
plt.ylabel("Total Revenue ($)", fontsize=11)
plt.tight_layout()

plt.savefig("charts/q1_revenue_by_region.png", dpi=300)
plt.show()

top_region = region_rev.iloc[0]["region"]
top_amount = region_rev.iloc[0]["revenue"]
print(f"Top Region: {top_region} | Total Revenue: ${top_amount:,.2f}")

# --- Exericse 1 ---

import os
import matplotlib.pyplot as plt
import pandas as pd

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly_rev = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(9, 5))
plt.plot(
    monthly_rev["month"],
    monthly_rev["revenue"],
    marker="o",
    color="#1f77b4",
    linewidth=2,
)

plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend", fontsize=14, pad=12)
plt.xlabel("Month", fontsize=11)
plt.ylabel("Total Revenue ($)", fontsize=11)
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig("charts/q2_monthly_trend.png", dpi=300)
plt.show()

peak_row = monthly_rev.loc[monthly_rev["revenue"].idxmax()]
peak_month = int(peak_row["month"])
peak_rev = peak_row["revenue"]
avg_rev = monthly_rev["revenue"].mean()
pct_above_avg = ((peak_rev - avg_rev) / avg_rev) * 100

print(f"Peak Month: {peak_month} | Percentage Above Average: {pct_above_avg:.2f}%")

# --- Exercise 2 ---

import os
import matplotlib.pyplot as plt

os.makedirs('charts', exist_ok=True)

mean_rev = df['revenue'].mean()
median_rev = df['revenue'].median()

print(f"Mean Order Size: ${mean_rev:,.2f}")
print(f"Median Order Size: ${median_rev:,.2f}")

plt.figure(figsize=(10, 6))
plt.hist(df['revenue'], bins=20, color='steelblue', edgecolor='black', alpha=0.8)

plt.axvline(mean_rev, color='red', linestyle='--', linewidth=1.5, label=f'Mean (${mean_rev:,.2f})')
plt.axvline(median_rev, color='green', linestyle='-', linewidth=1.5, label=f'Median (${median_rev:,.2f})')

plt.title('Order Size Distribution', fontsize=14, fontweight='bold')
plt.xlabel('Revenue ($)', fontsize=12)
plt.ylabel('Frequency (Number of Orders)', fontsize=12)
plt.legend()
plt.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('charts/q3_order_distribution.png', dpi=300)
plt.show()

"""
The distribution of order sizes is right-skewed, indicating that while most orders are
 of smaller amounts, there are a few significantly larger orders that increase the mean.
The mean is higher than the median, which is typical in skewed distributions. 
This suggests that the business may have a few high-value customers or large orders that 
are impacting overall revenue.
"""

# --- Exercise 3 ---

"""
Which Product Category Generates the Most Revenue?
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("clean_sales.csv")

category_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

plt.bar(category_revenue.index, category_revenue.values)

plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")

plt.xticks(rotation=35, ha="right")
plt.tight_layout()

plt.savefig("charts/q4_custom.png", dpi=300)
plt.show()

print("Highest Revenue Category:",
      category_revenue.idxmax())

print("Highest Revenue:",
      f"${category_revenue.max():,.2f}")

print("Lowest Revenue Category:",
      category_revenue.idxmin())

print("Lowest Revenue:",
      f"${category_revenue.min():,.2f}")

# --- Exercise 4 ---
