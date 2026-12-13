
import pickle
import pandas as pd
from pathlib import Path

# Get project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Load trained model
model_path = BASE_DIR / "models" / "traffic_model.pkl"

with open(model_path, "rb") as file:
    model = pickle.load(file)

print("\n===== TRAFFIC CONGESTION PREDICTION =====")

# Get user input
hour = int(input("Enter hour (0-23): "))
vehicle_count = int(input("Enter vehicle count: "))
average_speed = float(input("Enter average speed (km/h): "))
traffic_density = float(input("Enter traffic density: "))

# Validate inputs
if not 0 <= hour <= 23:
    raise ValueError("Hour must be between 0 and 23.")

if vehicle_count < 0 or average_speed < 0 or traffic_density < 0:
    raise ValueError("Traffic values cannot be negative.")

# Prepare input data
input_data = pd.DataFrame([{
    "hour": hour,
    "vehicle_count": vehicle_count,
    "average_speed": average_speed,
    "traffic_density": traffic_density
}])

# Predict congestion
prediction = model.predict(input_data)

print("\n===== PREDICTION RESULT =====")
print("Predicted Traffic Congestion:", prediction[0])

if prediction[0] == "High":
    print("Recommendation: Increase green signal time.")
elif prediction[0] == "Medium":
    print("Recommendation: Maintain balanced signal timing.")
else:
    print("Recommendation: Normal signal timing is sufficient.")
