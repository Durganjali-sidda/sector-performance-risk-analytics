import pandas as pd

from config import engine
from utils.logger import setup_logger


logger = setup_logger(
    "sharpe_logger",
    "logs/advanced_analytics.log"
)


def run_sharpe_ratio():

    logger.info(
        "Starting Sharpe ratio analysis"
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

    sharpe_df = (

        df.groupby('sector')['quarterly_return']
          .agg(['mean', 'std'])
          .reset_index()

    )

    sharpe_df['sharpe_ratio'] = (
        sharpe_df['mean']
        /
        sharpe_df['std']
    )

    sharpe_df = sharpe_df[
        ['sector', 'sharpe_ratio']
    ]

    sharpe_df.to_sql(
        'sector_sharpe_ratio',
        engine,
        if_exists='replace',
        index=False
    )

    logger.info(
        "Completed Sharpe ratio analysis"
    )