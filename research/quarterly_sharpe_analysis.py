import pandas as pd
import matplotlib.pyplot as plt

from config import engine


# =========================================================
# LOAD DATA
# =========================================================

query = """
SELECT *
FROM quarterly_sharpe_ratio
"""

df = pd.read_sql(
    query,
    engine
)

print("\n===================================")
print("FIRST 5 ROWS")
print("===================================\n")

print(df.head())


# =========================================================
# DATASET INFO
# =========================================================

print("\n===================================")
print("DATASET INFO")
print("===================================\n")

print(df.info())


# =========================================================
# MISSING VALUES
# =========================================================

print("\n===================================")
print("MISSING VALUES")
print("===================================\n")

print(df.isnull().sum())


# =========================================================
# SUMMARY STATISTICS
# =========================================================

print("\n===================================")
print("SUMMARY STATISTICS")
print("===================================\n")

print(

    df['rolling_4q_sharpe_ratio']
    .describe()

)


# =========================================================
# 1. SECTOR SHARPE COMPARISON
# =========================================================

sector_sharpe = (

    df.groupby('sector')['rolling_4q_sharpe_ratio']

      .mean()

      .sort_values(ascending=False)

      .reset_index()

)

print("\n===================================")
print("SECTOR SHARPE SUMMARY")
print("===================================\n")

print(sector_sharpe)


# -----------------------------------
# Save CSV
# -----------------------------------

sector_sharpe.to_csv(

    "research/outputs/csv/sector_sharpe_summary.csv",

    index=False

)


# =========================================================
# VISUAL 1
# Average Sharpe Ratio by Sector
# =========================================================

plt.figure(figsize=(12, 6))

plt.bar(

    sector_sharpe['sector'],
    sector_sharpe['rolling_4q_sharpe_ratio']

)

plt.title(
    "Average Sharpe Ratio by Sector"
)

plt.xlabel(
    "Sector"
)

plt.ylabel(
    "Rolling 4Q Sharpe Ratio"
)

plt.grid(True)

plt.savefig(

    "research/outputs/charts/sector_sharpe_comparison.png"

)

plt.show()


# =========================================================
# 2. QUARTER-WISE SHARPE PATTERN
# =========================================================

quarter_sharpe = (

    df.groupby('financial_quarter')['rolling_4q_sharpe_ratio']

      .mean()

      .sort_values(ascending=False)

      .reset_index()

)

print("\n===================================")
print("QUARTER SHARPE SUMMARY")
print("===================================\n")

print(quarter_sharpe)


# -----------------------------------
# Save CSV
# -----------------------------------

quarter_sharpe.to_csv(

    "research/outputs/csv/quarter_sharpe_summary.csv",

    index=False

)


# =========================================================
# VISUAL 2
# Average Sharpe Ratio by Quarter
# =========================================================

plt.figure(figsize=(10, 6))

plt.bar(

    quarter_sharpe['financial_quarter'],
    quarter_sharpe['rolling_4q_sharpe_ratio']

)

plt.title(
    "Average Sharpe Ratio by Financial Quarter"
)

plt.xlabel(
    "Financial Quarter"
)

plt.ylabel(
    "Average Rolling Sharpe Ratio"
)

plt.grid(True)

plt.savefig(

    "research/outputs/charts/quarter_sharpe_pattern.png"

)

plt.show()


# =========================================================
# 3. SHARPE RATIO HEATMAP
# =========================================================

heatmap_df = (

    df.pivot_table(

        index='sector',

        columns='financial_quarter',

        values='rolling_4q_sharpe_ratio',

        aggfunc='mean'

    )

)

print("\n===================================")
print("HEATMAP DATA")
print("===================================\n")

print(heatmap_df)


# -----------------------------------
# Save CSV
# -----------------------------------

heatmap_df.to_csv(

    "research/outputs/csv/sharpe_heatmap.csv"

)


# =========================================================
# VISUAL 3
# Sharpe Ratio Heatmap
# =========================================================

plt.figure(figsize=(10, 6))

plt.imshow(

    heatmap_df,

    aspect='auto'

)

plt.colorbar(
    label='Sharpe Ratio'
)

plt.xticks(

    range(len(heatmap_df.columns)),
    heatmap_df.columns

)

plt.yticks(

    range(len(heatmap_df.index)),
    heatmap_df.index

)

plt.title(
    "Sector Sharpe Ratio Heatmap"
)

plt.savefig(

    "research/outputs/charts/sector_sharpe_heatmap.png"

)

plt.show()


# =========================================================
# FINAL MESSAGE
# =========================================================

print("\n===================================")
print("SHARPE RATIO ANALYSIS COMPLETE")
print("===================================\n")

print("Charts saved in:")
print("research/outputs/charts/\n")

print("CSV files saved in:")
print("research/outputs/csv/\n")

print("Now prepare documentation inside:")
print(
    "research/outputs/insights/quarterly_sharpe_insights.md"
)