import streamlit as st
import pandas as pd
import random
import datetime
import time
import numpy as np

st.set_page_config(page_title="Smart IoT Pollution Monitoring", layout="wide")

# ---------------- SIDEBAR ----------------
st.sidebar.title("🌍 Smart Environmental Monitoring")
city = st.sidebar.selectbox("Select City", ["Belgaum", "Bangalore", "Delhi", "Mumbai","pune","jammu Kashmr"])
refresh_rate = st.sidebar.slider("Refresh Rate (seconds)", 1, 10, 3)

st.sidebar.markdown("---")
st.sidebar.markdown("### 🛰 Sensor Status")
st.sidebar.success("PM2.5 Sensor: Active")
st.sidebar.success("PM10 Sensor: Active")
st.sidebar.success("CO2 Sensor: Active")

# ---------------- HEADER ----------------
st.title("🌫 Smart IoT Air Quality Dashboard")
st.markdown(f"### 📍 Location: {city}")
st.markdown(f"🕒 Last Updated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

# ---------------- SENSOR DATA SIMULATION ----------------
pm25 = random.randint(10, 350)
pm10 = random.randint(20, 450)
co2 = random.randint(300, 2000)

# ---------------- AQI CLASSIFICATION ----------------
def calculate_aqi(pm25):
    if pm25 <= 50:
        return "Good", "🟢", "Air quality is satisfactory."
    elif pm25 <= 100:
        return "Moderate", "🟡", "Sensitive groups should reduce exposure."
    elif pm25 <= 200:
        return "Unhealthy", "🟠", "Wear masks and avoid outdoor activities."
    else:
        return "Hazardous", "🔴", "Health warning! Stay indoors."

aqi_status, color, advisory = calculate_aqi(pm25)

# ---------------- METRICS ----------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("PM2.5 (µg/m³)", pm25)
col2.metric("PM10 (µg/m³)", pm10)
col3.metric("CO2 (ppm)", co2)
col4.metric("AQI Status", f"{color} {aqi_status}")

# ---------------- ALERT SYSTEM ----------------
if aqi_status == "Hazardous":
    st.error(f"⚠ {advisory}")
elif aqi_status == "Unhealthy":
    st.warning(f"⚠ {advisory}")
else:
    st.success(f"✔ {advisory}")

# ---------------- DATA LOGGING ----------------
now = datetime.datetime.now()

new_data = {
    "Time": now,
    "City": city,
    "PM2.5": pm25,
    "PM10": pm10,
    "CO2": co2,
    "AQI_Status": aqi_status
}

df_new = pd.DataFrame([new_data])

try:
    df_existing = pd.read_csv("pollution_data.csv")
    df = pd.concat([df_existing, df_new], ignore_index=True)
except:
    df = df_new

df.to_csv("pollution_data.csv", index=False)

# ---------------- TREND ANALYSIS ----------------
st.subheader("📈 Pollution Trend Analysis")
st.line_chart(df[["PM2.5", "PM10", "CO2"]])

# ---------------- POLLUTANT COMPARISON ----------------
st.subheader("📊 Current Pollutant Comparison")
comparison_df = pd.DataFrame({
    "Pollutant": ["PM2.5", "PM10", "CO2"],
    "Value": [pm25, pm10, co2]
})
st.bar_chart(comparison_df.set_index("Pollutant"))

# ---------------- SEVERITY DISTRIBUTION ----------------
st.subheader("🥧 AQI Severity Distribution")
severity_counts = df["AQI_Status"].value_counts()
st.write(severity_counts)

# ---------------- PREDICTION SECTION ----------------
st.subheader("🔮 Simple AQI Prediction (Next Hour)")
predicted_pm25 = pm25 + random.randint(-10, 15)
predicted_status, _, _ = calculate_aqi(predicted_pm25)
st.info(f"Predicted PM2.5: {predicted_pm25} → Expected AQI: {predicted_status}")

# ---------------- DATA TABLE ----------------
st.subheader("📂 Historical Data Records")
st.dataframe(df.tail(10))

# ---------------- DOWNLOAD OPTION ----------------
st.download_button(
    label="⬇ Download Complete Dataset",
    data=df.to_csv(index=False),
    file_name="pollution_data.csv",
    mime="text/csv"
)

# ---------------- ABOUT SECTION ----------------
st.markdown("---")
st.markdown("## 📘 About This Project")
st.markdown("""
This Smart IoT Environmental Monitoring System simulates real-time air pollution monitoring 
using Python and Streamlit. It integrates AQI classification, health advisory alerts, 
time-series data logging, and predictive analytics.

### Technologies Used:
- Python
- Streamlit
- Pandas
- NumPy

### Future Enhancements:
- Real MQ135 Sensor Integration
- Cloud Database (Firebase / AWS)
- Machine Learning AQI Forecasting
- Smart City Integration
""")
