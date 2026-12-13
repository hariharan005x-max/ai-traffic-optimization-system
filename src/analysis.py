
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project folder location
BASE_DIR = Path(__file__).resolve().parents[1]

# Load dataset
data_path = BASE_DIR / "data" / "traffic_data.csv"
df = pd.read_csv(data_path)

# Create output folder
output_dir = BASE_DIR / "outputs"
output_dir.mkdir(exist_ok=True)

# Display dataset information
print("\n===== TRAFFIC DATASET ANALYSIS =====")

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

print("\nCongestion Distribution:")
print(df["congestion_level"].value_counts())

# Average vehicle count by hour
hourly_traffic = df.groupby("hour")["vehicle_count"].mean()

plt.figure(figsize=(10, 5))
hourly_traffic.plot(kind="bar")

plt.title("Average Traffic by Hour")
plt.xlabel("Hour of the Day")
plt.ylabel("Average Vehicle Count")
plt.tight_layout()

plt.savefig(output_dir / "traffic_chart.png")
plt.close()

# Congestion distribution chart
plt.figure(figsize=(8, 5))

df["congestion_level"].value_counts().reindex(
    ["Low", "Medium", "High"]
).plot(kind="bar")

plt.title("Traffic Congestion Distribution")
plt.xlabel("Congestion Level")
plt.ylabel("Number of Records")
plt.tight_layout()

plt.savefig(output_dir / "congestion_chart.png")
plt.close()

print("\nAnalysis completed successfully!")
print("Charts saved inside outputs folder.")
