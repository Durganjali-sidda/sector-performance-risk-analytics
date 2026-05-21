# Quarterly Volatility Analysis

## Objective

Analyze quarterly sector volatility patterns to understand sector-wise risk behavior and identify stable versus highly fluctuating sectors.

---

# Metric Used

- rolling_4q_volatility

This metric measures rolling four-quarter volatility based on quarterly returns.

Higher volatility indicates:
- unstable returns
- larger price fluctuations
- higher investment risk

Lower volatility indicates:
- stable performance
- consistent quarterly movement
- lower risk exposure

---

# Selected Visualizations

## 1. Average Quarterly Volatility by Sector

![Sector Volatility](../charts/sector_volatility_comparison.png)

### Key Findings

- REALTY sector demonstrated the highest volatility among all sectors.
- METAL and IT sectors also showed elevated risk levels.
- PHARMA and INFRA sectors remained comparatively stable.

### Business Interpretation

Higher-return sectors often exhibited higher volatility, indicating stronger risk-return tradeoffs.

REALTY and METAL sectors may provide aggressive returns but expose investors to larger fluctuations.

Defensive sectors such as PHARMA and INFRA showed more stable quarterly behavior.

---

## 2. Average Volatility by Financial Quarter

![Quarter Volatility](../charts/quarter_volatility_pattern.png)

### Key Findings

- Volatility levels remained relatively similar across financial quarters.
- No single quarter consistently dominated overall market instability.

### Business Interpretation

Unlike quarterly growth patterns, sector risk appears evenly distributed across financial quarters.

This suggests that market instability is more sector-driven than season-driven.

---

## 3. Sector Volatility Heatmap

![Volatility Heatmap](../charts/sector_volatility_heatmap.png)

### Key Findings

- REALTY maintained consistently high volatility across multiple quarters.
- METAL sector also exhibited persistent elevated risk.
- PHARMA displayed the lowest overall volatility intensity.
- IT volatility fluctuated noticeably between quarters.

### Business Interpretation

The heatmap reveals structural sector risk behavior across financial quarters.

Aggressive sectors maintained consistently higher instability, while defensive sectors preserved lower volatility profiles.

This visualization is highly valuable for portfolio diversification and sector risk monitoring.

---

# Dashboard Relevance

Recommended dashboard KPIs:
- Rolling 4Q Volatility
- Sector Risk Ranking
- Quarterly Risk Heatmap

Recommended dashboard visuals:
- Sector Volatility Comparison
- Volatility Heatmap

---

# Final Conclusion

The volatility analysis revealed significant differences in sector stability.

REALTY and METAL sectors demonstrated aggressive but unstable behavior, while PHARMA and INFRA sectors showed stronger stability.

Volatility patterns appeared more sector-dependent than quarter-dependent, indicating persistent structural differences in sector risk profiles.