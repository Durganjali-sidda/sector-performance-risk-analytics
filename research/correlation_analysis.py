import pandas as pd
import matplotlib.pyplot as plt

from config import engine


# =========================================================
# LOAD DATA
# =========================================================

query = """
SELECT *
FROM sector_correlations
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
# CONVERT TO MATRIX FORMAT
# =========================================================

correlation_matrix = df.set_index(
    'sector'
)

print("\n===================================")
print("CORRELATION MATRIX")
print("===================================\n")

print(correlation_matrix)


# =========================================================
# SAVE FULL MATRIX
# =========================================================

correlation_matrix.to_csv(

    "research/outputs/csv/correlation_matrix.csv"

)


# =========================================================
# VISUAL 1
# CORRELATION HEATMAP
# =========================================================

plt.figure(figsize=(12, 8))

plt.imshow(

    correlation_matrix,

    aspect='auto'

)

plt.colorbar(
    label='Correlation'
)

plt.xticks(

    range(len(correlation_matrix.columns)),
    correlation_matrix.columns,
    rotation=90

)

plt.yticks(

    range(len(correlation_matrix.index)),
    correlation_matrix.index

)

plt.title(
    "Sector Correlation Heatmap"
)

plt.savefig(

    "research/outputs/charts/sector_correlation_heatmap.png"

)

plt.show()


# =========================================================
# EXTRACT CORRELATION PAIRS
# =========================================================

correlation_pairs = (

    correlation_matrix

    .stack()

    .reset_index()

)

correlation_pairs.columns = [

    'sector_1',

    'sector_2',

    'correlation'

]


# =========================================================
# REMOVE SELF-CORRELATION
# =========================================================

correlation_pairs = correlation_pairs[

    correlation_pairs['sector_1']
    !=
    correlation_pairs['sector_2']

]


# =========================================================
# REMOVE DUPLICATES
# =========================================================

correlation_pairs['pair'] = (

    correlation_pairs.apply(

        lambda row:
        '_'.join(

            sorted([

                row['sector_1'],
                row['sector_2']

            ])

        ),

        axis=1

    )

)

correlation_pairs = (

    correlation_pairs

    .drop_duplicates(
        subset='pair'
    )

)


# =========================================================
# TOP POSITIVE CORRELATIONS
# =========================================================

top_positive = (

    correlation_pairs

    .sort_values(

        by='correlation',

        ascending=False

    )

    .head(10)

)

print("\n===================================")
print("TOP POSITIVE CORRELATIONS")
print("===================================\n")

print(top_positive)


# -----------------------------------
# Save CSV
# -----------------------------------

top_positive.to_csv(

    "research/outputs/csv/top_positive_correlations.csv",

    index=False

)


# =========================================================
# VISUAL 2
# TOP POSITIVE CORRELATIONS
# =========================================================

plt.figure(figsize=(12, 6))

labels = (

    top_positive['sector_1']
    +
    " - "
    +
    top_positive['sector_2']

)

plt.bar(

    labels,
    top_positive['correlation']

)

plt.title(
    "Top Positive Sector Correlations"
)

plt.xlabel(
    "Sector Pairs"
)

plt.ylabel(
    "Correlation"
)

plt.xticks(rotation=45)

plt.grid(True)

plt.savefig(

    "research/outputs/charts/top_positive_correlations.png"

)

plt.show()


# =========================================================
# LOWEST CORRELATIONS
# =========================================================

lowest_corr = (

    correlation_pairs

    .sort_values(

        by='correlation',

        ascending=True

    )

    .head(10)

)

print("\n===================================")
print("LOWEST CORRELATIONS")
print("===================================\n")

print(lowest_corr)


# -----------------------------------
# Save CSV
# -----------------------------------

lowest_corr.to_csv(

    "research/outputs/csv/lowest_correlations.csv",

    index=False

)


# =========================================================
# VISUAL 3
# LOWEST CORRELATIONS
# =========================================================

plt.figure(figsize=(12, 6))

labels = (

    lowest_corr['sector_1']
    +
    " - "
    +
    lowest_corr['sector_2']

)

plt.bar(

    labels,
    lowest_corr['correlation']

)

plt.title(
    "Lowest Sector Correlations"
)

plt.xlabel(
    "Sector Pairs"
)

plt.ylabel(
    "Correlation"
)

plt.xticks(rotation=45)

plt.grid(True)

plt.savefig(

    "research/outputs/charts/lowest_correlations.png"

)

plt.show()


# =========================================================
# FINAL MESSAGE
# =========================================================

print("\n===================================")
print("CORRELATION ANALYSIS COMPLETE")
print("===================================\n")

print("Charts saved in:")
print("research/outputs/charts/\n")

print("CSV files saved in:")
print("research/outputs/csv/\n")

print("Now prepare documentation inside:")
print(
    "research/outputs/insights/correlation_insights.md"
)