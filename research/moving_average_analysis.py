import pandas as pd
import matplotlib.pyplot as plt

from config import engine


# =========================================================
# LOAD DATA
# =========================================================

query = """
SELECT *
FROM moving_averages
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

    df['moving_avg_2q']
    .describe()

)


# =========================================================
# 1. SECTOR MOVING AVERAGE COMPARISON
# =========================================================

sector_ma = (

    df.groupby('sector')['moving_avg_2q']

      .mean()

      .sort_values(ascending=False)

      .reset_index()

)

print("\n===================================")
print("SECTOR MOVING AVERAGE SUMMARY")
print("===================================\n")

print(sector_ma)


# -----------------------------------
# Save CSV
# -----------------------------------

sector_ma.to_csv(

    "research/outputs/csv/sector_moving_average_summary.csv",

    index=False

)


# =========================================================
# VISUAL 1
# Average Moving Average by Sector
# =========================================================

plt.figure(figsize=(12, 6))

plt.bar(

    sector_ma['sector'],
    sector_ma['moving_avg_2q']

)

plt.title(
    "Average 2-Quarter Moving Average by Sector"
)

plt.xlabel(
    "Sector"
)

plt.ylabel(
    "Average Moving Average"
)

plt.grid(True)

plt.savefig(

    "research/outputs/charts/sector_moving_average_comparison.png"

)

plt.show()


# =========================================================
# 2. QUARTER-WISE MOVING AVERAGE PATTERN
# =========================================================

quarter_ma = (

    df.groupby('financial_quarter')['moving_avg_2q']

      .mean()

      .sort_values(ascending=False)

      .reset_index()

)

print("\n===================================")
print("QUARTER MOVING AVERAGE SUMMARY")
print("===================================\n")

print(quarter_ma)


# -----------------------------------
# Save CSV
# -----------------------------------

quarter_ma.to_csv(

    "research/outputs/csv/quarter_moving_average_summary.csv",

    index=False

)


# =========================================================
# VISUAL 2
# Average Moving Average by Quarter
# =========================================================

plt.figure(figsize=(10, 6))

plt.bar(

    quarter_ma['financial_quarter'],
    quarter_ma['moving_avg_2q']

)

plt.title(
    "Average 2Q Moving Average by Financial Quarter"
)

plt.xlabel(
    "Financial Quarter"
)

plt.ylabel(
    "Average Moving Average"
)

plt.grid(True)

plt.savefig(

    "research/outputs/charts/quarter_moving_average_pattern.png"

)

plt.show()


# =========================================================
# 3. MOVING AVERAGE HEATMAP
# =========================================================

heatmap_df = (

    df.pivot_table(

        index='sector',

        columns='financial_quarter',

        values='moving_avg_2q',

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

    "research/outputs/csv/moving_average_heatmap.csv"

)


# =========================================================
# VISUAL 3
# Moving Average Heatmap
# =========================================================

plt.figure(figsize=(10, 6))

plt.imshow(

    heatmap_df,

    aspect='auto'

)

plt.colorbar(
    label='Moving Average'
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
    "Sector Moving Average Heatmap"
)

plt.savefig(

    "research/outputs/charts/sector_moving_average_heatmap.png"

)

plt.show()


# =========================================================
# FINAL MESSAGE
# =========================================================

print("\n===================================")
print("MOVING AVERAGE ANALYSIS COMPLETE")
print("===================================\n")

print("Charts saved in:")
print("research/outputs/charts/\n")

print("CSV files saved in:")
print("research/outputs/csv/\n")

print("Now prepare documentation inside:")
print(
    "research/outputs/insights/moving_average_insights.md"
)