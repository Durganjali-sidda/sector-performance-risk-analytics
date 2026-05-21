import yfinance as yf
import pandas as pd
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

# -------------------------------
# Sector Mapping (Clean + Valid)
# -------------------------------
SECTORS = {
    "NIFTY_50": "^NSEI",
    "BANK": "^NSEBANK",
    "IT": "^CNXIT",
    "FMCG": "^CNXFMCG",
    "AUTO": "^CNXAUTO",
    "PHARMA": "^CNXPHARMA",
    "METAL": "^CNXMETAL",
    "ENERGY": "^CNXENERGY",
    "REALTY": "^CNXREALTY",
    "INFRA": "^CNXINFRA"
}

# -------------------------------
# Extract Function
# -------------------------------
def fetch_sector_data(years=5):
    """
    Fetch raw historical sector data from yfinance
    Returns a clean DataFrame
    """

    logger.info("Starting extraction")

    end_date =  "2026-03-31"
    start_date = "2021-04-01"

    all_data = []

    for sector, ticker in SECTORS.items():
        try:
            logger.info(f"Fetching {sector}")

            # Download ONE ticker at a time (important)
            data = yf.download(ticker, start=start_date, end=end_date)

            if data.empty:
                logger.warning(f"No data for {sector}")
                continue

            # -------------------------------
            # Fix MultiIndex (critical fix)
            # -------------------------------
            if isinstance(data.columns, pd.MultiIndex):
                data.columns = data.columns.get_level_values(0)

            # -------------------------------
            # Keep required columns
            # -------------------------------
            data = data[['Open', 'High', 'Low', 'Close', 'Volume']].copy()

            # Add Sector column
            data['Sector'] = sector

            # Reset index (Date column)
            data.reset_index(inplace=True)
            data.columns.name = None

            all_data.append(data)

        except Exception as e:
            logger.error(f"Error fetching {sector}: {e}")

    if not all_data:
        logger.error("No data fetched")
        return pd.DataFrame()

    # Combine all sectors
    final_df = pd.concat(all_data, ignore_index=True)

    logger.info(f"Extraction complete: {len(final_df)} rows")

    return final_df