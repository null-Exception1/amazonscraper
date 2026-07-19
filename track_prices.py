import os
import json
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import matplotlib.cm as mpl_cm

# A more robust "wrapper" to handle the extra arguments Seaborn tries to send
def _patch_register_cmap(name, cmap=None, *args, **kwargs):
    # If called as register_cmap(name, cmap)
    if cmap is not None:
        matplotlib.colormaps.register(cmap, name=name)
    # If called as register_cmap(cmap) where name is inside the cmap object
    else:
        matplotlib.colormaps.register(name)

if not hasattr(mpl_cm, 'register_cmap'):
    mpl_cm.register_cmap = _patch_register_cmap
    # Also fix get_cmap which usually breaks next
    if not hasattr(mpl_cm, 'get_cmap'):
        mpl_cm.get_cmap = matplotlib.colormaps.get_cmap

import seaborn as sns
from datetime import datetime


def load_historical_data(base_folder="logs"):
    all_data = []
    if not os.path.exists(base_folder): return pd.DataFrame()

    for root, dirs, files in os.walk(base_folder):
        for file in files:
            if file == "laptops_extracted.json":
                date_str = os.path.basename(root)
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, 'r') as f:
                        daily_list = json.load(f)
                        for item in daily_list:
                            item['record_date'] = pd.to_datetime(date_str)
                            # Extract brand (assuming it's the first word of the name)
                            item['brand'] = item['name'].split()[0]
                            all_data.append(item)
                except Exception as e:
                    print(f"Error loading {file_path}: {e}")
    return pd.DataFrame(all_data)

def analyze_and_plot(df):
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    df = df.dropna(subset=['price', 'name'])
    
    # Create subplots: 2 rows, 1 column (we will spawn a second figure for the boxplot)
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(15, 14))

    # --- 1. LINE CHART: PRICE DROPS ONLY ---
    pivot_df = df.pivot_table(index='record_date', columns='name', values='price')
    for col in pivot_df.columns:
        series = pivot_df[col].dropna()
        if len(series) >= 2:
            price_diff = series.iloc[-1] - series.iloc[0]
            if price_diff < 0:
                line, = ax1.plot(series.index, series.values, marker='o', linewidth=2)
                ax1.text(series.index[-1], series.iloc[-1], f" {col[:20]}.. (-₹{int(abs(price_diff))})", 
                         color=line.get_color(), fontweight='bold', fontsize=9)
    
    ax1.set_title('Price Drops (Historical Savings)', fontsize=14, color='green')
    ax1.grid(True, alpha=0.3)

    # --- 2. BAR CHART: TOP VOLATILE LAPTOPS ---
    # (Shows which laptops fluctuate the most - good for timing a purchase)
    volatility = df.groupby('name')['price'].std().sort_values(ascending=False).head(10)
    volatility.index = [n[:30] for n in volatility.index]
    volatility.plot(kind='barh', ax=ax2, color='skyblue')
    ax2.set_title('Price Volatility (Standard Deviation of Price)', fontsize=14)
    ax2.set_xlabel('Price Fluctuation Magnitude')

    plt.tight_layout()

    # --- 3. BOX PLOT: BRAND PRICE SEGMENTATION ---
    plt.figure(figsize=(12, 6))
    # Filter for top brands only to keep it clean
    top_brands = df['brand'].value_counts().nlargest(8).index
    brand_df = df[df['brand'].isin(top_brands)]
    
    sns.boxplot(x='brand', y='price', data=brand_df, palette='Set2')
    plt.title('Market Positioning: Price Range per Brand', fontsize=14)
    plt.grid(axis='y', alpha=0.3)
    
    plt.show()

if __name__ == "__main__":
    historical_df = load_historical_data()
    if not historical_df.empty:
        analyze_and_plot(historical_df)
    else:
        print("No data found.")
