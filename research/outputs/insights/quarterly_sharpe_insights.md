# Quarterly Sharpe Ratio Analysis

## Objective

Analyze sector-wise Sharpe ratios to evaluate risk-adjusted performance across sectors and financial quarters.

---

# Metric Used

- rolling_4q_sharpe_ratio

Sharpe Ratio measures return generated per unit of risk.

Higher Sharpe Ratio indicates:
- better risk-adjusted performance
- efficient returns relative to volatility

Lower Sharpe Ratio indicates:
- weaker efficiency
- lower return quality relative to risk

---

# Selected Visualizations

## 1. Average Sharpe Ratio by Sector

![Sector Sharpe](../charts/sector_sharpe_comparison.png)

### Key Findings

- AUTO and INFRA sectors achieved the highest Sharpe Ratios.
- PHARMA and METAL also demonstrated relatively strong risk-adjusted performance.
- IT and FMCG sectors produced weaker Sharpe Ratios.

### Business Interpretation

AUTO and INFRA sectors delivered more efficient returns relative to the level of risk taken.

Despite strong raw returns in some sectors, higher volatility reduced overall Sharpe efficiency.

Lower Sharpe sectors generated weaker return quality relative to their risk exposure.

---

## 2. Average Sharpe Ratio by Financial Quarter

![Quarter Sharpe](../charts/quarter_sharpe_pattern.png)

### Key Findings

- Q1 and Q4 demonstrated stronger average Sharpe Ratios.
- Q2 and Q3 showed comparatively weaker risk-adjusted efficiency.

### Business Interpretation

Certain financial quarters generated more efficient return-risk balance across sectors.

This indicates that both return performance and risk stability vary across financial periods.

---

## 3. Sector Sharpe Ratio Heatmap

![Sharpe Heatmap](../charts/sector_sharpe_heatmap.png)

### Key Findings

- AUTO and INFRA maintained consistently strong Sharpe Ratios across quarters.
- PHARMA displayed exceptionally strong Sharpe performance during Q4.
- IT sector showed relatively weak Sharpe efficiency across multiple quarters.
- REALTY produced moderate Sharpe values despite higher raw returns.

### Business Interpretation

The heatmap highlights sector efficiency patterns over time.

Some high-return sectors failed to maintain strong risk-adjusted efficiency because of elevated volatility.

Stable sectors with moderate returns often achieved superior Sharpe performance.

This visualization is highly valuable for identifying balanced investment opportunities.

---

# Dashboard Relevance

Recommended dashboard KPIs:
- Rolling 4Q Sharpe Ratio
- Sector Efficiency Ranking
- Risk-Adjusted Performance Heatmap

Recommended dashboard visuals:
- Sector Sharpe Comparison
- Sharpe Ratio Heatmap

---

# Final Conclusion

The Sharpe Ratio analysis revealed major differences in return efficiency across sectors.

AUTO and INFRA sectors generated the strongest balance between returns and risk, while high-volatility sectors experienced reduced Sharpe efficiency despite strong raw returns.

The analysis demonstrates the importance of evaluating both return and stability simultaneously during sector selection.