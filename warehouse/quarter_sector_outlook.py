import pandas as pd
import numpy as np

from config import engine
from utils.logger import setup_logger


logger = setup_logger(
    "quarter_outlook_logger",
    "logs/warehouse.log"
)


# =====================================================
# SAFE MIN-MAX NORMALIZATION
# =====================================================

def safe_min_max_normalize(series, inverse=False):

    min_val = series.min()
    max_val = series.max()

    denominator = max_val - min_val

    # ---------------------------------------------
    # HANDLE DIVISION BY ZERO
    # ---------------------------------------------

    if denominator == 0:

        normalized = pd.Series(
            [0] * len(series),
            index=series.index
        )

    else:

        normalized = (
            (series - min_val)
            / denominator
        )

    # ---------------------------------------------
    # INVERT NEGATIVE METRICS
    # ---------------------------------------------

    if inverse:
        normalized = 1 - normalized

    return normalized


def create_quarter_sector_outlook():

    logger.info(
        "\n========== STARTING QUARTER OUTLOOK CREATION ==========\n"
    )

    # =====================================================
    # LOAD FACT TABLE
    # =====================================================

    query = """
    SELECT *
    FROM fact_sector_quarterly_performance
    """

    df = pd.read_sql(
        query,
        engine
    )

    logger.info(
        "Loaded fact_sector_quarterly_performance"
    )

    # =====================================================
    # CREATE RELATIVE MOVING AVG SIGNAL
    # =====================================================

    # ---------------------------------------------
    # Relative strength vs rolling average
    # ---------------------------------------------

    df['moving_avg_signal'] = np.where(

        df['rolling_4q_avg'] == 0,

        0,

        (
            (
                df['moving_avg_2q']
                -
                df['rolling_4q_avg']
            )

            /

            df['rolling_4q_avg']
        )

    )

    logger.info(
        "Created moving average signal"
    )

    # =====================================================
    # GROUP BY SECTOR + QUARTER
    # =====================================================

    outlook_df = (

        df.groupby([

            'sector',
            'financial_quarter'

        ])

        .agg({

            # -----------------------------------------
            # Growth Metrics
            # -----------------------------------------

            'qoq_growth_percent': 'mean',

            # -----------------------------------------
            # Relative Momentum Signal
            # -----------------------------------------

            'moving_avg_signal': 'mean',

            # -----------------------------------------
            # Trend Metrics
            # -----------------------------------------

            'rolling_4q_avg': 'mean',

            # -----------------------------------------
            # Risk Metrics
            # -----------------------------------------

            'rolling_4q_volatility': 'mean',

            'rolling_4q_sharpe_ratio': 'mean',

            'drawdown': 'mean'

        })

        .reset_index()

    )

    logger.info(
        "Calculated quarter-level sector aggregates"
    )

    # =====================================================
    # RENAME COLUMNS
    # =====================================================

    outlook_df.columns = [

        'sector',

        'financial_quarter',

        'avg_qoq_growth',

        'avg_moving_signal',

        'avg_rolling_trend',

        'avg_volatility',

        'avg_sharpe_ratio',

        'avg_drawdown'

    ]

    # =====================================================
    # HANDLE NULL VALUES
    # =====================================================

    outlook_df = outlook_df.fillna(0)

    logger.info(
        "Handled missing values"
    )

    # =====================================================
    # NORMALIZE POSITIVE METRICS
    # =====================================================

    positive_metrics = [

        'avg_qoq_growth',

        'avg_moving_signal',

        'avg_rolling_trend',

        'avg_sharpe_ratio'

    ]

    for col in positive_metrics:

        outlook_df[f'{col}_norm'] = safe_min_max_normalize(
            outlook_df[col]
        )

    # =====================================================
    # NORMALIZE NEGATIVE METRICS
    # =====================================================

    negative_metrics = [

        'avg_volatility',

        'avg_drawdown'

    ]

    for col in negative_metrics:

        outlook_df[f'{col}_norm'] = safe_min_max_normalize(
            outlook_df[col],
            inverse=True
        )

    logger.info(
        "Normalized all metrics"
    )

    # =====================================================
    # CREATE OUTLOOK SCORE
    # =====================================================

    outlook_df['outlook_score'] = (

        # -----------------------------------------
        # Growth
        # -----------------------------------------

        outlook_df['avg_qoq_growth_norm'] * 0.30

        +

        # -----------------------------------------
        # Sharpe Ratio
        # -----------------------------------------

        outlook_df['avg_sharpe_ratio_norm'] * 0.25

        +

        # -----------------------------------------
        # Relative Momentum Signal
        # -----------------------------------------

        outlook_df['avg_moving_signal_norm'] * 0.20

        +

        # -----------------------------------------
        # Trend Stability
        # -----------------------------------------

        outlook_df['avg_rolling_trend_norm'] * 0.10

        +

        # -----------------------------------------
        # Low Volatility Reward
        # -----------------------------------------

        outlook_df['avg_volatility_norm'] * 0.10

        +

        # -----------------------------------------
        # Low Drawdown Reward
        # -----------------------------------------

        outlook_df['avg_drawdown_norm'] * 0.05

    )

    logger.info(
        "Created outlook score"
    )

    # =====================================================
    # CREATE QUARTER-WISE RANKINGS
    # =====================================================

    outlook_df['quarter_rank'] = (

        outlook_df.groupby(
            'financial_quarter'
        )['outlook_score']

        .rank(

            ascending=False,

            method='dense'

        )

    )

    logger.info(
        "Created quarter-wise rankings"
    )

    # =====================================================
    # CREATE RECOMMENDATION LABELS
    # =====================================================

    conditions = [

        outlook_df['outlook_score'] >= 0.70,

        outlook_df['outlook_score'] >= 0.50,

        outlook_df['outlook_score'] >= 0.30

    ]

    labels = [

        'Strong Bullish',

        'Moderate Positive',

        'Neutral'

    ]

    outlook_df['recommendation'] = np.select(

        conditions,

        labels,

        default='High Risk'

    )

    logger.info(
        "Created recommendation labels"
    )

    # =====================================================
    # FINAL TABLE
    # =====================================================

    final_df = outlook_df[[

        'sector',

        'financial_quarter',

        'avg_qoq_growth',

        'avg_moving_signal',

        'avg_rolling_trend',

        'avg_volatility',

        'avg_sharpe_ratio',

        'avg_drawdown',

        'outlook_score',

        'quarter_rank',

        'recommendation'

    ]]

    # =====================================================
    # SORT OUTPUT
    # =====================================================

    final_df = final_df.sort_values(

        [

            'financial_quarter',

            'quarter_rank'

        ]

    )

    logger.info(
        "Prepared final outlook dataframe"
    )

    # =====================================================
    # SAVE TO POSTGRESQL
    # =====================================================

    final_df.to_sql(

        'quarter_sector_outlook',

        engine,

        if_exists='replace',

        index=False

    )

    logger.info(
        "Loaded quarter_sector_outlook table"
    )

    logger.info(
        "\n========== QUARTER OUTLOOK CREATION COMPLETED ==========\n"
    )


if __name__ == "__main__":

    create_quarter_sector_outlook()