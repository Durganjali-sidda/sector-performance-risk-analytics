from etl.pipeline import run_pipeline
import logging

logging.basicConfig(
    filename="logs/etl.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

if __name__ == "__main__":

    logging.info(
        "\n" + "=" * 60
    )
    
    run_pipeline(mode="analytics")   # change here ONLY if needed