import streamlit as st
import random
import pandas as pd
import time

st.set_page_config(page_title="IoT Pollution Monitoring", layout="wide")

st.title("🌍 IoT Based Pollution Monitoring System")
st.subheader("Real-Time Air Quality Monitoring Dashboard")

# Simulated Sensor Values
pm25 = random.randint(10, 200)
pm10 = random.randint(20, 300)
co2 = random.randint(300, 1000)

col1, col2, col3 = st.columns(3)

col1.metric("PM2.5 Level", pm25)
col2.metric("PM10 Level", pm10)
col3.metric("CO2 Level", co2)

# AQI Calculation
def calculate_aqi(pm25):
    if pm25 <= 50:
        return "Good"
    elif pm25 <= 100:
        return "Moderate"
    elif pm25 <= 150:
        return "Unhealthy for Sensitive Groups"
    elif pm25 <= 200:
        return "Unhealthy"
    else:
        return "Hazardous"

aqi_status = calculate_aqi(pm25)
if aqi_status == "Hazardous":
    st.error("⚠ ALERT: Air Quality is Hazardous!")
elif aqi_status == "Unhealthy":
    st.warning("⚠ Warning: Air Quality is Unhealthy")
else:
    st.success("Air Quality is Acceptable")


st.subheader(f"AQI Status: {aqi_status}")

# Save Data
data = {
    "PM2.5": pm25,
    "PM10": pm10,
    "CO2": co2
}

df = pd.DataFrame([data])
df.to_csv("pollution_data.csv", mode='a', header=False, index=False)

# Show Graph
history = pd.read_csv("pollution_data.csv", names=["PM2.5", "PM10", "CO2"])
st.line_chart(history)
time.sleep(5)
st.rerun()

