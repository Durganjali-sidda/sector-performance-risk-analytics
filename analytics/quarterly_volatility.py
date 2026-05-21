import pandas as pd

from config import engine
from utils.logger import setup_logger


logger = setup_logger(
    "quarterly_volatility_logger",
    "logs/advanced_analytics.log"
)


def run_quarterly_volatility_analysis():

    logger.info(
        "Starting quarterly volatility analysis"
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
    # Rolling 4-Quarter Volatility
    # -----------------------------------

    df['rolling_4q_volatility'] = (

        df.groupby('sector')['quarterly_return']

          .rolling(window=4)

          .std()

          .reset_index(level=0, drop=True)

    )

    # -----------------------------------
    # Final Output
    # -----------------------------------

    volatility_df = df[[

        'sector',

        'financial_year',

        'financial_quarter',

        'date',

        'quarterly_return',

        'rolling_4q_volatility'

    ]]

    # -----------------------------------
    # Save to PostgreSQL
    # -----------------------------------

    volatility_df.to_sql(

        'quarterly_volatility',

        engine,

        if_exists='replace',

        index=False

    )

    logger.info(
        "Completed quarterly volatility analysis"
    )