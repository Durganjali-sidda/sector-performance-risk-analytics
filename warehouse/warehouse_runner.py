from warehouse.dimensions import (
    create_dim_sector,
    create_dim_date
)

from warehouse.fact_sector_quarterly_performance import (
    create_fact_sector_quarterly_performance
)

from utils.logger import setup_logger


logger = setup_logger(
    "warehouse_runner",
    "logs/warehouse.log"
)


def run_warehouse_pipeline():

    logger.info(
        "Starting warehouse pipeline"
    )

    create_dim_sector()

    create_dim_date()

    create_fact_sector_quarterly_performance()

    logger.info(
        "Completed warehouse pipeline"
    )


if __name__ == "__main__":

    run_warehouse_pipeline()