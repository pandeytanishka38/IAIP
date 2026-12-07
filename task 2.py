# ============================================================
# INTERN ALPHA - TASK 02
# CUSTOMER SEGMENTATION USING K-MEANS CLUSTERING
# PROFESSIONAL DARK ANALYTICS DASHBOARD
# ============================================================

# STEP 1: INSTALL LIBRARIES
# Run separately in CMD:
# pip install pandas numpy matplotlib seaborn scikit-learn

# STEP 2: IMPORT LIBRARIES

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import FancyBboxPatch


from matplotlib.gridspec import GridSpec
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

print("Libraries imported successfully!")


# STEP 3: LOAD DATASET

file_path = "C:/Users/asus/Desktop/task 2/customer_segmentation_data.csv"

df = pd.read_csv(file_path)

print("\nDATASET LOADED SUCCESSFULLY")
print(df.head())


# STEP 4: DATASET INFORMATION

print("\nDATASET INFORMATION")
print("Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

print("\nSTATISTICAL SUMMARY")
print(df.describe())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE VALUES")
print(df.duplicated().sum())


# STEP 5: DATA CLEANING

df = df.drop_duplicates()
df = df.dropna()

print("\nDATA CLEANING COMPLETED")
print("Total Records:", len(df))

# Check required columns

required_columns = [
    "CustomerID",
    "Age",
    "Gender",
    "Annual_Income_k",
    "Purchase_Frequency",
    "Avg_Order_Value",
    "Spending_Score"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing columns in dataset: {missing_columns}"
    )

print("\nAll required columns are available!")


# STEP 6: FEATURE SELECTION
# ----------------------------------------------------------
# 1. DARK THEME
# ----------------------------------------------------------

plt.style.use("dark_background")
sns.set_theme(style="darkgrid")

BG = "#080D19"
PANEL = "#14213D"
CYAN = "#00D9FF"
BLUE = "#268BFA"
PURPLE = "#A78BFA"
ORANGE = "#FFAA70"
WHITE = "#FFFFFF"

# ----------------------------------------------------------
# 2. CALCULATE KPI VALUES
# ----------------------------------------------------------

total_customers = len(df)
average_age = df["Age"].mean()
average_income = df["Annual_Income_k"].mean()
average_spending = df["Spending_Score"].mean()

# ----------------------------------------------------------
# 3. CREATE MAIN DASHBOARD
# ----------------------------------------------------------

fig = plt.figure(
    figsize=(20, 15),
    facecolor=BG
)

fig.suptitle(
    "CUSTOMER SEGMENTATION ANALYTICS",
    fontsize=25,
    fontweight="bold",
    color=WHITE,
    y=0.9850
)


# ----------------------------------------------------------
# 4. KPI CARDS
# ----------------------------------------------------------

kpi_grid = fig.add_gridspec(
    1, 4,
    left=0.045,
    right=0.955,
    top=0.895,
    bottom=0.805,
    wspace=0.16
)

kpi_data = [
    ("TOTAL CUSTOMERS", f"{total_customers:,}", CYAN),
    ("AVERAGE AGE", f"{average_age:.1f}", BLUE),
    ("AVERAGE INCOME", f"{average_income:.1f}K", PURPLE),
    ("AVG. SPENDING SCORE", f"{average_spending:.1f}", ORANGE)
]

for i, (label, value, color) in enumerate(kpi_data):

    kax = fig.add_subplot(kpi_grid[0, i])

    kax.set_facecolor(PANEL)

    kax.set_xticks([])
    kax.set_yticks([])

    for spine in kax.spines.values():
        spine.set_color(color)
        spine.set_linewidth(1.5)

    kax.text(
        0.5, 0.68,
        label,
        ha="center",
        va="center",
        fontsize=11,
        fontweight="bold",
        color=WHITE,
        transform=kax.transAxes
    )

    kax.text(
        0.5, 0.32,
        value,
        ha="center",
        va="center",
        fontsize=25,
        fontweight="bold",
        color=color,
        transform=kax.transAxes
    )

# ----------------------------------------------------------
# 5. CHART GRID
# ----------------------------------------------------------

gs = fig.add_gridspec(
    2, 3,
    left=0.065,
    right=0.96,
    top=0.765,
    bottom=0.075,
    height_ratios=[1, 1.25],
    hspace=0.38,
    wspace=0.24
)

# Common axis formatting

def style_axis(ax):
    ax.set_facecolor(PANEL)
    ax.tick_params(colors=WHITE, labelsize=9)

    ax.xaxis.label.set_color(WHITE)
    ax.yaxis.label.set_color(WHITE)

    for spine in ax.spines.values():
        spine.set_color("#526A91")

    ax.grid(
        True,
        color="#344563",
        alpha=0.35
    )

# ----------------------------------------------------------
# CHART 1: GENDER DISTRIBUTION
# ----------------------------------------------------------

ax1 = fig.add_subplot(gs[0, 0])

gender = df["Gender"].value_counts()

bars = ax1.bar(
    gender.index,
    gender.values,
    color=[BLUE, CYAN][:len(gender)],
    width=0.55
)

ax1.set_title(
    "01 | GENDER DISTRIBUTION",
    fontsize=10,
    fontweight="bold",
    color=CYAN,
    pad=14
)

ax1.set_xlabel("Gender")
ax1.set_ylabel("Number of Customers")

for bar in bars:
    ax1.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height() + 1,
        f"{int(bar.get_height())}",
        ha="center",
        color=WHITE,
        fontsize=10
    )

