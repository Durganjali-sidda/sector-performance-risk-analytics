import pandas as pd
import matplotlib.pyplot as plt

from config import engine


# =========================================================
# QoQ Growth Exploratory Analysis
# Purpose:
# Explore quarterly growth behavior of sectors
# =========================================================


# -----------------------------------
# Load Data
# -----------------------------------

query = """
SELECT *
FROM qoq_growth
"""

df = pd.read_sql(
    query,
    engine
)

print("\n===================================")
print("FIRST 5 ROWS")
print("===================================\n")

print(df.head())


# -----------------------------------
# Dataset Information
# -----------------------------------

print("\n===================================")
print("DATASET INFO")
print("===================================\n")

print(df.info())


# -----------------------------------
# Missing Values
# -----------------------------------

print("\n===================================")
print("MISSING VALUES")
print("===================================\n")

print(df.isnull().sum())


# -----------------------------------
# Descriptive Statistics
# -----------------------------------

print("\n===================================")
print("SUMMARY STATISTICS")
print("===================================\n")

print(

    df['qoq_growth_percent']
    .describe()

)


# -----------------------------------
# Sector-Level Statistics
# -----------------------------------

sector_summary = (

    df.groupby('sector')['qoq_growth_percent']

      .agg([

          'mean',
          'std',
          'min',
          'max'

      ])

      .reset_index()

)

print("\n===================================")
print("SECTOR SUMMARY")
print("===================================\n")

print(sector_summary)


# -----------------------------------
# Save Sector Summary CSV
# -----------------------------------

sector_summary.to_csv(

    "research/outputs/csv/qoq_sector_summary.csv",

    index=False

)

print(
    "\nSector summary CSV saved successfully."
)


# =========================================================
# VISUAL ANALYSIS
# =========================================================


# -----------------------------------
# HISTOGRAM
# Distribution of Quarterly Growth
# -----------------------------------

plt.figure(figsize=(10, 5))

plt.hist(
    df['qoq_growth_percent'].dropna(),
    bins=20
)

plt.title(
    "Distribution of QoQ Growth"
)

plt.xlabel(
    "QoQ Growth Percent"
)

plt.ylabel(
    "Frequency"
)

plt.grid(True)

plt.savefig(
    "research/outputs/charts/qoq_growth_distribution.png"
)

plt.show()


# -----------------------------------
# BOXPLOT
# Detect Outliers
# -----------------------------------

plt.figure(figsize=(10, 5))

plt.boxplot(
    df['qoq_growth_percent'].dropna(),
    vert=False
)

plt.title(
    "QoQ Growth Boxplot"
)

plt.xlabel(
    "QoQ Growth Percent"
)

plt.savefig(
    "research/outputs/charts/qoq_growth_boxplot.png"
)

plt.show()


# -----------------------------------
# Sector-Wise Average Growth
# -----------------------------------

sector_growth = (

    df.groupby('sector')['qoq_growth_percent']

      .mean()

      .sort_values(ascending=False)

)

plt.figure(figsize=(12, 6))

sector_growth.plot(
    kind='bar'
)

plt.title(
    "Average QoQ Growth by Sector"
)

plt.ylabel(
    "Average Growth Percent"
)

plt.grid(True)

plt.savefig(
    "research/outputs/charts/sector_avg_growth.png"
)

plt.show()


# -----------------------------------
# Quarterly Trend Analysis
# Example Sector = IT
# -----------------------------------

it_df = df[
    df['sector'] == 'IT'
]

plt.figure(figsize=(12, 6))

plt.plot(

    it_df['date'],
    it_df['qoq_growth_percent']

)

plt.title(
    "IT Sector Quarterly Growth Trend"
)

plt.xlabel(
    "Date"
)

plt.ylabel(
    "QoQ Growth Percent"
)

plt.grid(True)

plt.savefig(
    "research/outputs/charts/it_growth_trend.png"
)

plt.show()


# -----------------------------------
# Quarter-Wise Average Growth
# Detect Seasonal Patterns
# -----------------------------------

quarter_summary = (

    df.groupby('financial_quarter')['qoq_growth_percent']

      .mean()

      .reset_index()

)

plt.figure(figsize=(8, 5))

plt.bar(

    quarter_summary['financial_quarter'],
    quarter_summary['qoq_growth_percent']

)

plt.title(
    "Average Growth by Financial Quarter"
)

plt.xlabel(
    "Financial Quarter"
)

plt.ylabel(
    "Average QoQ Growth Percent"
)

plt.grid(True)

plt.savefig(
    "research/outputs/charts/quarterly_growth_pattern.png"
)

plt.show()


# -----------------------------------
# Save Quarter Summary CSV
# -----------------------------------

quarter_summary.to_csv(

    "research/outputs/csv/quarter_growth_summary.csv",

    index=False

)


# =========================================================
# INSIGHT GENERATION SECTION
# =========================================================

print("\n===================================")
print("ANALYSIS COMPLETE")
print("===================================\n")

print("Charts saved in:")
print("research/outputs/charts/\n")

print("CSV files saved in:")
print("research/outputs/csv/\n")

print("Now manually inspect charts and write")
print("business insights inside:\n")

print(
    "research/outputs/insights/qoq_growth_insights.md"
)