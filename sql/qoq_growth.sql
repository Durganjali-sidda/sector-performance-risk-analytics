-- =====================================
-- File: qoq_growth.sql
-- Purpose:
-- Calculate quarter-over-quarter growth
-- =====================================

DROP TABLE IF EXISTS qoq_growth;

CREATE TABLE qoq_growth AS

SELECT

    sector,

    date,

    financial_year,

    financial_quarter,

    quarter_close,

    LAG(quarter_close) OVER (

        PARTITION BY sector

        ORDER BY date

    ) AS previous_quarter_close,

    ROUND(

        (

            (

                quarter_close

                -

                LAG(quarter_close) OVER (

                    PARTITION BY sector

                    ORDER BY date

                )

            )

            /

            LAG(quarter_close) OVER (

                PARTITION BY sector

                ORDER BY date

            )

            * 100

        )::NUMERIC,

        2

    ) AS qoq_growth_percent

FROM quarterly_sector_metrics

WHERE sector != 'NIFTY_50';