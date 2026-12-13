
import pandas as pd
import pickle

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Load dataset
df = pd.read_csv(BASE_DIR / "data" / "traffic_data.csv")

# Input features
X = df[[
    "hour",
    "vehicle_count",
    "average_speed",
    "traffic_density"
]]

# Target output
y = df["congestion_level"]

# Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# Create Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\n===== MODEL RESULTS =====")
print("Model Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Save trained model
model_dir = BASE_DIR / "models"
model_dir.mkdir(exist_ok=True)

with open(model_dir / "traffic_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("\nModel trained successfully!")
print("Model saved inside models/traffic_model.pkl")
