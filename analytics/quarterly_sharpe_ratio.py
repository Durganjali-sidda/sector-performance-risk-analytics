import pandas as pd

from config import engine
from utils.logger import setup_logger


logger = setup_logger(
    "quarterly_sharpe_logger",
    "logs/advanced_analytics.log"
)


def run_quarterly_sharpe_ratio():

    logger.info(
        "Starting quarterly Sharpe ratio analysis"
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
    # Rolling 4Q Mean Return
    # -----------------------------------

    rolling_mean = (

        df.groupby('sector')['quarterly_return']

          .rolling(window=4)

          .mean()

          .reset_index(level=0, drop=True)

    )

    # -----------------------------------
    # Rolling 4Q Volatility
    # -----------------------------------

    rolling_std = (

        df.groupby('sector')['quarterly_return']

          .rolling(window=4)

          .std()

          .reset_index(level=0, drop=True)

    )

    # -----------------------------------
    # Sharpe Ratio
    # -----------------------------------

    df['rolling_4q_sharpe_ratio'] = (

        rolling_mean
        /
        rolling_std

    )

    # -----------------------------------
    # Final Output
    # -----------------------------------

    sharpe_df = df[[

        'sector',

        'financial_year',

        'financial_quarter',

        'date',

        'quarterly_return',

        'rolling_4q_sharpe_ratio'

    ]]

    # -----------------------------------
    # Save to PostgreSQL
    # -----------------------------------

    sharpe_df.to_sql(

        'quarterly_sharpe_ratio',

        engine,

        if_exists='replace',

        index=False

    )

    logger.info(
        "Completed quarterly Sharpe ratio analysis"
    )