-- =====================================
-- File: top_volume_sectors.sql
-- Purpose:
-- Rank sectors by traded volume
-- =====================================

DROP TABLE IF EXISTS top_volume_sectors;

CREATE TABLE top_volume_sectors AS

SELECT

    sector,

    SUM(total_volume) AS overall_volume,

    RANK() OVER (
        ORDER BY SUM(total_volume) DESC
    ) AS volume_rank

FROM yearly_sector_metrics

GROUP BY sector;