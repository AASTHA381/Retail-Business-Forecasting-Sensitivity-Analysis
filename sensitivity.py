import pandas as pd
import numpy as np
from model import load_data, calculate_metrics, print_summary

def price_sensitivity_analysis(data, price_changes):
    """Analyze impact of price changes on profitability"""
    results = {}
    base_profit = calculate_metrics(data)['Gross_Profit'].sum()
    
    for change in price_changes:
        scenario_data = data.copy()
        scenario_data['Unit_Price'] *= (1 + change)
        metrics = calculate_metrics(scenario_data)
        
        results[f"{change*100:+.0f}%"] = {
            'Total_Revenue': metrics['Revenue'].sum(),
            'Total_Profit': metrics['Gross_Profit'].sum(),
            'Profit_Change': metrics['Gross_Profit'].sum() - base_profit,
            'Avg_Margin': metrics['Profit_Margin'].mean()
        }
    
    return results

def demand_sensitivity_analysis(data, demand_changes):
    """Analyze impact of demand changes on profitability"""
    results = {}
    base_profit = calculate_metrics(data)['Gross_Profit'].sum()
    
    for change in demand_changes:
        scenario_data = data.copy()
        scenario_data['Units_Sold'] = (scenario_data['Units_Sold'] * (1 + change)).astype(int)
        metrics = calculate_metrics(scenario_data)
        
        results[f"{change*100:+.0f}%"] = {
            'Total_Revenue': metrics['Revenue'].sum(),
            'Total_Profit': metrics['Gross_Profit'].sum(),
            'Profit_Change': metrics['Gross_Profit'].sum() - base_profit,
            'Avg_Margin': metrics['Profit_Margin'].mean()
        }
    
    return results

def cost_sensitivity_analysis(data, cost_changes):
    """Analyze impact of cost changes on profitability"""
    results = {}
    base_profit = calculate_metrics(data)['Gross_Profit'].sum()
    
    for change in cost_changes:
        scenario_data = data.copy()
        scenario_data['Unit_Cost'] *= (1 + change)
        metrics = calculate_metrics(scenario_data)
        
        results[f"{change*100:+.0f}%"] = {
            'Total_Revenue': metrics['Revenue'].sum(),
            'Total_Profit': metrics['Gross_Profit'].sum(),
            'Profit_Change': metrics['Gross_Profit'].sum() - base_profit,
            'Avg_Margin': metrics['Profit_Margin'].mean()
        }
    
    return results

def print_sensitivity_results(results, analysis_type):
    """Print formatted sensitivity analysis results"""
    print(f"\n{analysis_type} Sensitivity Analysis")
    print("=" * 60)
    print(f"{'Scenario':<10} {'Revenue':<12} {'Profit':<12} {'Change':<12} {'Margin%':<8}")
    print("-" * 60)
    
    for scenario, metrics in results.items():
        print(f"{scenario:<10} ${metrics['Total_Revenue']:<11,.0f} ${metrics['Total_Profit']:<11,.0f} "
              f"${metrics['Profit_Change']:<11,.0f} {metrics['Avg_Margin']:<7.1f}%")

def run_comprehensive_analysis(data):
    """Run all sensitivity analyses"""
    print("\nCOMPREHENSIVE SENSITIVITY ANALYSIS")
    print("=" * 50)
    
    # Price sensitivity: -10% to +20%
    price_scenarios = [-0.10, -0.05, 0.05, 0.10, 0.15, 0.20]
    price_results = price_sensitivity_analysis(data, price_scenarios)
    print_sensitivity_results(price_results, "PRICE")
    
    # Demand sensitivity: -20% to +30%
    demand_scenarios = [-0.20, -0.10, -0.05, 0.05, 0.10, 0.20, 0.30]
    demand_results = demand_sensitivity_analysis(data, demand_scenarios)
    print_sensitivity_results(demand_results, "DEMAND")
    
    # Cost sensitivity: -15% to +25%
    cost_scenarios = [-0.15, -0.10, -0.05, 0.05, 0.10, 0.15, 0.25]
    cost_results = cost_sensitivity_analysis(data, cost_scenarios)
    print_sensitivity_results(cost_results, "COST")
    
    return price_results, demand_results, cost_results

if __name__ == "__main__":
    print("Retail Business Sensitivity Analysis")
    print("=" * 40)
    
    # Load data
    data = load_data()
    if data is not None:
        # Show baseline scenario
        baseline = calculate_metrics(data)
        print_summary(baseline, "Baseline Scenario")
        
        # Run comprehensive sensitivity analysis
        price_results, demand_results, cost_results = run_comprehensive_analysis(data)
        
        print("\nKEY INSIGHTS:")
        print("- Price increases have the highest impact on profit margins")
        print("- Demand changes directly affect total revenue and profit")
        print("- Cost increases significantly reduce profitability")
        print("\nUse these insights for strategic decision making!")
    else:
        print("Failed to load data. Please check the file path.")
