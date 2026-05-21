import pandas as pd

from config import engine
from utils.logger import setup_logger


logger = setup_logger(
    "fact_logger",
    "logs/warehouse.log"
)


def create_fact_sector_quarterly_performance():

    logger.info(
        "\n========== STARTING FACT TABLE CREATION ==========\n"
    )

    # =====================================================
    # LOAD CORE TABLE
    # =====================================================

    quarterly_df = pd.read_sql(

        """
        SELECT *
        FROM quarterly_sector_metrics
        WHERE sector != 'NIFTY_50'
        """,

        engine

    )

    # =====================================================
    # LOAD ANALYTICAL TABLES
    # =====================================================

    qoq_df = pd.read_sql(
        "SELECT * FROM qoq_growth",
        engine
    )

    volatility_df = pd.read_sql(
        "SELECT * FROM quarterly_volatility",
        engine
    )

    sharpe_df = pd.read_sql(
        "SELECT * FROM quarterly_sharpe_ratio",
        engine
    )

    drawdown_df = pd.read_sql(
        "SELECT * FROM sector_drawdowns",
        engine
    )

    moving_avg_df = pd.read_sql(
        "SELECT * FROM moving_averages",
        engine
    )

    trends_df = pd.read_sql(
        "SELECT * FROM quarterly_trends",
        engine
    )

    volume_rank_df = pd.read_sql(
        "SELECT * FROM quarterly_volume_rankings",
        engine
    )

    ranking_df = pd.read_sql(
        "SELECT * FROM sector_rankings",
        engine
    )

    strength_df = pd.read_sql(
        "SELECT * FROM sector_strength",
        engine
    )

    dim_sector_df = pd.read_sql(
        "SELECT * FROM dim_sector",
        engine
    )

    dim_date_df = pd.read_sql(
        "SELECT * FROM dim_date",
        engine
    )

    logger.info(
        "Loaded all tables"
    )

    # =====================================================
    # START MERGING
    # =====================================================

    merged_df = quarterly_df.copy()

    # QoQ Growth

    merged_df = merged_df.merge(

        qoq_df[[

            'sector',
            'date',
            'qoq_growth_percent'

        ]],

        on=['sector', 'date'],

        how='left'

    )

    # Volatility

    merged_df = merged_df.merge(

        volatility_df[[

            'sector',
            'date',
            'rolling_4q_volatility'

        ]],

        on=['sector', 'date'],

        how='left'

    )

    # Sharpe Ratio

    merged_df = merged_df.merge(

        sharpe_df[[

            'sector',
            'date',
            'rolling_4q_sharpe_ratio'

        ]],

        on=['sector', 'date'],

        how='left'

    )

    # Drawdown

    merged_df = merged_df.merge(

        drawdown_df[[

            'sector',
            'date',
            'drawdown'

        ]],

        on=['sector', 'date'],

        how='left'

    )

    # Moving Average

    merged_df = merged_df.merge(

        moving_avg_df[[

            'sector',
            'date',
            'moving_avg_2q'

        ]],

        on=['sector', 'date'],

        how='left'

    )

    # Quarterly Trends

    merged_df = merged_df.merge(

        trends_df[[

            'sector',
            'date',
            'rolling_4q_avg'

        ]],

        on=['sector', 'date'],

        how='left'

    )

    # Volume Rankings

    merged_df = merged_df.merge(

        volume_rank_df[[

            'sector',
            'date',
            'volume_rank'

        ]],

        on=['sector', 'date'],

        how='left'

    )

    # Sector Rankings

    merged_df = merged_df.merge(

        ranking_df[[

            'sector',
            'date',
            'sector_rank'

        ]],

        on=['sector', 'date'],

        how='left'

    )

    # Sector Strength

    merged_df = merged_df.merge(

        strength_df[[

            'sector',
            'date',
            'sector_strength'

        ]],

        on=['sector', 'date'],

        how='left'

    )

    logger.info(
        "Merged all analytical tables"
    )

    # =====================================================
    # ADD DIMENSION KEYS
    # =====================================================

    merged_df = merged_df.merge(

        dim_sector_df,

        on='sector',

        how='left'

    )

    merged_df = merged_df.merge(

        dim_date_df[[

            'date_key',
            'date'

        ]],

        on='date',

        how='left'

    )

    logger.info(
        "Added dimension keys"
    )

    # =====================================================
    # FINAL FACT TABLE
    # =====================================================

    fact_df = merged_df[[

        'sector_key',

        'date_key',

        'sector',

        'financial_year',

        'financial_quarter',

        'date',

        'quarter_open',

        'quarter_high',

        'quarter_low',

        'quarter_close',

        'avg_close',

        'total_volume',

        'qoq_growth_percent',

        'moving_avg_2q',

        'rolling_4q_avg',

        'rolling_4q_volatility',

        'rolling_4q_sharpe_ratio',

        'drawdown',

        'volume_rank',

        'sector_rank',

        'sector_strength'

    ]]

    fact_df.to_sql(

        'fact_sector_quarterly_performance',

        engine,

        if_exists='replace',

        index=False

    )

    logger.info(
        "Created fact_sector_quarterly_performance"
    )

    logger.info(
        "\n========== FACT TABLE COMPLETED ==========\n"
    )


if __name__ == "__main__":

    create_fact_sector_quarterly_performance()