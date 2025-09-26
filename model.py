import pandas as pd
import numpy as np
from datetime import datetime

def load_data(file_path='data/sample_data.csv'):
    """Load and validate retail data"""
    try:
        data = pd.read_csv(file_path)
        print(f"Loaded data with {len(data)} records")
        return data
    except FileNotFoundError:
        print(f"Error: Could not find {file_path}")
        return None

def calculate_metrics(data):
    """Calculate revenue, cost, and profit metrics"""
    data = data.copy()
    data['Revenue'] = data['Units_Sold'] * data['Unit_Price']
    data['Total_Cost'] = data['Units_Sold'] * data['Unit_Cost']
    data['Gross_Profit'] = data['Revenue'] - data['Total_Cost']
    data['Profit_Margin'] = (data['Gross_Profit'] / data['Revenue']) * 100
    return data

def forecast_next_months(data, months=3):
    """Simple trend-based forecasting for next months"""
    # Calculate growth rate based on historical data
    units_growth = data['Units_Sold'].pct_change().mean()
    
    forecast_data = []
    last_month = len(data)
    last_units = data['Units_Sold'].iloc[-1]
    last_price = data['Unit_Price'].iloc[-1]
    last_cost = data['Unit_Cost'].iloc[-1]
    
    for i in range(1, months + 1):
        projected_units = int(last_units * (1 + units_growth) ** i)
        forecast_data.append({
            'Month': f'Forecast_M{i}',
            'Units_Sold': projected_units,
            'Unit_Price': last_price,
            'Unit_Cost': last_cost
        })
    
    forecast_df = pd.DataFrame(forecast_data)
    return calculate_metrics(forecast_df)

def print_summary(data, title="Financial Summary"):
    """Print formatted summary of financial data"""
    print(f"\n{title}")
    print("=" * 50)
    print(f"{'Month':<12} {'Revenue':<10} {'Cost':<10} {'Profit':<10} {'Margin%':<8}")
    print("-" * 50)
    
    for _, row in data.iterrows():
        print(f"{row['Month']:<12} ${row['Revenue']:<9,.0f} ${row['Total_Cost']:<9,.0f} ${row['Gross_Profit']:<9,.0f} {row['Profit_Margin']:<7.1f}%")
    
    print("-" * 50)
    print(f"{'TOTAL':<12} ${data['Revenue'].sum():<9,.0f} ${data['Total_Cost'].sum():<9,.0f} ${data['Gross_Profit'].sum():<9,.0f} {data['Profit_Margin'].mean():<7.1f}%")

if __name__ == "__main__":
    print("Retail Business Financial Model")
    print("=" * 40)
    
    # Load and process historical data
    data = load_data()
    if data is not None:
        historical_data = calculate_metrics(data)
        print_summary(historical_data, "Historical Performance")
        
        # Generate forecast
        forecast_data = forecast_next_months(historical_data, 3)
        print_summary(forecast_data, "3-Month Forecast")
        
        # Save results
        combined_data = pd.concat([historical_data, forecast_data], ignore_index=True)
        combined_data.to_csv('data/forecast_output.csv', index=False)
        print("\nResults saved to 'data/forecast_output.csv'")
    else:
        print("Failed to load data. Please check the file path.")
