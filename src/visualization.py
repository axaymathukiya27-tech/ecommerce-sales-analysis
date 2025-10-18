# src/visualization.py

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os

# Set style once
plt.style.use('seaborn-v0_8')
sns.set_palette("Set2")

# Define save path
SAVE_PATH = r"D:\work\Sales Of E-Commerce Analysis\ecommerce-analysis\visualization"

# Create directory if it doesn't exist
os.makedirs(SAVE_PATH, exist_ok=True)


def plot_missing_values(df):
    """Visualize missing values in the dataset."""
    missing_data = df.isnull().sum()
    missing_data = missing_data[missing_data > 0]
    # Sort columns descending by number of missing values
    missing_data = missing_data.sort_values(ascending=False)
    
    if len(missing_data) > 0:
        plt.figure(figsize=(10, 6))
        colors = sns.color_palette("rocket", n_colors=len(missing_data))
        plt.bar(missing_data.index, missing_data.values, color=colors)
        plt.title("Missing Values per Column (Descending Order)", fontsize=14, fontweight='bold')
        plt.ylabel("Number of Missing Values")
        plt.xlabel("Column Name")
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig(os.path.join(SAVE_PATH, 'missing_values.png'), dpi=300, bbox_inches='tight')
        plt.show()
    else:
        print("✅ No missing values found in the dataset!")


def plot_category_sales(df):
    """Plot total revenue by product category."""
    sales = df.groupby('Category')['Price Per Unit'].sum().sort_values(ascending=False)
    plt.figure(figsize=(14, 8))
    
    # Use a list of colors, no hue or legend
    colors = sns.color_palette('viridis', len(sales))
    sns.barplot(x=sales.values, y=sales.index, palette=colors)
    
    plt.title("Total Revenue by Product Category", fontsize=14, fontweight='bold')
    plt.xlabel("Total Revenue ($)")
    plt.ylabel("Product Category")
    plt.tight_layout()
    plt.savefig(os.path.join(SAVE_PATH, 'category_sales.png'), dpi=300, bbox_inches='tight')
    plt.show()


def plot_category_performance(df):
    """Show sales by product category."""
    category_stats = df.groupby('Category')['Total Spent'].sum().sort_values(ascending=False)
    plt.figure(figsize=(12, 6))
    colors = sns.color_palette('viridis', len(category_stats))
    plt.barh(category_stats.index, category_stats.values, color=colors)
    plt.title('Total Sales by Product Category', fontsize=14, fontweight='bold')
    plt.xlabel('Total Sales ($)')
    plt.ylabel('Category')
    plt.tight_layout()
    plt.savefig(os.path.join(SAVE_PATH, 'category_performance.png'), dpi=300, bbox_inches='tight')
    plt.show()


def plot_monthly_trends(df):
    """Display monthly sales trends over time."""
    monthly_sales = df.groupby(['Year', 'Month'])['Price Per Unit'].sum().reset_index()
    monthly_sales['Date'] = pd.to_datetime(monthly_sales[['Year', 'Month']].assign(day=1))
    
    plt.figure(figsize=(16, 6))
    plt.plot(monthly_sales['Date'], monthly_sales['Price Per Unit'], marker='o', linewidth=2)
    plt.title('Monthly Sales Trends (2022-2025)', fontsize=14, fontweight='bold')
    plt.ylabel('Sales ($)')
    plt.xlabel('Date')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(SAVE_PATH, 'monthly_trends.png'), dpi=300, bbox_inches='tight')
    plt.show()


def plot_payment_methods(df):
    """Show payment method popularity."""
    payment_data = df['Payment Method'].value_counts()
    fig, ax = plt.subplots(figsize=(8, 6))
    colors = sns.color_palette('Set3', len(payment_data))
    ax.barh(payment_data.index, payment_data.values, color=colors)
    ax.set_title('Payment Method Popularity', fontweight='bold')
    ax.set_xlabel('Number of Transactions')
    plt.tight_layout()
    plt.savefig(os.path.join(SAVE_PATH, 'payment_methods.png'), dpi=300, bbox_inches='tight')
    plt.show()


def plot_location_comparison(df):
    """Compare Online vs In-store sales."""
    location_sales = df.groupby('Location')['Total Spent'].sum()
    
    plt.figure(figsize=(8, 6))
    location_sales.plot(kind='bar', color=['#3498db', '#e74c3c'])
    plt.title('Online vs In-store Sales Comparison', fontweight='bold')
    plt.ylabel('Total Sales ($)')
    plt.xlabel('Location')
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(os.path.join(SAVE_PATH, 'location_comparison.png'), dpi=300, bbox_inches='tight')
    plt.show()


def plot_discount_impact(df):
    """Show impact of discounts on average order value."""
    if 'Discount Applied' in df.columns:
        discount_impact = df.groupby('Discount Applied')['Total Spent'].mean()
        
        plt.figure(figsize=(8, 6))
        discount_impact.plot(kind='bar', color=['#95a5a6', '#2ecc71'])
        plt.title('Average Order Value: Discount Impact', fontweight='bold')
        plt.ylabel('Average Order Value ($)')
        plt.xlabel('Discount Applied')
        plt.xticks(rotation=0)
        plt.xticks([0, 1], ['No Discount', 'With Discount'])
        plt.tight_layout()
        plt.savefig(os.path.join(SAVE_PATH, 'discount_impact.png'), dpi=300, bbox_inches='tight')
        plt.show()
