-- =====================================
-- File: yoy_growth.sql
-- Purpose:
-- Calculate year-over-year growth
-- =====================================

DROP TABLE IF EXISTS yoy_growth;

CREATE TABLE yoy_growth AS

SELECT

    sector,

    date,

    year_close,

    LAG(year_close) OVER (
        PARTITION BY sector
        ORDER BY date
    ) AS previous_year_close,

    ROUND(
        (
            (
                (year_close - LAG(year_close) OVER (
                    PARTITION BY sector
                    ORDER BY date
                ))
                /
                LAG(year_close) OVER (
                    PARTITION BY sector
                    ORDER BY date
                )
            ) * 100
        )::NUMERIC,
        2
    ) AS yoy_growth_percent

FROM yearly_sector_metrics;