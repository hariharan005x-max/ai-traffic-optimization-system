
import streamlit as st
import pandas as pd
import pickle
from pathlib import Path

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Traffic Analytics",
    page_icon="🚦",
    layout="wide"
)

# ---------------- LOAD MODEL ----------------
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "traffic_model.pkl"

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: #f1f5f9;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

h1, h2, h3 {
    color: #f8fafc !important;
}

p, label {
    color: #cbd5e1 !important;
}

div[data-testid="stMetric"] {
    background: #172338;
    border: 1px solid #26364f;
    padding: 20px;
    border-radius: 14px;
}

div[data-testid="stMetricLabel"] {
    color: #94a3b8 !important;
}

div[data-testid="stMetricValue"] {
    color: #38bdf8 !important;
}

.stButton > button {
    background: linear-gradient(90deg, #0284c7, #2563eb);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 25px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background: #0369a1;
    color: white;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.title("🚦 AI Traffic Optimization System")
st.markdown(
    "### Intelligent Traffic Congestion Prediction"
)
st.caption(
    "Machine Learning | Random Forest | Streamlit"
)

st.divider()

# ---------------- METRIC CARDS ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("AI Model", "Random Forest")

with col2:
    st.metric("Prediction Type", "Real-time Input")

with col3:
    st.metric("System Status", "Online")

st.divider()

# ---------------- INPUT SECTION ----------------
st.subheader("📊 Traffic Information")
st.write("Enter the traffic conditions to predict congestion.")

left, right = st.columns(2)

with left:
    hour = st.slider(
        "Hour of the Day",
        min_value=0,
        max_value=23,
        value=18
    )

    vehicle_count = st.number_input(
        "Vehicle Count",
        min_value=0,
        max_value=500,
        value=100
    )

with right:
    average_speed = st.number_input(
        "Average Speed (km/h)",
        min_value=0.0,
        max_value=150.0,
        value=30.0
    )

    traffic_density = st.number_input(
        "Traffic Density",
        min_value=0.0,
        max_value=100.0,
        value=10.0
    )

st.divider()

# ---------------- PREDICTION ----------------
st.subheader("🤖 AI Congestion Prediction")

if st.button("Predict Traffic Congestion"):

    input_data = pd.DataFrame([{
        "hour": hour,
        "vehicle_count": vehicle_count,
        "average_speed": average_speed,
        "traffic_density": traffic_density
    }])

    prediction = model.predict(input_data)[0]

    st.divider()

    if prediction == "High":
        st.error("🔴 HIGH TRAFFIC CONGESTION")
        st.warning(
            "Recommendation: Review and increase green signal time."
        )

    elif prediction == "Medium":
        st.warning("🟡 MEDIUM TRAFFIC CONGESTION")
        st.info(
            "Recommendation: Maintain balanced signal timing."
        )

    else:
        st.success("🟢 LOW TRAFFIC CONGESTION")
        st.info(
            "Recommendation: Normal signal timing is sufficient."
        )

    st.markdown("### Prediction Input Summary")

    result_col1, result_col2, result_col3, result_col4 = st.columns(4)

    result_col1.metric("Hour", f"{hour}:00")
    result_col2.metric("Vehicles", vehicle_count)
    result_col3.metric("Avg Speed", f"{average_speed} km/h")
    result_col4.metric("Density", traffic_density)

# ---------------- FOOTER ----------------
st.divider()

st.caption(
    "Developed using Python, Pandas, Scikit-learn and Streamlit."
)

st.caption(
    "Note: This project uses simulated traffic data. "
    "It does not control real traffic signals."
)
