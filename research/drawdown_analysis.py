import pandas as pd
import matplotlib.pyplot as plt

from config import engine


# =========================================================
# LOAD DATA
# =========================================================

query = """
SELECT *
FROM quarterly_drawdowns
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

    df['drawdown']
    .describe()

)


# =========================================================
# 1. SECTOR DRAWDOWN COMPARISON
# =========================================================

sector_drawdown = (

    df.groupby('sector')['drawdown']

      .mean()

      .sort_values()

      .reset_index()

)

print("\n===================================")
print("SECTOR DRAWDOWN SUMMARY")
print("===================================\n")

print(sector_drawdown)


# -----------------------------------
# Save CSV
# -----------------------------------

sector_drawdown.to_csv(

    "research/outputs/csv/sector_drawdown_summary.csv",

    index=False

)


# =========================================================
# VISUAL 1
# Average Drawdown by Sector
# =========================================================

plt.figure(figsize=(12, 6))

plt.bar(

    sector_drawdown['sector'],
    sector_drawdown['drawdown']

)

plt.title(
    "Average Drawdown by Sector"
)

plt.xlabel(
    "Sector"
)

plt.ylabel(
    "Average Drawdown"
)

plt.grid(True)

plt.savefig(

    "research/outputs/charts/sector_drawdown_comparison.png"

)

plt.show()


# =========================================================
# 2. QUARTER-WISE DRAWDOWN PATTERN
# =========================================================

quarter_drawdown = (

    df.groupby('financial_quarter')['drawdown']

      .mean()

      .sort_values()

      .reset_index()

)

print("\n===================================")
print("QUARTER DRAWDOWN SUMMARY")
print("===================================\n")

print(quarter_drawdown)


# -----------------------------------
# Save CSV
# -----------------------------------

quarter_drawdown.to_csv(

    "research/outputs/csv/quarter_drawdown_summary.csv",

    index=False

)


# =========================================================
# VISUAL 2
# Average Drawdown by Quarter
# =========================================================

plt.figure(figsize=(10, 6))

plt.bar(

    quarter_drawdown['financial_quarter'],
    quarter_drawdown['drawdown']

)

plt.title(
    "Average Drawdown by Financial Quarter"
)

plt.xlabel(
    "Financial Quarter"
)

plt.ylabel(
    "Average Drawdown"
)

plt.grid(True)

plt.savefig(

    "research/outputs/charts/quarter_drawdown_pattern.png"

)

plt.show()


# =========================================================
# 3. DRAWDOWN HEATMAP
# =========================================================

heatmap_df = (

    df.pivot_table(

        index='sector',

        columns='financial_quarter',

        values='drawdown',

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

    "research/outputs/csv/drawdown_heatmap.csv"

)


# =========================================================
# VISUAL 3
# Drawdown Heatmap
# =========================================================

plt.figure(figsize=(10, 6))

plt.imshow(

    heatmap_df,

    aspect='auto'

)

plt.colorbar(
    label='Drawdown'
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
    "Sector Drawdown Heatmap"
)

plt.savefig(

    "research/outputs/charts/sector_drawdown_heatmap.png"

)

plt.show()


# =========================================================
# FINAL MESSAGE
# =========================================================

print("\n===================================")
print("DRAWDOWN ANALYSIS COMPLETE")
print("===================================\n")

print("Charts saved in:")
print("research/outputs/charts/\n")

print("CSV files saved in:")
print("research/outputs/csv/\n")

print("Now prepare documentation inside:")
print(
    "research/outputs/insights/drawdown_insights.md"
)