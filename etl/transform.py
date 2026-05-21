import pandas as pd
import logging

from config import engine


logger = logging.getLogger(__name__)


# -----------------------------------
# Read Raw Data from PostgreSQL
# -----------------------------------

def get_raw_data():

    logger.info(
        "Reading raw sector data from DB"
    )

    query = """
    SELECT *
    FROM raw_sector_data
    """

    df = pd.read_sql(
        query,
        engine
    )

    df['date'] = pd.to_datetime(
        df['date']
    )

    # IMPORTANT
    # Ensure proper ordering
    df = df.sort_values(
        ['sector', 'date']
    )

    return df


# -----------------------------------
# Quarterly Transformation
# -----------------------------------

def create_quarterly_metrics(df):

    logger.info(
        "Creating quarterly metrics"
    )

    df = df.copy()

    df.set_index(
        'date',
        inplace=True
    )

    quarterly_df = (

        df.groupby('sector')
          .resample('QE')
          .agg({

              'open': 'first',

              'high': 'max',

              'low': 'min',

              'close': ['last', 'mean'],

              'volume': 'sum'

          })

    )

    # -----------------------------------
    # Flatten Column Names
    # -----------------------------------

    quarterly_df.columns = [

        'quarter_open',

        'quarter_high',

        'quarter_low',

        'quarter_close',

        'avg_close',

        'total_volume'

    ]

    quarterly_df = quarterly_df.reset_index()

    # -----------------------------------
    # Financial Year
    # -----------------------------------

    quarterly_df['financial_year'] = (

        quarterly_df['date']
        .apply(

            lambda x:

            f"FY{x.year}-{str(x.year + 1)[-2:]}"
            if x.month >= 4

            else

            f"FY{x.year - 1}-{str(x.year)[-2:]}"

        )

    )

    # -----------------------------------
    # Financial Quarter
    # -----------------------------------

    quarterly_df['financial_quarter'] = (

        quarterly_df['date']
        .dt.month
        .map({

            6: 'Q1',

            9: 'Q2',

            12: 'Q3',

            3: 'Q4'

        })

    )

    # -----------------------------------
    # Quarter Ending Month
    # -----------------------------------

    quarterly_df['month_name'] = (

        quarterly_df['date']
        .dt.strftime('%b')

    )

    logger.info(
        "Quarterly metrics created"
    )

    return quarterly_df


# -----------------------------------
# Yearly Transformation
# -----------------------------------

def create_yearly_metrics(df):

    logger.info(
        "Creating yearly metrics"
    )

    df = df.copy()

    df.set_index(
        'date',
        inplace=True
    )

    yearly_df = (

        df.groupby('sector')
          .resample('YE')
          .agg({

              'open': 'first',

              'high': 'max',

              'low': 'min',

              'close': ['last', 'mean'],

              'volume': 'sum'

          })

    )

    # -----------------------------------
    # Flatten Column Names
    # -----------------------------------

    yearly_df.columns = [

        'year_open',

        'year_high',

        'year_low',

        'year_close',

        'avg_close',

        'total_volume'

    ]

    yearly_df = yearly_df.reset_index()

    # -----------------------------------
    # Remove Incomplete Current Year
    # -----------------------------------

    current_year = pd.Timestamp.today().year

    yearly_df = yearly_df[

        yearly_df['date'].dt.year < current_year

    ]

    # -----------------------------------
    # Financial Year ONLY
    # -----------------------------------

    yearly_df['financial_year'] = (

        yearly_df['date']
        .apply(

            lambda x:

            f"FY{x.year}-{str(x.year + 1)[-2:]}"
            if x.month >= 4

            else

            f"FY{x.year - 1}-{str(x.year)[-2:]}"

        )

    )

    logger.info(
        "Yearly metrics created"
    )

    return yearly_df