style_axis(ax1)

# ----------------------------------------------------------
# CHART 2: AGE DISTRIBUTION
# ----------------------------------------------------------

ax2 = fig.add_subplot(gs[0, 1])

sns.histplot(
    data=df,
    x="Age",
    bins=15,
    kde=True,
    color=CYAN,
    edgecolor=WHITE,
    ax=ax2
)

ax2.set_title(
    "02 | CUSTOMER AGE DISTRIBUTION",
    fontsize=10,
    fontweight="bold",
    color=CYAN,
    pad=14
)

ax2.set_xlabel("Age")
ax2.set_ylabel("Customer Count")

style_axis(ax2)

# ----------------------------------------------------------
# CHART 3: ANNUAL INCOME DISTRIBUTION
# ----------------------------------------------------------

ax3 = fig.add_subplot(gs[0, 2])

sns.histplot(
    data=df,
    x="Annual_Income_k",
    bins=15,
    kde=True,
    color=BLUE,
    edgecolor=WHITE,
    ax=ax3
)

ax3.set_title(
    "03 | ANNUAL INCOME DISTRIBUTION",
    fontsize=10,
    fontweight="bold",
    color=CYAN,
    pad=14
)

ax3.set_xlabel("Annual Income (K)")
ax3.set_ylabel("Customer Count")

style_axis(ax3)

# ----------------------------------------------------------
# CHART 4: SPENDING SCORE DISTRIBUTION
# ----------------------------------------------------------

ax4 = fig.add_subplot(gs[1, 0])

sns.histplot(
    data=df,
    x="Spending_Score",
    bins=15,
    kde=True,
    color=PURPLE,
    edgecolor=WHITE,
    ax=ax4
)

ax4.set_title(
    "04 | SPENDING SCORE DISTRIBUTION",
    fontsize=10,
    fontweight="bold",
    color=CYAN,
    pad=14
)

ax4.set_xlabel("Spending Score")
ax4.set_ylabel("Customer Count")

style_axis(ax4)

# ----------------------------------------------------------
# CHART 5: WIDE INCOME VS SPENDING BEHAVIOUR
# ----------------------------------------------------------

ax5 = fig.add_subplot(gs[1, 1:3])

sns.scatterplot(
    data=df,
    x="Annual_Income_k",
    y="Spending_Score",
    hue="Gender",
    palette="Set1",
    s=90,
    alpha=0.85,
    edgecolor=WHITE,
    linewidth=0.4,
    ax=ax5
)

ax5.set_title(
    "05 | ANNUAL INCOME VS SPENDING BEHAVIOUR",
    fontsize=10,
    fontweight="bold",
    color=CYAN,
    pad=18
)

ax5.set_xlabel(
    "Annual Income (K)",
    fontsize=12,
    labelpad=10
)

ax5.set_ylabel(
    "Spending Score",
    fontsize=12,
    labelpad=10
)

ax5.legend(
    title="CUSTOMER GENDER",
    loc="best",
    facecolor=PANEL,
    edgecolor=CYAN,
    labelcolor=WHITE,
    fontsize=10,
    title_fontsize=10
)

style_axis(ax5)

# ----------------------------------------------------------
# 7. SAVE AND DISPLAY DASHBOARD
# ----------------------------------------------------------

plt.savefig(
    "Professional_Customer_Dashboard.png",
    dpi=300,
    facecolor=BG,
    bbox_inches="tight"
)

plt.show()

print("Professional Dashboard Created Successfully!")
print("Total KPI Cards: 4")
print("Total Charts: 5")
print("Dashboard Saved Successfully!")
# STEP 7: FEATURE SCALING

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

