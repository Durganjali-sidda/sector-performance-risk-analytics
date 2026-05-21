import pandas as pd
import matplotlib.pyplot as plt

from config import engine


# =========================================================
# LOAD DATA
# =========================================================

query = """
SELECT *
FROM quarterly_volatility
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

    df['rolling_4q_volatility']
    .describe()

)


# =========================================================
# 1. SECTOR VOLATILITY COMPARISON
# =========================================================

sector_volatility = (

    df.groupby('sector')['rolling_4q_volatility']

      .mean()

      .sort_values(ascending=False)

      .reset_index()

)

print("\n===================================")
print("SECTOR VOLATILITY SUMMARY")
print("===================================\n")

print(sector_volatility)


# -----------------------------------
# Save CSV
# -----------------------------------

sector_volatility.to_csv(

    "research/outputs/csv/sector_volatility_summary.csv",

    index=False

)


# =========================================================
# VISUAL 1
# Average Volatility by Sector
# =========================================================

plt.figure(figsize=(12, 6))

plt.bar(

    sector_volatility['sector'],
    sector_volatility['rolling_4q_volatility']

)

plt.title(
    "Average Quarterly Volatility by Sector"
)

plt.xlabel(
    "Sector"
)

plt.ylabel(
    "Rolling 4Q Volatility"
)

plt.grid(True)

plt.savefig(

    "research/outputs/charts/sector_volatility_comparison.png"

)

plt.show()


# =========================================================
# 2. QUARTER-WISE VOLATILITY PATTERN
# =========================================================

quarter_volatility = (

    df.groupby('financial_quarter')['rolling_4q_volatility']

      .mean()

      .reset_index()

)

print("\n===================================")
print("QUARTER VOLATILITY SUMMARY")
print("===================================\n")

print(quarter_volatility)


# -----------------------------------
# Save CSV
# -----------------------------------

quarter_volatility.to_csv(

    "research/outputs/csv/quarter_volatility_summary.csv",

    index=False

)


# =========================================================
# VISUAL 2
# Average Volatility by Financial Quarter
# =========================================================

plt.figure(figsize=(10, 6))

plt.bar(

    quarter_volatility['financial_quarter'],
    quarter_volatility['rolling_4q_volatility']

)

plt.title(
    "Average Volatility by Financial Quarter"
)

plt.xlabel(
    "Financial Quarter"
)

plt.ylabel(
    "Average Rolling Volatility"
)

plt.grid(True)

plt.savefig(

    "research/outputs/charts/quarter_volatility_pattern.png"

)

plt.show()


# =========================================================
# 3. SECTOR vs QUARTER HEATMAP
# =========================================================

heatmap_df = (

    df.pivot_table(

        index='sector',

        columns='financial_quarter',

        values='rolling_4q_volatility',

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

    "research/outputs/csv/volatility_heatmap.csv"

)


# =========================================================
# VISUAL 3
# Volatility Heatmap
# =========================================================

plt.figure(figsize=(10, 6))

plt.imshow(

    heatmap_df,

    aspect='auto'

)

plt.colorbar(
    label='Volatility'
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
    "Sector Volatility Heatmap"
)

plt.savefig(

    "research/outputs/charts/sector_volatility_heatmap.png"

)

plt.show()


# =========================================================
# FINAL MESSAGE
# =========================================================

print("\n===================================")
print("VOLATILITY ANALYSIS COMPLETE")
print("===================================\n")

print("Charts saved in:")
print("research/outputs/charts/\n")

print("CSV files saved in:")
print("research/outputs/csv/\n")

print("Now prepare documentation inside:")
print(
    "research/outputs/insights/quarterly_volatility_insights.md"
)