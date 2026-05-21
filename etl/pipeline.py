from etl.extract import fetch_sector_data
from etl.load import (
    load_raw_data,
    create_table,
    load_quarterly_metrics,
    load_yearly_metrics
)

from etl.transform import (
    get_raw_data,
    create_quarterly_metrics,
    create_yearly_metrics
)

from etl.sql_runner import run_all_sql_files

import logging

logger = logging.getLogger(__name__)


def run_pipeline(mode="full"):

    logger.info(
        f"Pipeline started in {mode} mode"
    )

    # -----------------------------------
    # FULL ETL
    # -----------------------------------

    if mode == "full":

        df = fetch_sector_data()

        create_table()

        load_raw_data(df)

    # -----------------------------------
    # TRANSFORM LAYER
    # -----------------------------------

    elif mode == "transform":

        df = get_raw_data()

        quarterly_df = create_quarterly_metrics(df)

        yearly_df = create_yearly_metrics(df)

        load_quarterly_metrics(quarterly_df)

        load_yearly_metrics(yearly_df)

    # -----------------------------------
    # SQL ANALYTICS LAYER
    # -----------------------------------

    elif mode == "analytics":

        logger.info(
            "Starting analytics layer"
        )

        run_all_sql_files()

        logger.info(
            "Analytics layer completed"
        )

    else:

        raise ValueError("Invalid mode")

    logger.info("Pipeline completed")