print("\nFEATURE SCALING COMPLETED!")


# STEP 8: ELBOW METHOD

wcss = []

for i in range(1, 11):

    km = KMeans(
        n_clusters=i,
        init="k-means++",
        random_state=42,
        n_init=10
    )

    km.fit(X_scaled)
    wcss.append(km.inertia_)


# STEP 9: APPLY K-MEANS CLUSTERING

kmeans = KMeans(
    n_clusters=5,
    init="k-means++",
    random_state=42,
    n_init=10
)

df["Cluster"] = kmeans.fit_predict(X_scaled)

print("\nK-MEANS CLUSTERING COMPLETED!")


# STEP 10: CLUSTER CENTERS AND ANALYSIS

centers = scaler.inverse_transform(
    kmeans.cluster_centers_
)

cluster_analysis = df.groupby("Cluster").agg(
    Annual_Income_k=("Annual_Income_k", "mean"),
    Spending_Score=("Spending_Score", "mean"),
    Number_of_Customers=("CustomerID", "count")
)

print("\nCLUSTER ANALYSIS")
print(cluster_analysis)

score = silhouette_score(X_scaled, df["Cluster"])

print("\nSILHOUETTE SCORE:", round(score, 3))



# ============================================================
# STEP 11: PROFESSIONAL DARK DASHBOARD - FIXED LAYOUT
# ============================================================

BG = "#080D1A"
CARD = "#111C32"
WHITE = "#FFFFFF"
CYAN = "#00D4FF"
BLUE = "#3485FF"
PURPLE = "#9B8CFF"
ORANGE = "#FFAE57"
GREEN = "#36D6A5"

sns.set_theme(style="darkgrid")

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor": CARD,
    "axes.edgecolor": "#344563",
    "axes.labelcolor": WHITE,
    "xtick.color": WHITE,
    "ytick.color": WHITE,
    "text.color": WHITE,
    "axes.titlecolor": WHITE,
    "grid.color": "#263650",
    "font.size": 9
})

# Create large dashboard
fig = plt.figure(figsize=(20, 16), facecolor=BG)

gs = fig.add_gridspec(
    5, 4,
    left=0.07,
    right=0.97,
    top=0.88,
    bottom=0.07,
    hspace=0.85,
    wspace=0.40,
    height_ratios=[0.85, 1.5, 1.5, 1.4, 2.0]
)

# ------------------------------------------------------------
# MAIN HEADER
# ------------------------------------------------------------

fig.text(
    0.5, 0.975,
    "CUSTOMER SEGMENTATION ANALYTICS",
    ha="center",
    fontsize=25,
    fontweight="bold",
    color=WHITE
)

# ------------------------------------------------------------
# KPI CARDS
# ------------------------------------------------------------

kpis = [
    ("TOTAL CUSTOMERS", f"{len(df):,}", CYAN),
    ("AVERAGE AGE", f"{df['Age'].mean():.1f}", BLUE),
    ("AVERAGE INCOME", f"{df['Annual_Income_k'].mean():.1f}K", PURPLE),
    ("SPENDING SCORE", f"{df['Spending_Score'].mean():.1f}", ORANGE)
]

for i, (label, value, color) in enumerate(kpis):

    ax = fig.add_subplot(gs[0, i])

    ax.set_facecolor(CARD)
    ax.set_xticks([])
    ax.set_yticks([])

    for spine in ax.spines.values():
        spine.set_color(color)
        spine.set_linewidth(1.5)

    ax.text(
        0.5, 0.72, label,
        transform=ax.transAxes,
        ha="center",
        va="center",
        fontsize=10,
        fontweight="bold",
        color="#B8C6DC"
    )

    ax.text(
        0.5, 0.30, value,
        transform=ax.transAxes,
        ha="center",
        va="center",
        fontsize=23,
        fontweight="bold",
        color=color
    )

# ------------------------------------------------------------
# CHART 01 - GENDER DISTRIBUTION
# ------------------------------------------------------------

ax1 = fig.add_subplot(gs[1, 0:2])

gender = df["Gender"].value_counts()

bars = ax1.bar(
    gender.index,
    gender.values,
    color=[BLUE, CYAN][:len(gender)],
    width=0.55
)


ax1.set_ylabel("Number of Customers", labelpad=8)

ax1.bar_label(
    bars,
    padding=5,
    fontsize=10,
    color=WHITE
)

# ------------------------------------------------------------
# CHART 02 - AGE DISTRIBUTION
# ------------------------------------------------------------

ax2 = fig.add_subplot(gs[1, 2:4])

