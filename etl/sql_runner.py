import os
import logging
from sqlalchemy import text
from config import engine


# -----------------------------------
# Analytics Logger
# -----------------------------------

analytics_logger = logging.getLogger("analytics_logger")

handler = logging.FileHandler(
    "logs/analytics.log"
)

formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)

handler.setFormatter(formatter)

analytics_logger.addHandler(handler)

analytics_logger.setLevel(logging.INFO)


# -----------------------------------
# Run All SQL Files
# -----------------------------------

def run_all_sql_files():

    sql_folder = "sql"

    sql_files = sorted([
        file for file in os.listdir(sql_folder)
        if file.endswith(".sql")
    ])

    analytics_logger.info(
        "Starting SQL analytics execution"
    )

    for sql_file in sql_files:

        file_path = os.path.join(
            sql_folder,
            sql_file
        )

        analytics_logger.info(
            f"Running SQL file: {sql_file}"
        )

        try:

            with open(file_path, "r") as file:
                query = file.read()

            with engine.connect() as conn:

                conn.execute(text(query))

                conn.commit()

            analytics_logger.info(
                f"Successfully completed: {sql_file}"
            )

        except Exception as e:

            analytics_logger.error(
                f"Error in {sql_file}: {e}"
            )

    analytics_logger.info(
        "Completed SQL analytics execution"
    )