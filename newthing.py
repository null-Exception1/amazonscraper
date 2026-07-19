import re
import json
import pandas as pd
import matplotlib.pyplot as plt

# Load the data from JSON file
# Note: Ensure 'data.json' exists in your directory with [{'title': '...', 'price': ...}, ...]
with open('data.json', 'r') as f:
    data = json.load(f)

laptops = data 

# Define regex patterns for various specs
patterns = {
    'brand_series': r'^(HP|ASUS|MSI|Acer|Lenovo|Dell|Alienware|ORIGIN|Gaming Laptop)',
    'processor': r'(13th Gen|12th Gen|14th Gen|AMD Ryzen 7|Intel Core i7|i5|i9|Ultra 9|AMD Ryzen 5|AMD Ryzen 9)', 
    'cpu_model': r'(i7-\d+H|i5-\d+H|i9 \d+HX|Ryzen 7-7445HS|Ryzen 9 270|Intel Ultra 7 \d+HX|i5 13th Gen|i7 14th Gen|i7-14650HX|i5-13420H|i7-13700HX|i7-13620H|i7-14900HX|i9-14900HX|i9-12900HX)', 
    'gpu': r'(RTX \d{3,4}|RTX \d{3,4} Ti|RTX \d{3,4} -\d{2,3}W|RTX \d{3,4}-\d{2,3}W)', 
    'ram': r'(\d+GB) DDR\d|(\d+GB) RAM|(\d+GB) DDR\d', 
    'storage': r'(\d+GB) SSD|(\d+GB) NVMe SSD|(\d+TB) SSD', 
    'display_size': r'(\d+\.?\d*)\"|(\d+cm)', 
    'refresh_rate': r'(\d+)Hz', 
    'resolution': r'FHD|QHD|UHD|WQXGA|3K|2.5K', 
    'weight': r'(\d+\.?\d*)kg', 
    'os': r'Win\d{2}|Windows 11|Windows 10', 
    'office': r'M365* Office24|Office Home 2024|MS Office 21|MS Office 24', 
}

def extract_spec(title, pattern):
    match = re.search(pattern, title, re.IGNORECASE)
    return match.group(0) if match else None

laptop_specs = []

for item in laptops:
    title = item['title']
    price = item.get('price', None)
    specs = {'name': title, 'price': price}
    for spec, pattern in patterns.items():
        specs[spec] = extract_spec(title, pattern)
    laptop_specs.append(specs)

df = pd.DataFrame(laptop_specs)
df['price'] = pd.to_numeric(df['price'], errors='coerce')

def extract_rtx_number(gpu_str):
    if gpu_str is None: return None
    match = re.search(r'RTX (\d{3,4})', gpu_str)
    return int(match.group(1)) if match else None

df['RTX_Number'] = df['gpu'].apply(extract_rtx_number)
gpu_df = df[df['RTX_Number'].notnull()]['gpu'].dropna()
sorted_gpus = gpu_df.drop_duplicates().sort_values(key=lambda x: x.apply(lambda g: extract_rtx_number(g))).tolist()
gpu_order_mapping = {gpu: idx for idx, gpu in enumerate(sorted_gpus)}
df['GPU_Num'] = df['gpu'].map(gpu_order_mapping)

# Plotting Configuration
plt.figure(figsize=(14, 7))

# Helper to truncate names
def get_short_name(name, limit=20):
    return (name[:limit] + '..') if len(name) > limit else name

if df['GPU_Num'].notnull().any():
    plt.scatter(df['GPU_Num'], df['price'], c='blue', alpha=0.6)
    plt.xticks(ticks=list(gpu_order_mapping.values()), labels=list(gpu_order_mapping.keys()), rotation=45)
    plt.xlabel('GPU Model (sorted by RTX number)')
    
    # Label points with truncated names
    for idx, row in df.iterrows():
        if pd.notnull(row['GPU_Num']):
            plt.text(row['GPU_Num'], row['price'], get_short_name(row['name']), 
                     fontsize=8, alpha=0.8, verticalalignment='bottom')
else:
    plt.plot(df.index, df['price'], 'o')
    for i, row in df.iterrows():
        plt.text(i, row['price'], get_short_name(row['name']), fontsize=8)
    plt.xlabel('Laptop Index')

plt.ylabel('Price')
plt.title('Laptop Price vs GPU Model (Truncated Names)')
plt.tight_layout()
plt.show()

import os
from datetime import datetime

# 1. Create the directory path
folder_name = "logs" # Or "logs" as requested
date_str = datetime.now().strftime("%Y-%m-%d")
dir_path = os.path.join(folder_name, date_str)

# 2. Ensure the folder exists
os.makedirs(dir_path, exist_ok=True)

# 3. Save the DataFrame to JSON
file_path = os.path.join(dir_path, "laptops_extracted.json")
df.to_json(file_path, orient='records', indent=4)

print(f"Data successfully saved to: {file_path}")

