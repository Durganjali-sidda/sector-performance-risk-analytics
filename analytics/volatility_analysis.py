import pandas as pd

from config import engine
from utils.logger import setup_logger


logger = setup_logger(
    "volatility_logger",
    "logs/advanced_analytics.log"
)


def run_volatility_analysis():

    logger.info(
        "Starting volatility analysis"
    )

    query = """
    SELECT *
    FROM quarterly_sector_metrics
    """

    df = pd.read_sql(query, engine)

    df['quarterly_return'] = (

        df.groupby('sector')['quarter_close']
          .pct_change()

    )

    volatility_df = (

        df.groupby('sector')['quarterly_return']
          .std()
          .reset_index()

    )

    volatility_df.columns = [
        'sector',
        'volatility'
    ]

    volatility_df.to_sql(
        'sector_volatility',
        engine,
        if_exists='replace',
        index=False
    )

    logger.info(
        "Completed volatility analysis"
    )