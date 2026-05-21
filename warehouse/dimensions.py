import pandas as pd

from config import engine
from utils.logger import setup_logger


logger = setup_logger(
    "dimension_logger",
    "logs/warehouse.log"
)


# =====================================================
# CREATE DIM SECTOR
# =====================================================

def create_dim_sector():

    logger.info(
        "\n========== STARTING DIM SECTOR CREATION ==========\n"
    )

    query = """
    SELECT DISTINCT
        sector
    FROM quarterly_sector_metrics
    WHERE sector != 'NIFTY_50'
    ORDER BY sector
    """

    df = pd.read_sql(
        query,
        engine
    )

    df['sector_key'] = range(
        1,
        len(df) + 1
    )

    df = df[[

        'sector_key',
        'sector'

    ]]

    df.to_sql(

        'dim_sector',

        engine,

        if_exists='replace',

        index=False

    )

    logger.info(
        "Created dim_sector table"
    )

    logger.info(
        "\n========== DIM SECTOR COMPLETED ==========\n"
    )


# =====================================================
# CREATE DIM DATE
# =====================================================

def create_dim_date():

    logger.info(
        "\n========== STARTING DIM DATE CREATION ==========\n"
    )

    query = """
    SELECT DISTINCT

        date,

        financial_year,

        financial_quarter

    FROM quarterly_sector_metrics

    ORDER BY date
    """

    df = pd.read_sql(
        query,
        engine
    )

    df['date'] = pd.to_datetime(
        df['date']
    )

    df['date_key'] = range(
        1,
        len(df) + 1
    )

    df['calendar_year'] = (
        df['date'].dt.year
    )

    df['calendar_month'] = (
        df['date'].dt.month
    )

    df = df[[

        'date_key',

        'date',

        'financial_year',

        'financial_quarter',

        'calendar_year',

        'calendar_month'

    ]]

    df.to_sql(

        'dim_date',

        engine,

        if_exists='replace',

        index=False

    )

    logger.info(
        "Created dim_date table"
    )

    logger.info(
        "\n========== DIM DATE COMPLETED ==========\n"
    )


# =====================================================
# RUN ALL DIMENSIONS
# =====================================================

def run_dimension_pipeline():

    logger.info(
        "\n========== STARTING DIMENSION PIPELINE ==========\n"
    )

    create_dim_sector()

    create_dim_date()

    logger.info(
        "\n========== DIMENSION PIPELINE COMPLETED ==========\n"
    )


if __name__ == "__main__":

    run_dimension_pipeline()