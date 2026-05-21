-- =====================================
-- File: moving_averages.sql
-- Purpose:
-- Calculate 2-quarter moving averages
-- =====================================

DROP TABLE IF EXISTS moving_averages;

CREATE TABLE moving_averages AS

SELECT

    sector,

    financial_year,

    financial_quarter,

    date,

    quarter_close,

    ROUND(

        (

            AVG(quarter_close) OVER (

                PARTITION BY sector

                ORDER BY date

                ROWS BETWEEN 1 PRECEDING
                AND CURRENT ROW

            )

        )::NUMERIC,

        2

    ) AS moving_avg_2q

FROM quarterly_sector_metrics

WHERE sector != 'NIFTY_50';