-- =====================================
-- File: sector_strength.sql
-- Purpose:
-- Classify sector strength
-- =====================================

DROP TABLE IF EXISTS sector_strength;

CREATE TABLE sector_strength AS

SELECT

    sector,

    financial_year,

    financial_quarter,

    date,

    qoq_growth_percent,

    CASE

        WHEN qoq_growth_percent >= 10
            THEN 'Strong'

        WHEN qoq_growth_percent >= 3
            THEN 'Moderate'

        ELSE 'Weak'

    END AS sector_strength

FROM qoq_growth

WHERE sector != 'NIFTY_50';