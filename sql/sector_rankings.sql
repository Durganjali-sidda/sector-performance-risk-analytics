-- =====================================
-- File: sector_rankings.sql
-- Purpose:
-- Quarterly Sector Rankings
-- =====================================

DROP TABLE IF EXISTS sector_rankings;

CREATE TABLE sector_rankings AS

SELECT

    sector,

    date,

    financial_year,

    financial_quarter,

    avg_close,

    RANK() OVER (

        PARTITION BY financial_year,
                     financial_quarter

        ORDER BY avg_close DESC

    ) AS sector_rank

FROM quarterly_sector_metrics

WHERE sector != 'NIFTY_50';
