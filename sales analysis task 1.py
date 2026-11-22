
# ============================================================
# TASK 1: PREMIUM PROFESSIONAL SALES ANALYTICS DASHBOARD
# ============================================================

print("=" * 65)
print("PREMIUM PROFESSIONAL SALES ANALYTICS DASHBOARD")
print("=" * 65)

# PHASE 1: IMPORT LIBRARIES

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from matplotlib.patches import FancyBboxPatch

# PHASE 2: PROFESSIONAL COLOR THEME

BG = "#080F1E"
PANEL = "#111D30"
CARD = "#162740"
WHITE = "#F8FAFC"
MUTED = "#A5B4C8"
BLUE = "#5488FF"
CYAN = "#20D1C5"
PURPLE = "#A78BFA"
ORANGE = "#FFAD66"
GRID = "#293B55"
BORDER = "#304563"

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["figure.facecolor"] = BG
plt.rcParams["savefig.facecolor"] = BG

print("Dashboard theme initialized!")

# PHASE 3: LOAD DATASET

df = pd.read_csv("Sales_Data_Analysis.csv")

required_columns = [
    "Order Date", "Sales", "Order ID",
    "Product Name", "Category", "Region"
]

missing = [c for c in required_columns if c not in df.columns]

if missing:
    raise ValueError(f"Missing columns: {missing}")

print("\nDataset Preview:")
print(df.head())

print("\nDataset Shape:", df.shape)

# PHASE 4: DATA CLEANING

df = df.drop_duplicates().copy()

df["Order Date"] = pd.to_datetime(
    df["Order Date"], errors="coerce"
)

df["Sales"] = pd.to_numeric(
    df["Sales"], errors="coerce"
)

df = df.dropna(
    subset=["Order Date", "Sales", "Order ID"]
).copy()

for col in ["Product Name", "Category", "Region"]:
    df[col] = df[col].fillna("Unknown").astype(str)

if df.empty:
    raise ValueError("No valid data available!")

print("\nData Cleaning Completed!")

# PHASE 5: KPI CALCULATIONS

total_sales = df["Sales"].sum()
total_orders = df["Order ID"].nunique()
total_products = df["Product Name"].nunique()
average_sales = df["Sales"].mean()

print("\nSALES SUMMARY")
print("Total Sales:", round(total_sales, 2))
print("Total Orders:", total_orders)
print("Total Products:", total_products)
print("Average Sales:", round(average_sales, 2))

# PHASE 6: PREPARE CHART DATA

df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum().sort_index()

category_sales = df.groupby("Category")["Sales"].sum().sort_values()

region_sales = df.groupby("Region")["Sales"].sum().sort_values()

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .nlargest(10)
    .sort_values()
)

# PHASE 7: CREATE PREMIUM DASHBOARD

fig = plt.figure(figsize=(20, 13), facecolor=BG)

# PHASE 8: PREMIUM HEADER AND KPI CARDS

fig.text(
    0.5, 0.955,
    "SALES ANALYTICS DASHBOARD",
    ha="center", va="center",
    fontsize=29, fontweight="bold",
    color=WHITE
)

fig.text(
    0.5, 0.916,
    "BUSINESS INTELLIGENCE  |  PERFORMANCE MONITORING  |  DATA INSIGHTS",
    ha="center", va="center",
    fontsize=10, fontweight="bold",
    color=CYAN
)

fig.text(
    0.5, 0.875,
    f"REPORTING PERIOD: {df['Order Date'].min():%b %Y} - {df['Order Date'].max():%b %Y}",
    ha="center", va="center",
    fontsize=9, color=MUTED
)

kpis = [
    ("TOTAL SALES", f"{total_sales:,.2f}", CYAN, "Overall revenue"),
    ("TOTAL ORDERS", f"{total_orders:,}", BLUE, "Unique orders"),
    ("TOTAL PRODUCTS", f"{total_products:,}", PURPLE, "Unique products"),
    ("AVERAGE SALES", f"{average_sales:,.2f}", ORANGE, "Average per record")
]

positions = [
    [0.055, 0.755, 0.205, 0.095],
    [0.295, 0.755, 0.205, 0.095],
    [0.535, 0.755, 0.205, 0.095],
    [0.775, 0.755, 0.205, 0.095]
]

for (label, value, color, description), pos in zip(kpis, positions):

    ax = fig.add_axes(pos)
    ax.set_facecolor(CARD)
    ax.set_xticks([])
    ax.set_yticks([])

    for spine in ax.spines.values():
        spine.set_color(BORDER)
        spine.set_linewidth(1.2)

    ax.text(
        0.07, 0.77, label,
        transform=ax.transAxes,
        color=MUTED,
        fontsize=9,
        fontweight="bold"
    )

    ax.text(
        0.07, 0.39, value,
        transform=ax.transAxes,
        color=color,
        fontsize=17 if len(value) < 12 else 13,
        fontweight="bold"
    )

    ax.text(
        0.07, 0.12, description,
        transform=ax.transAxes,
        color=MUTED,
        fontsize=8
    )

# PHASE 9: CHART POSITIONS

ax1 = fig.add_axes([0.075, 0.475, 0.405, 0.215])
ax2 = fig.add_axes([0.555, 0.475, 0.390, 0.215])
ax3 = fig.add_axes([0.075, 0.115, 0.405, 0.255])
ax4 = fig.add_axes([0.555, 0.115, 0.390, 0.255])

# PHASE 10: COMMON CHART STYLE

