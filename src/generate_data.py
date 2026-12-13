
import pandas as pd
import numpy as np
from pathlib import Path

# Make the data generation reproducible
np.random.seed(42)

# Generate 500 traffic records
records = []

for i in range(500):
    hour = np.random.randint(0, 24)

    # Traffic is usually higher during morning and evening rush hours
    if 7 <= hour <= 10 or 17 <= hour <= 20:
        vehicle_count = np.random.randint(60, 150)
    else:
        vehicle_count = np.random.randint(10, 100)

    average_speed = max(
        5, 80 - (vehicle_count * 0.45) + np.random.normal(0, 5)
    )

    traffic_density = vehicle_count / 10

    # Assign congestion level
    if vehicle_count < 40:
        congestion = "Low"
    elif vehicle_count < 90:
        congestion = "Medium"
    else:
        congestion = "High"

    records.append({
        "hour": hour,
        "vehicle_count": vehicle_count,
        "average_speed": round(average_speed, 2),
        "traffic_density": round(traffic_density, 2),
        "congestion_level": congestion
    })

# Convert records into a DataFrame
df = pd.DataFrame(records)

# Save CSV in the project's data folder
project_root = Path(__file__).resolve().parent.parent
output_path = project_root / "data" / "traffic_data.csv"

df.to_csv(output_path, index=False)

print("Traffic dataset created successfully!")
print("Dataset shape:", df.shape)
print("\nFirst 5 records:")
print(df.head())
print("\nDataset saved at:", output_path)
