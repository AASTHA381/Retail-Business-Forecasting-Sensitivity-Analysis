"""
Retail Business Forecasting & Sensitivity Analysis - Complete Demo
This script demonstrates the full functionality of the retail business analysis system.
"""

import pandas as pd
import numpy as np
from model import load_data, calculate_metrics, forecast_next_months, print_summary
from sensitivity import run_comprehensive_analysis
import matplotlib.pyplot as plt

# Set matplotlib backend for headless operation
plt.switch_backend('Agg')

def run_complete_analysis():
    """Run complete retail business analysis"""
    
    print("=" * 60)
    print("RETAIL BUSINESS FORECASTING & SENSITIVITY ANALYSIS")
    print("=" * 60)
    print("This demo showcases:")
    print("• Financial forecasting based on historical data")
    print("• Comprehensive sensitivity analysis")
    print("• Scenario planning for strategic decisions")
    print("=" * 60)
    
    # 1. Load and validate data
    print("\n1. LOADING HISTORICAL DATA")
    print("-" * 30)
    data = load_data()
    if data is None:
        print("ERROR: Cannot proceed without data")
        return
    
    # 2. Calculate baseline metrics
    print("\n2. BASELINE FINANCIAL ANALYSIS")
    print("-" * 30)
    baseline_data = calculate_metrics(data)
    
    # Key metrics summary
    total_revenue = baseline_data['Revenue'].sum()
    total_cost = baseline_data['Total_Cost'].sum()
    total_profit = baseline_data['Gross_Profit'].sum()
    avg_margin = baseline_data['Profit_Margin'].mean()
    
    print(f"Period: {baseline_data['Month'].iloc[0]} to {baseline_data['Month'].iloc[-1]}")
    print(f"Total Revenue: ${total_revenue:,.0f}")
    print(f"Total Costs: ${total_cost:,.0f}")
    print(f"Total Profit: ${total_profit:,.0f}")
    print(f"Average Profit Margin: {avg_margin:.1f}%")
    print(f"Return on Revenue: {(total_profit/total_revenue)*100:.1f}%")
    
    # 3. Generate forecasts
    print("\n3. FINANCIAL FORECASTING")
    print("-" * 30)
    forecast_data = forecast_next_months(baseline_data, 3)
    print_summary(forecast_data, "3-Month Forecast")
    
    # Forecast insights
    forecast_revenue = forecast_data['Revenue'].sum()
    forecast_profit = forecast_data['Gross_Profit'].sum()
    growth_rate = ((forecast_revenue / total_revenue) - 1) * 100 * 4  # Annualized
    
    print(f"\nFORECAST INSIGHTS:")
    print(f"• Projected quarterly revenue: ${forecast_revenue:,.0f}")
    print(f"• Projected quarterly profit: ${forecast_profit:,.0f}")
    print(f"• Implied annual growth rate: {growth_rate:.1f}%")
    
    # 4. Sensitivity Analysis
    print("\n4. SENSITIVITY ANALYSIS")
    print("-" * 30)
    price_results, demand_results, cost_results = run_comprehensive_analysis(data)
    
    # 5. Strategic Recommendations
    print("\n5. STRATEGIC RECOMMENDATIONS")
    print("-" * 30)
    
    # Find best and worst scenarios
    best_price_scenario = max(price_results.items(), key=lambda x: x[1]['Total_Profit'])
    worst_price_scenario = min(price_results.items(), key=lambda x: x[1]['Total_Profit'])
    
    best_demand_scenario = max(demand_results.items(), key=lambda x: x[1]['Total_Profit'])
    worst_demand_scenario = min(demand_results.items(), key=lambda x: x[1]['Total_Profit'])
    
    print("PRICING STRATEGY:")
    print(f"• Best case (+20% price): ${best_price_scenario[1]['Total_Profit']:,.0f} profit")
    print(f"• Worst case (-10% price): ${worst_price_scenario[1]['Total_Profit']:,.0f} profit")
    print(f"• Price elasticity impact: ${best_price_scenario[1]['Total_Profit'] - worst_price_scenario[1]['Total_Profit']:,.0f}")
    
    print("\nDEMAND MANAGEMENT:")
    print(f"• Best case (+30% demand): ${best_demand_scenario[1]['Total_Profit']:,.0f} profit")
    print(f"• Worst case (-20% demand): ${worst_demand_scenario[1]['Total_Profit']:,.0f} profit")
    print(f"• Volume leverage effect: ${best_demand_scenario[1]['Total_Profit'] - worst_demand_scenario[1]['Total_Profit']:,.0f}")
    
    # 6. Risk Assessment
    print("\n6. RISK ASSESSMENT")
    print("-" * 30)
    
    # Calculate coefficient of variation for different scenarios
    price_profits = [result['Total_Profit'] for result in price_results.values()]
    demand_profits = [result['Total_Profit'] for result in demand_results.values()]
    cost_profits = [result['Total_Profit'] for result in cost_results.values()]
    
    price_cv = np.std(price_profits) / np.mean(price_profits)
    demand_cv = np.std(demand_profits) / np.mean(demand_profits)
    cost_cv = np.std(cost_profits) / np.mean(cost_profits)
    
    print("VOLATILITY ANALYSIS (Coefficient of Variation):")
    print(f"• Price sensitivity: {price_cv:.2f} - {'HIGH' if price_cv > 0.2 else 'MODERATE' if price_cv > 0.1 else 'LOW'} risk")
    print(f"• Demand sensitivity: {demand_cv:.2f} - {'HIGH' if demand_cv > 0.2 else 'MODERATE' if demand_cv > 0.1 else 'LOW'} risk")
    print(f"• Cost sensitivity: {cost_cv:.2f} - {'HIGH' if cost_cv > 0.2 else 'MODERATE' if cost_cv > 0.1 else 'LOW'} risk")
    
    # 7. Action Items
    print("\n7. RECOMMENDED ACTIONS")
    print("-" * 30)
    print("IMMEDIATE (0-3 months):")
    print("• Monitor demand patterns closely")
    print("• Test price optimization in select markets")
    print("• Implement cost control measures")
    
    print("\nMEDIUM-TERM (3-12 months):")
    print("• Develop demand forecasting models")
    print("• Negotiate better supplier terms")
    print("• Expand high-margin product lines")
    
    print("\nLONG-TERM (12+ months):")
    print("• Invest in demand generation")
    print("• Consider vertical integration")
    print("• Explore new market segments")
    
    # 8. Save results
    print("\n8. SAVING RESULTS")
    print("-" * 30)
    
    # Combine all data
    combined_data = pd.concat([baseline_data, forecast_data], ignore_index=True)
    combined_data.to_csv('data/complete_analysis.csv', index=False)
    
    # Save sensitivity results
    sensitivity_summary = pd.DataFrame({
        'Scenario_Type': ['Price'] * len(price_results) + ['Demand'] * len(demand_results) + ['Cost'] * len(cost_results),
        'Change': list(price_results.keys()) + list(demand_results.keys()) + list(cost_results.keys()),
        'Total_Profit': [r['Total_Profit'] for r in price_results.values()] + 
                       [r['Total_Profit'] for r in demand_results.values()] + 
                       [r['Total_Profit'] for r in cost_results.values()],
        'Profit_Change': [r['Profit_Change'] for r in price_results.values()] + 
                        [r['Profit_Change'] for r in demand_results.values()] + 
                        [r['Profit_Change'] for r in cost_results.values()]
    })
    sensitivity_summary.to_csv('data/sensitivity_results.csv', index=False)
    
    print("✓ Complete analysis saved to 'data/complete_analysis.csv'")
    print("✓ Sensitivity results saved to 'data/sensitivity_results.csv'")
    
    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE!")
    print("=" * 60)
    print("Use these insights to make data-driven business decisions.")
    print("Review the saved files for detailed results.")

if __name__ == "__main__":
    run_complete_analysis()