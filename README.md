# Retail Business Forecasting & Sensitivity Analysis

This project models a retail chain's income, costs, and profit, and performs comprehensive sensitivity analysis for strategic scenario planning. It demonstrates how real-world companies use data to make decisions under uncertain conditions.

## Features
- **Financial Forecasting**: Predict future revenue, costs, and profit based on historical trends
- **Sensitivity Analysis**: Test multiple scenarios (price changes, demand shifts, cost variations)
- **Strategic Insights**: Generate actionable recommendations based on data analysis
- **Comprehensive Reporting**: Detailed analysis with risk assessment and strategic planning
- **Visualization**: Charts and graphs for better data interpretation

## Project Structure
```
pprj/
├── data/
│   ├── sample_data.csv          # Historical sales data
│   ├── forecast_output.csv      # Generated forecasts
│   ├── complete_analysis.csv    # Full analysis results
│   └── sensitivity_results.csv  # Sensitivity analysis results
├── model.py                     # Main forecasting engine
├── sensitivity.py               # Scenario analysis functions
├── visualize.py                 # Chart generation
├── demo.py                      # Complete analysis demo
└── requirements.txt             # Python dependencies
```

## How to Use
1. **Install dependencies**: `pip install -r requirements.txt`
2. **Run individual components**:
   - `python model.py` - Generate forecasts
   - `python sensitivity.py` - Test scenarios
   - `python visualize_test.py` - Create charts
3. **Run complete analysis**: `python demo.py`

## Requirements
- Python 3.x
- pandas >= 1.3.0
- numpy >= 1.21.0
- matplotlib >= 3.4.0

## Sample Output

When you run `python demo.py`, you'll get comprehensive analysis like this:

```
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

4. SENSITIVITY ANALYSIS
------------------------------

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
```

## Key Business Insights

This analysis demonstrates:

1. **Price Sensitivity**: Price changes have the highest impact on profitability
2. **Demand Leverage**: Volume changes directly affect total revenue and profit
3. **Cost Control**: Cost increases significantly reduce profitability
4. **Risk Assessment**: Price volatility represents the highest business risk
5. **Strategic Planning**: Data-driven recommendations for short and long-term actions

## Educational Value

Perfect for understanding:
- Financial modeling techniques
- Sensitivity analysis methodology
- Business scenario planning
- Data-driven decision making
- Risk assessment frameworks

## Customization

Easily modify for different business models by:
- Updating the sample data in `data/sample_data.csv`
- Adjusting scenario ranges in sensitivity analysis
- Adding new metrics or KPIs
- Incorporating seasonal factors or market trends



<img width="1833" height="1212" alt="image" src="https://github.com/user-attachments/assets/a618ec36-269f-4a98-8cb5-0744714ad2a3" />
<img width="1836" height="618" alt="image" src="https://github.com/user-attachments/assets/a974dea3-e277-4348-a24d-a2ede9a1ec7d" />

