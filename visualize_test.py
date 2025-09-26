import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from model import load_data, calculate_metrics
from sensitivity import price_sensitivity_analysis, demand_sensitivity_analysis, cost_sensitivity_analysis

# Set matplotlib to use non-interactive backend for testing
plt.switch_backend('Agg')

def plot_financial_overview(data, title="Financial Overview", save_path=None):
    """Create comprehensive financial overview charts"""
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle(title, fontsize=16, fontweight='bold')
    
    # Revenue, Cost, and Profit trend
    ax1.plot(data['Month'], data['Revenue'], marker='o', linewidth=2, label='Revenue', color='green')
    ax1.plot(data['Month'], data['Total_Cost'], marker='s', linewidth=2, label='Cost', color='red')
    ax1.plot(data['Month'], data['Gross_Profit'], marker='^', linewidth=2, label='Profit', color='blue')
    ax1.set_title('Revenue, Cost & Profit Trends')
    ax1.set_ylabel('Amount ($)')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax1.tick_params(axis='x', rotation=45)
    
    # Profit margin trend
    ax2.bar(data['Month'], data['Profit_Margin'], color='orange', alpha=0.7)
    ax2.set_title('Profit Margin by Month')
    ax2.set_ylabel('Profit Margin (%)')
    ax2.grid(True, alpha=0.3)
    ax2.tick_params(axis='x', rotation=45)
    
    # Units sold trend
    ax3.plot(data['Month'], data['Units_Sold'], marker='o', linewidth=2, color='purple')
    ax3.set_title('Units Sold Trend')
    ax3.set_ylabel('Units Sold')
    ax3.grid(True, alpha=0.3)
    ax3.tick_params(axis='x', rotation=45)
    
    # Revenue composition (pie chart for total period)
    total_revenue = data['Revenue'].sum()
    total_cost = data['Total_Cost'].sum()
    total_profit = data['Gross_Profit'].sum()
    
    ax4.pie([total_cost, total_profit], labels=['Total Cost', 'Total Profit'], 
            autopct='%1.1f%%', startangle=90, colors=['lightcoral', 'lightblue'])
    ax4.set_title('Cost vs Profit Distribution')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Financial overview chart saved to {save_path}")
    
    return fig

def plot_sensitivity_analysis(data, save_path=None):
    """Create sensitivity analysis visualization"""
    # Generate sensitivity data
    price_changes = [-0.10, -0.05, 0, 0.05, 0.10, 0.15, 0.20]
    demand_changes = [-0.20, -0.10, 0, 0.10, 0.20, 0.30]
    cost_changes = [-0.15, -0.10, -0.05, 0, 0.05, 0.10, 0.15, 0.25]
    
    price_results = price_sensitivity_analysis(data, price_changes)
    demand_results = demand_sensitivity_analysis(data, demand_changes)
    cost_results = cost_sensitivity_analysis(data, cost_changes)
    
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(18, 6))
    fig.suptitle('Sensitivity Analysis: Impact on Total Profit', fontsize=16, fontweight='bold')
    
    # Price sensitivity
    price_scenarios = list(price_results.keys())
    price_profits = [price_results[scenario]['Total_Profit'] for scenario in price_scenarios]
    ax1.bar(price_scenarios, price_profits, color='green', alpha=0.7)
    ax1.set_title('Price Change Impact')
    ax1.set_ylabel('Total Profit ($)')
    ax1.tick_params(axis='x', rotation=45)
    ax1.grid(True, alpha=0.3)
    
    # Demand sensitivity
    demand_scenarios = list(demand_results.keys())
    demand_profits = [demand_results[scenario]['Total_Profit'] for scenario in demand_scenarios]
    ax2.bar(demand_scenarios, demand_profits, color='blue', alpha=0.7)
    ax2.set_title('Demand Change Impact')
    ax2.set_ylabel('Total Profit ($)')
    ax2.tick_params(axis='x', rotation=45)
    ax2.grid(True, alpha=0.3)
    
    # Cost sensitivity
    cost_scenarios = list(cost_results.keys())
    cost_profits = [cost_results[scenario]['Total_Profit'] for scenario in cost_scenarios]
    ax3.bar(cost_scenarios, cost_profits, color='red', alpha=0.7)
    ax3.set_title('Cost Change Impact')
    ax3.set_ylabel('Total Profit ($)')
    ax3.tick_params(axis='x', rotation=45)
    ax3.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Sensitivity analysis chart saved to {save_path}")
    
    return fig

def create_dashboard():
    """Create comprehensive business dashboard"""
    print("Creating Retail Business Dashboard...")
    
    # Load and process data
    data = load_data()
    if data is None:
        print("Error: Could not load data for visualization")
        return
    
    processed_data = calculate_metrics(data)
    
    # Create financial overview
    fig1 = plot_financial_overview(processed_data, "Retail Business Financial Dashboard", "financial_overview.png")
    
    # Create sensitivity analysis
    fig2 = plot_sensitivity_analysis(data, "sensitivity_analysis.png")
    
    print("\nDashboard created successfully!")
    print("Charts saved as:")
    print("1. financial_overview.png - Financial trends and profit margins")
    print("2. sensitivity_analysis.png - Price, demand, and cost sensitivity analysis")
    print("\nFiles show:")
    print("- Revenue, cost, and profit trends over time")
    print("- Profit margins by month")
    print("- Units sold performance")
    print("- Cost vs profit distribution")
    print("- Impact of various scenarios on profitability")

if __name__ == "__main__":
    create_dashboard()