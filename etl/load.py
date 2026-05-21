from config import engine
from sqlalchemy import text
import logging

logger = logging.getLogger(__name__)

def create_table():
    with engine.connect() as conn:
        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS raw_sector_data (
            date DATE,
            open FLOAT,
            high FLOAT,
            low FLOAT,
            close FLOAT,
            volume BIGINT,
            sector TEXT
        );
        """))

def load_raw_data(df):
    """
    Load raw extracted data into PostgreSQL
    """

    logger.info("Starting DB load")

    try:
        # Convert column names to lowercase (DB standard)
        df.columns = df.columns.str.lower()

        # Insert into PostgreSQL
        df.to_sql(
            "raw_sector_data",
            engine,
            if_exists="replace",   # add data
            index=False
        )

        logger.info(f"Loaded {len(df)} rows into raw_sector_data")

    except Exception as e:
        logger.error(f"Error loading data: {e}")
        raise

def load_quarterly_metrics(df):

    logger.info("Loading quarterly metrics")

    df.to_sql(
        "quarterly_sector_metrics",
        engine,
        if_exists="replace",
        index=False
    )


def load_yearly_metrics(df):

    logger.info("Loading yearly metrics")

    df.to_sql(
        "yearly_sector_metrics",
        engine,
        if_exists="replace",
        index=False
    )