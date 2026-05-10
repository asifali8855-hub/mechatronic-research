try:
    import streamlit as st
except ImportError as exc:
    raise ImportError(
        "streamlit is required to run this app. Install it with 'pip install streamlit'."
    ) from exc

import requests_cache
from retry_requests import retry
import pandas as pd
import datetime

# Page configuration
st.set_page_config(
    page_title="Disaster Management Weather System",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for emergency styling
st.markdown("""
    <style>
    .emergency-alert {
        background-color: #ff4444;
        color: white;
        padding: 20px;
        border-radius: 5px;
        font-weight: bold;
        font-size: 18px;
    }
    .warning-alert {
        background-color: #ff9800;
        color: white;
        padding: 15px;
        border-radius: 5px;
        font-weight: bold;
    }
    .safe-alert {
        background-color: #4caf50;
        color: white;
        padding: 15px;
        border-radius: 5px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# Main title with icon
st.title("🚨 Disaster Management Weather System")
st.markdown("---")

# Setup API client
cache_session = requests_cache.CachedSession('.cache', expire_after=3600)
retry_session = retry(cache_session, retries=5, backoff_factor=0.2)

# API URL
url = "https://api.open-meteo.com/v1/forecast"

# Sidebar - Location Management
st.sidebar.header("📍 Location Management")
location_option = st.sidebar.radio("Select Location Type:", ["Single Location", "Multiple Locations"])

if location_option == "Single Location":
    col1, col2 = st.sidebar.columns(2)
    with col1:
        latitude = st.number_input("Latitude", value=34.01, format="%.2f")
    with col2:
        longitude = st.number_input("Longitude", value=71.58, format="%.2f")
    locations = [{"name": f"Location ({latitude}, {longitude})", "lat": latitude, "lon": longitude}]
else:
    locations = [
        {"name": "Kabul, Afghanistan", "lat": 34.52, "lon": 69.17},
        {"name": "Herat, Afghanistan", "lat": 34.34, "lon": 62.20},
        {"name": "Kandahar, Afghanistan", "lat": 31.99, "lon": 65.71},
        {"name": "Mazar, Afghanistan", "lat": 36.79, "lon": 67.11},
    ]

# Sidebar - Emergency Contacts
st.sidebar.header("📞 Emergency Contacts")
st.sidebar.write("""
- **National Emergency**: 119
- **Fire Department**: 118
- **Ambulance**: 115
- **Disaster Management**: +93-771-200-200
""")

# Function to fetch weather data
@st.cache_data(ttl=3600)
def fetch_weather_data(lat, lon):
    """Fetch comprehensive weather data from Open-Meteo API"""
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": ["temperature_2m", "precipitation", "windspeed_10m", "relative_humidity_2m"],
        "daily": ["temperature_2m_max", "temperature_2m_min", "precipitation_sum", "windspeed_10m_max"],
        "timezone": "auto"
    }
    try:
        response = retry_session.get(url, params=params)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"Error fetching data: {e}")
        return None

# Function to assess disaster risk
def assess_disaster_risk(temp, wind_speed, precipitation, humidity):
    """Assess overall disaster risk based on weather parameters"""
    risk_score = 0
    alerts = []
    
    # Temperature assessment
    if temp > 45:
        risk_score += 4
        alerts.append("🔴 CRITICAL: Extreme heat - Heat waves/bushfires risk")
    elif temp > 40:
        risk_score += 3
        alerts.append("🟠 HIGH: Very high temperature - Heat stress risk")
    elif temp < -20:
        risk_score += 4
        alerts.append("🔴 CRITICAL: Extreme cold - Blizzard/avalanche risk")
    elif temp < -10:
        risk_score += 3
        alerts.append("🟠 HIGH: Severe cold - Frostbite/hypothermia risk")
    
    # Wind speed assessment
    if wind_speed > 100:
        risk_score += 5
        alerts.append("🔴 CRITICAL: Violent storm - Cyclone/tornado risk")
    elif wind_speed > 60:
        risk_score += 4
        alerts.append("🔴 CRITICAL: Severe storm - High wind damage risk")
    elif wind_speed > 40:
        risk_score += 3
        alerts.append("🟠 HIGH: Strong winds - Property damage risk")
    elif wind_speed > 25:
        risk_score += 1
        alerts.append("🟡 MODERATE: Elevated wind speeds")
    
    # Precipitation assessment
    if precipitation > 100:
        risk_score += 5
        alerts.append("🔴 CRITICAL: Extreme rainfall - Flash flood risk")
    elif precipitation > 50:
        risk_score += 4
        alerts.append("🔴 CRITICAL: Heavy rainfall - Flood risk")
    elif precipitation > 20:
        risk_score += 2
        alerts.append("🟠 HIGH: Significant rainfall - Drainage concerns")
    elif precipitation > 5:
        risk_score += 1
        alerts.append("🟡 MODERATE: Light rainfall")
    
    # Humidity assessment (high humidity + heat = heat stress)
    if temp > 30 and humidity > 80:
        risk_score += 2
        alerts.append("🟠 HIGH: High heat + humidity - Heat stress risk")
    
    return min(risk_score, 10), alerts

# Display data for each location
for location in locations:
    st.header(f"📍 {location['name']}")
    
    weather_data = fetch_weather_data(location['lat'], location['lon'])
    
    if weather_data:
        # Extract current values
        current_temp = weather_data["hourly"]["temperature_2m"][0]
        current_wind = weather_data["hourly"]["windspeed_10m"][0]
        current_precip = weather_data["hourly"]["precipitation"][0]
        current_humidity = weather_data["hourly"]["relative_humidity_2m"][0]
        
        # Assess disaster risk
        risk_score, risk_alerts = assess_disaster_risk(
            current_temp, current_wind, current_precip, current_humidity
        )
        
        # Display metrics in columns
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("🌡️ Temperature", f"{current_temp:.1f}°C")
        with col2:
            st.metric("💨 Wind Speed", f"{current_wind:.1f} km/h")
        with col3:
            st.metric("💧 Precipitation", f"{current_precip:.1f} mm")
        with col4:
            st.metric("💦 Humidity", f"{current_humidity:.0f}%")
        
        st.markdown("---")
        
        # Risk Assessment Display
        st.subheader("⚠️ Risk Assessment")
        
        if risk_score >= 8:
            st.markdown(f'<div class="emergency-alert">🔴 CRITICAL RISK LEVEL: {risk_score}/10 - IMMEDIATE ACTION REQUIRED</div>', unsafe_allow_html=True)
        elif risk_score >= 5:
            st.markdown(f'<div class="warning-alert">🟠 HIGH RISK LEVEL: {risk_score}/10 - Be Prepared</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="safe-alert">🟢 SAFE: Risk Level {risk_score}/10</div>', unsafe_allow_html=True)
        
        # Display alerts
        if risk_alerts:
            st.subheader("Active Alerts:")
            for alert in risk_alerts:
                st.warning(alert)
        
        # Daily forecast
        st.subheader("📅 Daily Forecast")
        daily_temps_max = weather_data["daily"]["temperature_2m_max"][:5]
        daily_temps_min = weather_data["daily"]["temperature_2m_min"][:5]
        daily_precip = weather_data["daily"]["precipitation_sum"][:5]
        daily_wind = weather_data["daily"]["windspeed_10m_max"][:5]
        
        forecast_df = pd.DataFrame({
            "Day": [f"Day {i+1}" for i in range(5)],
            "Max Temp (°C)": daily_temps_max,
            "Min Temp (°C)": daily_temps_min,
            "Precipitation (mm)": daily_precip,
            "Max Wind (km/h)": daily_wind
        })
        
        st.dataframe(forecast_df, width='stretch')
        
        # Action recommendations
        st.subheader("🎯 Recommendations")
        if risk_score >= 8:
            st.error("✓ EVACUATE if in high-risk area")
            st.error("✓ Move to designated shelter/safe zone")
            st.error("✓ Contact local disaster management authority")
            st.error("✓ Stock emergency supplies (water, food, medicine)")
        elif risk_score >= 5:
            st.warning("✓ Stay alert and monitor updates")
            st.warning("✓ Prepare emergency kit (water, food, medicine)")
            st.warning("✓ Keep communication devices charged")
            st.warning("✓ Know evacuation routes in your area")
        else:
            st.success("✓ Normal conditions - Stay vigilant")
            st.success("✓ Maintain emergency preparedness")
            st.success("✓ Regular safety checks")
        
        st.markdown("---")
    else:
        st.error(f"Failed to fetch data for {location['name']}")

# Footer with last update time
st.sidebar.markdown("---")
st.sidebar.write(f"Last Updated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
st.sidebar.write("Data Source: Open-Meteo (Free Weather API)")
st.sidebar.write("🔄 Data refreshes every hour")