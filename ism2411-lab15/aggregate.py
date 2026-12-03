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