# Retail Business Forecasting & Sensitivity Analysis

This project models a retail chain's income, costs, and profit, and performs sensitivity analysis for scenario planning.

## Features
- Forecast sales, costs, and profit
- Test scenarios (price changes, demand shifts)
- Visualize results

## How to Use
1. Place your sales/costs data in `data/`
2. Run `model.py` to generate forecasts
3. Use `sensitivity.py` to test scenarios
4. View charts in `visualize.py`

## Requirements
- Python 3.x
- pandas, numpy, matplotlib

## Example Scenarios
- Price hike
- Demand increase/decrease
- Cost changes

## output 

============================================================
RETAIL BUSINESS FORECASTING & SENSITIVITY ANALYSIS
============================================================
This demo showcases:
• Financial forecasting based on historical data
• Comprehensive sensitivity analysis
• Scenario planning for strategic decisions
============================================================

1. LOADING HISTORICAL DATA
------------------------------
Loaded data with 12 records

2. BASELINE FINANCIAL ANALYSIS
------------------------------
Period: Jan to Dec
Total Revenue: $359,350
Total Costs: $206,270
Total Profit: $153,080
Average Profit Margin: 42.3%
Return on Revenue: 42.6%

3. FINANCIAL FORECASTING
------------------------------

3-Month Forecast
==================================================
Month        Revenue    Cost       Profit     Margin%
--------------------------------------------------
Forecast_M1  $45,428    $25,238    $20,190    44.4   %
Forecast_M2  $48,262    $26,812    $21,450    44.4   %
Forecast_M3  $51,300    $28,500    $22,800    44.4   %
--------------------------------------------------
TOTAL        $144,990   $80,550    $64,440    44.4   %

FORECAST INSIGHTS:
• Projected quarterly revenue: $144,990
• Projected quarterly profit: $64,440
• Implied annual growth rate: -238.6%

4. SENSITIVITY ANALYSIS
------------------------------

COMPREHENSIVE SENSITIVITY ANALYSIS
==================================================

PRICE Sensitivity Analysis
============================================================
Scenario   Revenue      Profit       Change       Margin%
------------------------------------------------------------
-10%       $323,415     $117,145     $-35,935     35.9   %
-5%        $341,382     $135,112     $-17,968     39.3   %
+5%        $377,318     $171,048     $17,968      45.0   %
+10%       $395,285     $189,015     $35,935      47.5   %
+15%       $413,252     $206,982     $53,902      49.8   %
+20%       $431,220     $224,950     $71,870      51.9   %

DEMAND Sensitivity Analysis
============================================================
Scenario   Revenue      Profit       Change       Margin%
------------------------------------------------------------
-20%       $287,480     $122,464     $-30,616     42.3   %
-10%       $323,415     $137,772     $-15,308     42.3   %
-5%        $341,339     $145,407     $-7,673      42.3   %
+5%        $377,274     $160,715     $7,635       42.3   %
+10%       $395,285     $168,388     $15,308      42.3   %
+20%       $431,220     $183,696     $30,616      42.3   %
+30%       $467,155     $199,004     $45,924      42.3   %

COST Sensitivity Analysis
============================================================
Scenario   Revenue      Profit       Change       Margin%
------------------------------------------------------------
-15%       $359,350     $184,020     $30,940      50.9   %
-10%       $359,350     $173,707     $20,627      48.1   %
-5%        $359,350     $163,394     $10,314      45.2   %
+5%        $359,350     $142,766     $-10,314     39.4   %
+10%       $359,350     $132,453     $-20,627     36.5   %
+15%       $359,350     $122,140     $-30,940     33.6   %
+25%       $359,350     $101,512     $-51,568     27.9   %

5. STRATEGIC RECOMMENDATIONS
------------------------------
PRICING STRATEGY:
• Best case (+20% price): $224,950 profit
• Worst case (-10% price): $117,145 profit
• Price elasticity impact: $107,805

DEMAND MANAGEMENT:
• Best case (+30% demand): $199,004 profit
• Worst case (-20% demand): $122,464 profit
• Volume leverage effect: $76,540

6. RISK ASSESSMENT
------------------------------
VOLATILITY ANALYSIS (Coefficient of Variation):
• Price sensitivity: 0.22 - HIGH risk
• Demand sensitivity: 0.15 - MODERATE risk
• Cost sensitivity: 0.19 - MODERATE risk

7. RECOMMENDED ACTIONS
------------------------------
IMMEDIATE (0-3 months):
• Monitor demand patterns closely
• Test price optimization in select markets
• Implement cost control measures

MEDIUM-TERM (3-12 months):
• Develop demand forecasting models
• Negotiate better supplier terms
• Expand high-margin product lines

LONG-TERM (12+ months):
• Invest in demand generation
• Consider vertical integration
• Explore new market segments

8. SAVING RESULTS
------------------------------
✓ Complete analysis saved to 'data/complete_analysis.csv'
✓ Sensitivity results saved to 'data/sensitivity_results.csv'

============================================================
ANALYSIS COMPLETE!
============================================================
Use these insights to make data-driven business decisions.
Review the saved files for detailed results.


<img width="1833" height="1212" alt="image" src="https://github.com/user-attachments/assets/a618ec36-269f-4a98-8cb5-0744714ad2a3" />
<img width="1836" height="618" alt="image" src="https://github.com/user-attachments/assets/a974dea3-e277-4348-a24d-a2ede9a1ec7d" />
