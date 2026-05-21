import pandas as pd

from config import engine
from utils.logger import setup_logger


logger = setup_logger(
    "rolling_returns_logger",
    "logs/advanced_analytics.log"
)


def run_rolling_returns():

    logger.info(
        "Starting rolling returns analysis"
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
    # Calculate 2Q Rolling Return
    # -----------------------------------

    df['rolling_return'] = (

        df.groupby('sector')['quarter_close']
          .pct_change(periods=2)

    )

    # -----------------------------------
    # Final Output
    # -----------------------------------

    rolling_df = df[[

        'sector',

        'financial_year',

        'financial_quarter',

        'date',

        'rolling_return'

    ]]

    # -----------------------------------
    # Save to PostgreSQL
    # -----------------------------------

    rolling_df.to_sql(

        'sector_rolling_returns',

        engine,

        if_exists='replace',

        index=False

    )

    logger.info(
        "Completed rolling returns analysis"
    )