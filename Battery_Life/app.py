import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from tensorflow.keras.models import load_model
from tensorflow.keras.losses import MeanSquaredError
from sklearn.preprocessing import MinMaxScaler

st.set_page_config(
    page_title="EV Battery BMS – Tesla Style",
    layout="wide"
)

st.markdown(
    """
    <style>
    .main {background-color: #0E1117;}
    h1, h2, h3 {color: #EAEAEA;}
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🚘 EV Battery Management System (Tesla-Style)")
st.caption("AI-based Battery Health, SOH & RUL Prediction using LSTM")

data = pd.read_csv("battery_dataset.csv")

features = data[['Capacity', 'Temperature', 'Charge_Rate']].values

scaler = MinMaxScaler()
features_scaled = scaler.fit_transform(features)

model = load_model(
    "battery_lstm_model.h5",
    compile=False
)
model.compile(optimizer="adam", loss=MeanSquaredError())

window = 10
X_test = []

for i in range(window, len(features_scaled)):
    X_test.append(features_scaled[i-window:i])

X_test = np.array(X_test)

predicted = model.predict(X_test)

dummy = np.zeros((len(predicted), 3))
dummy[:, 0] = predicted.flatten()
predicted_capacity = scaler.inverse_transform(dummy)[:, 0]

actual_capacity = data["Capacity"].values[window:]

INITIAL_CAPACITY = 100
EOL_THRESHOLD = 80
KM_PER_CYCLE = 300

SOH = (predicted_capacity / INITIAL_CAPACITY) * 100

battery_life = None
for i, cap in enumerate(predicted_capacity):
    if cap <= EOL_THRESHOLD:
        battery_life = i
        break

if battery_life:
    RUL_cycles = battery_life
else:
    RUL_cycles = len(predicted_capacity)

RUL_km = RUL_cycles * KM_PER_CYCLE

col1, col2, col3, col4 = st.columns(4)

col1.metric("🔋 SOH (%)", f"{SOH[-1]:.2f}")
col2.metric("⏳ RUL (Cycles)", RUL_cycles)
col3.metric("🚗 Remaining Range (km)", RUL_km)
col4.metric("⚠️ EOL Limit", "80 %")

st.subheader("📉 Battery Capacity Degradation (Actual vs Predicted)")

fig, ax = plt.subplots(figsize=(11, 4))
fig.patch.set_facecolor("#0E1117")
ax.set_facecolor("#0E1117")

ax.plot(
    actual_capacity,
    color="#00FF9C",
    linestyle="--",
    linewidth=2,
    label="Actual Capacity"
)

ax.plot(
    predicted_capacity,
    color="#00D2FF",
    linewidth=2,
    label="Predicted Capacity"
)

ax.axhline(
    EOL_THRESHOLD,
    color="red",
    linestyle="--",
    linewidth=2,
    label="EOL Threshold (80%)"
)

ax.set_xlabel("Cycles", color="white")
ax.set_ylabel("Capacity (%)", color="white")
ax.tick_params(colors="white")
ax.legend(facecolor="#0E1117", labelcolor="white")
ax.grid(alpha=0.3)

st.pyplot(fig)

st.subheader("⚡ Charging Behavior vs Temperature")

charge_map = {1: "Normal Charging", 2: "Fast Charging"}
data["Charge_Type"] = data["Charge_Rate"].map(charge_map)

st.bar_chart(
    data.groupby("Charge_Type")["Temperature"].mean()
)

with st.expander("📄 View Recent Battery Data"):
    st.dataframe(data.tail(15))