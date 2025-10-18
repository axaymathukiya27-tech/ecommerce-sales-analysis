# src/data_cleaning.py

import pandas as pd
import numpy as np

def load_data(filepath):
    """Load data from a CSV file."""
    return pd.read_csv(filepath)

def handle_missing(df):
    """Fill missing values for key columns."""
    df['Item'] = df['Item'].fillna('Unknown Product')
    if 'Price Per Unit' in df.columns:
        df['Price Per Unit'] = df['Price Per Unit'].fillna(df['Price Per Unit'].median())
    return df

def clean_discount(df):
    """Standardize 'Discount Applied' column."""
    if 'Discount Applied' in df.columns:
        df['Discount Applied'] = pd.to_numeric(df['Discount Applied'], errors='coerce')
    return df

def format_dates(df):
    """Standardize datetime columns."""
    if 'Transaction Date' in df.columns:
        df['Transaction Date'] = pd.to_datetime(df['Transaction Date'], errors='coerce')
    return df

def remove_duplicates(df):
    """Drop duplicate rows."""
    df = df.drop_duplicates()
    return df

def full_clean_pipeline(filepath):
    """Combined cleaning pipeline for end-to-end preprocessing."""
    df = load_data(filepath)
    df = handle_missing(df)
    df = clean_discount(df)
    df = format_dates(df)
    df = remove_duplicates(df)
    return df

def create_time_features(df):
    """Create year, month, quarter, weekday from Transaction Date."""
    df['Year'] = df['Transaction Date'].dt.year
    df['Month'] = df['Transaction Date'].dt.month
    df['Quarter'] = df['Transaction Date'].dt.quarter
    df['Weekday'] = df['Transaction Date'].dt.day_name()
    return df

def calculate_revenue(df):
    """Calculate revenue if Quantity exists."""
    if 'Quantity' in df.columns:
        df['Revenue'] = df['Price Per Unit'] * df['Quantity']
    else:
        df['Revenue'] = df['Price Per Unit']
    return df

def get_data_summary(df):
    """Print key dataset statistics."""
    print("=" * 60)
    print("📊 DATASET SUMMARY")
    print("=" * 60)
    print(f"Total Transactions: {df.shape[0]:,}")
    print(f"Total Features: {df.shape[1]}")
    print(f"Date Range: {df['Transaction Date'].min().date()} to {df['Transaction Date'].max().date()}")
    print(f"Total Revenue: ${df['Revenue'].sum():,.2f}")
    print(f"Average Transaction Value: ${df['Price Per Unit'].mean():.2f}")
    print(f"Product Categories: {df['Category'].nunique()}")
    print("=" * 60)
    return None