def style_chart(ax, title):

    ax.set_facecolor(PANEL)

    ax.set_title(
        title,
        fontsize=12,
        fontweight="bold",
        color=WHITE,
        loc="left",
        pad=15
    )

    ax.tick_params(
        colors=MUTED,
        labelsize=8,
        length=0,
        pad=6
    )

    for spine in ax.spines.values():
        spine.set_color(BORDER)
        spine.set_linewidth(1)

    ax.grid(
        axis="y",
        color=GRID,
        linestyle="--",
        linewidth=0.7,
        alpha=0.6
    )

    ax.set_axisbelow(True)

    ax.xaxis.label.set_color(MUTED)
    ax.yaxis.label.set_color(MUTED)


def format_numbers(ax):
    ax.xaxis.set_major_formatter(
        ticker.StrMethodFormatter("{x:,.0f}")
    )


# PHASE 11: MONTHLY SALES TREND

style_chart(ax1, "01  |  MONTHLY SALES TREND")

x = np.arange(len(monthly_sales))

ax1.plot(
    x,
    monthly_sales.values,
    color=CYAN,
    linewidth=2.8,
    marker="o",
    markersize=6,
    markeredgecolor=WHITE,
    markerfacecolor=BLUE,
    zorder=3
)

ax1.fill_between(
    x,
    monthly_sales.values,
    color=CYAN,
    alpha=0.12
)

ax1.set_xticks(x)

ax1.set_xticklabels(
    monthly_sales.index.astype(str),
    rotation=35,
    ha="right",
    fontsize=8
)

ax1.set_ylabel("Total Sales", fontsize=9, labelpad=8)
ax1.set_xlabel("")

ax1.margins(x=0.04, y=0.20)
ax1.grid(axis="x", visible=False)

# PHASE 12: CATEGORY-WISE SALES

style_chart(ax2, "02  |  CATEGORY-WISE SALES")

cat = category_sales

bars = ax2.barh(
    cat.index,
    cat.values,
    color=BLUE,
    height=0.48,
    edgecolor="none"
)

ax2.bar_label(
    bars,
    labels=[f"{v:,.0f}" for v in cat.values],
    padding=6,
    fontsize=8,
    color=WHITE
)

ax2.set_xlabel("")
ax2.set_ylabel("")

ax2.tick_params(axis="y", labelsize=9)

cat_max = max(abs(cat.values).max(), 1)

ax2.set_xlim(
    min(0, cat.values.min() - cat_max * 0.05),
    cat_max * 1.25
)

ax2.grid(axis="y", visible=False)
format_numbers(ax2)

# PHASE 13: REGION-WISE SALES

style_chart(ax3, "03  |  REGION-WISE SALES")

region_colors = [
    CYAN if i == len(region_sales) - 1 else BLUE
    for i in range(len(region_sales))
]

bars = ax3.barh(
    region_sales.index,
    region_sales.values,
    color=region_colors,
    height=0.52
)

ax3.bar_label(
    bars,
    labels=[f"{v:,.0f}" for v in region_sales.values],
    padding=6,
    fontsize=8,
    color=WHITE
)

ax3.set_xlabel("Total Sales", fontsize=9, labelpad=7)
ax3.set_ylabel("")

region_max = max(abs(region_sales.values).max(), 1)

ax3.set_xlim(
    min(0, region_sales.values.min() - region_max * 0.05),
    region_max * 1.25
)

ax3.grid(axis="y", visible=False)
format_numbers(ax3)

# PHASE 14: TOP 10 PRODUCTS BY SALES

style_chart(ax4, "04  |  TOP 10 PRODUCTS BY SALES")

product_colors = [
    PURPLE if i == len(top_products) - 1 else BLUE
    for i in range(len(top_products))
]

bars = ax4.barh(
    top_products.index,
    top_products.values,
    color=product_colors,
    height=0.55
)

ax4.bar_label(
    bars,
    labels=[f"{v:,.0f}" for v in top_products.values],
    padding=5,
    fontsize=7,
    color=WHITE
)

ax4.set_xlabel("Total Sales", fontsize=9, labelpad=7)
ax4.set_ylabel("")

ax4.tick_params(
    axis="y",
    labelsize=8,
    pad=5
)

product_max = max(abs(top_products.values).max(), 1)

ax4.set_xlim(
    min(0, top_products.values.min() - product_max * 0.05),
    product_max * 1.25
)

ax4.grid(axis="y", visible=False)
format_numbers(ax4)

# PHASE 15: PROFESSIONAL FOOTER

fig.text(
    0.5, 0.065,
    "SALES DATA ANALYSIS  |  BUSINESS INTELLIGENCE REPORT",
    ha="center",
    fontsize=9,
    fontweight="bold",
    color=MUTED
)

fig.text(
    0.5, 0.038,
    "POWERED BY PYTHON  |  PANDAS  |  NUMPY  |  MATPLOTLIB",
    ha="center",
    fontsize=8,
    color=CYAN
)

# PHASE 16: SAVE DASHBOARD

plt.savefig(
    "Premium_Sales_Analytics_Dashboard.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=BG,
    pad_inches=0.25
)

df.to_csv(
    "Cleaned_Sales_Data.csv",
    index=False
)

print("\nPremium Dashboard Saved Successfully!")
print("Premium_Sales_Analytics_Dashboard.png")
print("Cleaned_Sales_Data.csv")

# PHASE 17: DISPLAY DASHBOARD

plt.show()

print("\n" + "=" * 55)
print("PREMIUM SALES DASHBOARD COMPLETED SUCCESSFULLY!")
print("=" * 55)
