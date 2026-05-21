from analytics.volatility_analysis import (
    run_volatility_analysis
)

from analytics.quarterly_volatility import (
    run_quarterly_volatility_analysis
)

from analytics.rolling_returns import (
    run_rolling_returns
)

from analytics.sharpe_ratio import (
    run_sharpe_ratio
)

from analytics.quarterly_sharpe_ratio import (
    run_quarterly_sharpe_ratio
)

from analytics.drawdown_analysis import (
    run_quarterly_drawdown_analysis
)

from analytics.correlation_analysis import (
    run_correlation_analysis
)

from utils.logger import setup_logger


logger = setup_logger(
    "analytics_runner",
    "logs/advanced_analytics.log"
)


def run_all_advanced_analytics():
    logger.info(
        "\n"+"=" * 80
    )

    logger.info(
        "Starting advanced analytics pipeline"
    )

    # -----------------------------------
    # Long-Term / Support Analytics
    # -----------------------------------

    logger.info(
        "Running long-term volatility analysis"
    )

    run_volatility_analysis()

    logger.info(
        "Running long-term Sharpe ratio analysis"
    )

    run_sharpe_ratio()

    # -----------------------------------
    # Quarterly Fact-Table Analytics
    # -----------------------------------

    logger.info(
        "Running quarterly volatility analysis"
    )

    run_quarterly_volatility_analysis()

    logger.info(
        "Running rolling returns analysis"
    )

    run_rolling_returns()

    logger.info(
        "Running quarterly Sharpe ratio analysis"
    )

    run_quarterly_sharpe_ratio()

    logger.info(
        "Running quarterly drawdown analysis"
    )

    run_quarterly_drawdown_analysis()

    # -----------------------------------
    # Portfolio / Diversification Analytics
    # -----------------------------------

    logger.info(
        "Running sector correlation analysis"
    )

    run_correlation_analysis()

    logger.info(
        "Completed advanced analytics pipeline"
    )


if __name__ == "__main__":

    run_all_advanced_analytics()