sns.histplot(
    data=df,
    x="Age",
    bins=15,
    kde=True,
    color=BLUE,
    edgecolor=WHITE,
    ax=ax2
)



ax2.set_xlabel("Age", labelpad=8)
ax2.set_ylabel("Customer Count", labelpad=8)

# ------------------------------------------------------------
# CHART 03 - ANNUAL INCOME DISTRIBUTION
# ------------------------------------------------------------

ax3 = fig.add_subplot(gs[2, 0:2])

sns.histplot(
    data=df,
    x="Annual_Income_k",
    bins=15,
    kde=True,
    color=CYAN,
    edgecolor=WHITE,
    ax=ax3
)

ax3.set_xlabel("Annual Income (K)", labelpad=8)
ax3.set_ylabel("Customer Count", labelpad=8)

# ------------------------------------------------------------
# CHART 04 - SPENDING SCORE DISTRIBUTION
# ------------------------------------------------------------

ax4 = fig.add_subplot(gs[2, 2:4])

sns.histplot(
    data=df,
    x="Spending_Score",
    bins=15,
    kde=True,
    color=PURPLE,
    edgecolor=WHITE,
    ax=ax4
)



ax4.set_xlabel("Spending Score", labelpad=8)
ax4.set_ylabel("Customer Count", labelpad=8)

# ------------------------------------------------------------
# CHART 05 - ELBOW METHOD
# ------------------------------------------------------------

ax5 = fig.add_subplot(gs[3, 0:2])

ax5.plot(
    range(1, 11),
    wcss,
    marker="o",
    color=CYAN,
    linewidth=2.5,
    markersize=7
)

ax5.set_title(
    "05 | ELBOW METHOD",
    fontsize=13,
    fontweight="bold",
    pad=15
)

ax5.set_xlabel("Number of Clusters (K)", labelpad=8)
ax5.set_ylabel("WCSS", labelpad=8)
ax5.set_xticks(range(1, 11))

# ------------------------------------------------------------
# CHART 06 - CLUSTER-WISE CUSTOMERS
# ------------------------------------------------------------

ax6 = fig.add_subplot(gs[3, 2:4])

counts = df["Cluster"].value_counts().sort_index()

cluster_colors = [
    CYAN, BLUE, PURPLE, ORANGE, GREEN
]

bars = ax6.barh(
    [f"Cluster {i}" for i in counts.index],
    counts.values,
    color=cluster_colors[:len(counts)],
    height=0.55
)

ax6.set_xlabel("Number of Customers", labelpad=8)

ax6.bar_label(
    bars,
    padding=5,
    color=WHITE
)

# ------------------------------------------------------------
# CHART 07 - CUSTOMER SEGMENTATION
# ------------------------------------------------------------

ax7 = fig.add_subplot(gs[4, 0:4])

sns.scatterplot(
    data=df,
    x="Annual_Income_k",
    y="Spending_Score",
    hue="Cluster",
    palette="viridis",
    s=75,
    alpha=0.85,
    edgecolor="white",
    linewidth=0.4,
    ax=ax7
)

ax7.scatter(
    centers[:, 0],
    centers[:, 1],
    marker="X",
    s=250,
    color=ORANGE,
    edgecolor=WHITE,
    linewidth=1.5,
    label="Cluster Centers",
    zorder=5
)


ax7.set_xlabel("Annual Income (K)", labelpad=10)
ax7.set_ylabel("Spending Score", labelpad=10)

ax7.legend(
    title="Customer Segments",
    loc="upper left",
    fontsize=9,
    facecolor=CARD,
    edgecolor="#344563"
)


# SAVE DASHBOARD

plt.savefig(
    "Professional_Customer_Dashboard.png",
    dpi=300,
    facecolor=BG,
    bbox_inches="tight"
)

plt.show()

print("Professional Dashboard Created Successfully!")

# ============================================================
# STEP 12: SAVE FINAL DATASET
# ============================================================

df.to_csv(
    "Customer_Segmentation_Results.csv",
    index=False
)

cluster_analysis.to_csv(
    "Customer_Cluster_Analysis.csv"
)

print("\nDASHBOARD SAVED SUCCESSFULLY!")

print("\nFINAL PROJECT SUMMARY")
print("==============================")

print("Total Customers:", len(df))
print("Total Clusters:", df["Cluster"].nunique())

print("\nCluster-wise Customer Count:")
print(cluster_counts)

print("\nSilhouette Score:", round(score, 3))

print("\nAll CSV files saved successfully!")
print("Dashboard image saved successfully!")

print("\nCUSTOMER SEGMENTATION PROJECT COMPLETED!")
