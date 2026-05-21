import pandas as pd

from config import engine
from utils.logger import setup_logger


logger = setup_logger(
    "correlation_logger",
    "logs/advanced_analytics.log"
)


def run_correlation_analysis():

    logger.info(
        "Starting sector correlation analysis"
    )

    # -----------------------------------
    # Load Quarterly Metrics
    # -----------------------------------

    query = """
    SELECT *
    FROM quarterly_sector_metrics
    WHERE sector != 'NIFTY_50'
    """

    df = pd.read_sql(
        query,
        engine
    )

    # -----------------------------------
    # Sort Properly
    # -----------------------------------

    df = df.sort_values(
        ['sector', 'date']
    )

    # -----------------------------------
    # Calculate Quarterly Returns
    # -----------------------------------

    df['quarterly_return'] = (

        df.groupby('sector')['quarter_close']
          .pct_change()

    )

    # -----------------------------------
    # Pivot Quarterly Returns
    # -----------------------------------

    pivot_df = df.pivot(

        index='date',

        columns='sector',

        values='quarterly_return'

    )

    # -----------------------------------
    # Correlation Matrix
    # -----------------------------------

    correlation_df = pivot_df.corr()

    # -----------------------------------
    # Round Values
    # -----------------------------------

    correlation_df = correlation_df.round(4)

    # -----------------------------------
    # Save to PostgreSQL
    # -----------------------------------

    correlation_df.to_sql(

        'sector_correlations',

        engine,

        if_exists='replace'

    )

    logger.info(
        "Completed sector correlation analysis"
    )