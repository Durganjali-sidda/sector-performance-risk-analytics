import pandas as pd

from config import engine
from utils.logger import setup_logger


logger = setup_logger(
    "quarterly_drawdown_logger",
    "logs/advanced_analytics.log"
)


def run_quarterly_drawdown_analysis():

    logger.info(
        "Starting quarterly drawdown analysis"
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
    # Calculate Rolling Peak
    # -----------------------------------

    df['rolling_max'] = (

        df.groupby('sector')['quarter_close']
          .cummax()

    )

    # -----------------------------------
    # Calculate Drawdown
    # -----------------------------------

    df['drawdown'] = (

        (

            df['quarter_close']
            -
            df['rolling_max']

        )

        /

        df['rolling_max']

    )

    # -----------------------------------
    # Round Values
    # -----------------------------------

    df['drawdown'] = (
        df['drawdown']
        .round(4)
    )

    # -----------------------------------
    # Final Output
    # -----------------------------------

    drawdown_df = df[[

        'sector',

        'financial_year',

        'financial_quarter',

        'date',

        'quarter_close',

        'rolling_max',

        'drawdown'

    ]]

    # -----------------------------------
    # Save to PostgreSQL
    # -----------------------------------

    drawdown_df.to_sql(

        'quarterly_drawdowns',

        engine,

        if_exists='replace',

        index=False

    )

    logger.info(
        "Completed quarterly drawdown analysis"
    )