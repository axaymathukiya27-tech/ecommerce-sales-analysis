# src/utils.py

import pandas as pd

def summary_stats(df):
    """Display basic dataset information."""
    print("Shape:", df.shape)
    print("Columns:", df.columns.tolist())
    print("Data Types:", df.dtypes)
    print(df.describe())

def analyze_categories(df):
    """Analyze product category performance."""
    category_stats = df.groupby('Category').agg({
        'Price Per Unit': ['count', 'mean', 'sum'],
        'Discount Applied': lambda x: (x == True).mean() if 'Discount Applied' in df.columns else None
    }).round(2)
    
    category_stats.columns = ['Transaction_Count', 'Avg_Price', 'Total_Revenue', 'Avg_Discount']
    return category_stats.sort_values('Total_Revenue', ascending=False)

def print_analysis_complete(df):
    """Print final analysis summary."""
    print("\n" + "=" * 50)
    print(f"✅ Analyzed {df.shape[0]:,} transactions")
    print(f"📅 Time period: {df['Transaction Date'].min().date()} to {df['Transaction Date'].max().date()}")
    print(f"📦 Categories analyzed: {df['Category'].nunique()}")
    print(f"💰 Total revenue processed: ${df['Total Spent'].sum():,.2f}")
    print("=" * 50)
    print("\n🎉 Analysis completed successfully!")
