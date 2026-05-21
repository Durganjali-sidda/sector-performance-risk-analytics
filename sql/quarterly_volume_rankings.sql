-- =====================================
-- File: quarterly_volume_rankings.sql
-- Purpose:
-- Rank sectors by quarterly traded volume
-- =====================================

DROP TABLE IF EXISTS quarterly_volume_rankings;

CREATE TABLE quarterly_volume_rankings AS

SELECT

    sector,

    financial_year,

    financial_quarter,

    date,

    total_volume,

    RANK() OVER (

        PARTITION BY financial_year,
                     financial_quarter

        ORDER BY total_volume DESC

    ) AS volume_rank

FROM quarterly_sector_metrics

WHERE sector != 'NIFTY_50';