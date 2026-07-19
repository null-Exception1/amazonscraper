import pandas as pd
import matplotlib.pyplot as plt

# Your data (as provided)
data = [
  {
    "Name": "MSI Katana A15 AI",
    "GPU": "RTX 4050",
    "RAM": 16,
    "CPU": "Ryzen 7 8845HS",
    "Memory": 0.512,
    "Price": 99990
  },
  {
    "Name": "ASUS ROG Strix G16",
    "GPU": "RTX 5070",
    "RAM": 32,
    "CPU": "Intel Core Ultra 9 275HX",
    "Memory": 1,
    "Price": 249990
  },
  {
    "Name": "MSI Raider GE78 HX",
    "GPU": "RTX 4090",
    "RAM": 32,
    "CPU": "Intel 14th Gen. i9-14900HX",
    "Memory": 2,
    "Price": 339990
  },
  {
    "Name": "acer Predator Helios 300",
    "GPU": "RTX 3080",
    "RAM": 32,
    "CPU": "Intel Core i9 12th Gen",
    "Memory": 2,
    "Price": 319999
  },
  {
    "Name": "Lenovo Legion Pro 5 2025",
    "GPU": "RTX 5060",
    "RAM": 32,
    "CPU": "Intel Core Ultra 7 255HX",
    "Memory": 1,
    "Price": 200827
  },
  {
    "Name": "Lenovo LOQ",
    "GPU": "RTX 4060",
    "RAM": 16,
    "CPU": "Intel Core i7-13650HX",
    "Memory": 1,
    "Price": 121900
  },
  {
    "Name": "Lenovo LOQ",
    "GPU": "RTX 5050",
    "RAM": 16,
    "CPU": "Intel Core i7 14th Gen-14700HX",
    "Memory": 1,
    "Price": 133027
  },
  {
    "Name": "Lenovo Legion 7",
    "GPU": "RTX 3080Ti",
    "RAM": 32,
    "CPU": "Intel Core i9-12900HX",
    "Memory": 1,
    "Price": 376990
  },
  {
    "Name": "MSI Cyborg 15 AI",
    "GPU": "RTX 4050",
    "RAM": 16,
    "CPU": "Intel Core Ultra 7 155H",
    "Memory": 1,
    "Price": 99990
  },
  {
    "Name": "MSI Cyborg 15",
    "GPU": "RTX 3050",
    "RAM": 16,
    "CPU": "Intel 12th Gen. i5-12450H",
    "Memory": 0.512,
    "Price": 75990
  },
  {
    "Name": "ASUS ROG Strix G16 (2025)",
    "GPU": "RTX 5050",
    "RAM": 16,
    "CPU": "AMD Ryzen 9 8940HX",
    "Memory": 1,
    "Price": 154990
  },
  {
    "Name": "ASUS ROG Zephyrus G14",
    "GPU": "RTX 5070 Ti",
    "RAM": 32,
    "CPU": "AMD Ryzen AI 9 HX 370",
    "Memory": 2,
    "Price": 279990
  },
  {
    "Name": "Dell Alienware x15 R1",
    "GPU": "RTX 3060",
    "RAM": 16,
    "CPU": "Intel Core i7-11800H",
    "Memory": 1,
    "Price": 277783
  },
  {
    "Name": "acer ALG",
    "GPU": "RTX 3050",
    "RAM": 16,
    "CPU": "Intel Core i7 13620H",
    "Memory": 0.512,
    "Price": 71990
  },
  {
    "Name": "ASUS ROG Strix G16 (2025)",
    "GPU": "RTX 5060",
    "RAM": 16,
    "CPU": "Intel Core Ultra 9 275HX",
    "Memory": 1,
    "Price": 204990
  },
  {
    "Name": "Lenovo V15",
    "GPU": "Integrated",
    "RAM": 16,
    "CPU": "AMD Ryzen 7 7730U",
    "Memory": 0.512,
    "Price": 49999
  },
  {
    "Name": "Lenovo LOQ (second entry)",
    "GPU": "RTX 3050",
    "RAM": 16,
    "CPU": "Intel Core i7-13650HX",
    "Memory": 0.512,
    "Price": 86999
  },
  {
    "Name": "acer Predator Helios Neo16S AI",
    "GPU": "RTX 4060",
    "RAM": 16,
    "CPU": "Intel Ultra 7 255HX",
    "Memory": 1,
    "Price": 158999
  },
  {
    "Name": "Acer Nitro V 15",
    "GPU": "RTX 4050",
    "RAM": 16,
    "CPU": "Intel Core 5 210H",
    "Memory": 0.512,
    "Price": 88990
  }
]

# Convert to DataFrame
df = pd.DataFrame(data)

# Map GPU models to numeric for plotting if needed
gpu_mapping = {gpu: idx for idx, gpu in enumerate(df['GPU'].unique())}
df['GPU_Num'] = df['GPU'].map(gpu_mapping)

# Plot
plt.figure(figsize=(12,6))
plt.scatter(df['GPU_Num'], df['Price'], c='blue')

# Annotate each point with the laptop name
for i, row in df.iterrows():
    plt.text(row['GPU_Num'], row['Price'], row['Name'], fontsize=8, ha='right', va='bottom')

# Set x-ticks
plt.xticks(ticks=list(gpu_mapping.values()), labels=list(gpu_mapping.keys()), rotation=45)
plt.xlabel('GPU Model')
plt.ylabel('Price')
plt.title('Price vs GPU Model with Laptop Names')
plt.tight_layout()
plt.show()

# Optional: Plot prices of models by GPU
pivot_df = df.pivot_table(index='Name', columns='GPU', values='Price', aggfunc='mean')
pivot_df.plot(kind='bar', figsize=(12,6))
plt.ylabel('Price')
plt.title('Prices of different models by GPU')
plt.tight_layout()
plt.show()
