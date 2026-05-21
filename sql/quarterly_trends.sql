-- =====================================
-- File: quarterly_trends.sql
-- Purpose:
-- Analyze quarterly rolling trends
-- =====================================

DROP TABLE IF EXISTS quarterly_trends;

CREATE TABLE quarterly_trends AS

SELECT

    sector,

    financial_year,

    financial_quarter,

    date,

    quarter_close,

    ROUND(

        (

            AVG(avg_close) OVER (

                PARTITION BY sector

                ORDER BY date

                ROWS BETWEEN 3 PRECEDING
                AND CURRENT ROW

            )

        )::NUMERIC,

        2

    ) AS rolling_4q_avg

FROM quarterly_sector_metrics

WHERE sector != 'NIFTY_50';