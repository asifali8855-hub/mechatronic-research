# 🚨 Disaster Management Weather System

A comprehensive web-based disaster management system that monitors weather conditions in real-time and assesses disaster risks. Perfect for emergency management agencies, disaster response teams, and community safety centers.

## Features

✅ **Real-Time Weather Monitoring**
- Temperature tracking
- Wind speed alerts
- Precipitation monitoring
- Humidity levels

✅ **Disaster Risk Assessment**
- Automated risk scoring (0-10 scale)
- Critical alerts for extreme weather
- Disaster-specific warnings (floods, heat waves, storms, etc.)

✅ **Multi-Location Support**
- Monitor single custom locations
- Pre-configured disaster hotspots
- Easy location switching

✅ **Emergency Resources**
- Quick access emergency contacts
- Action recommendations based on risk level
- Evacuation guidance

✅ **Professional Dashboard**
- Color-coded risk levels (Red/Orange/Green)
- Daily forecasts with multiple metrics
- Live data updates every hour
- Responsive design for all devices

## Installation

### Step 1: Ensure Virtual Environment is Active
```bash
# On Windows
.\khan\Scripts\activate

# On Mac/Linux
source khan/bin/activate
```

### Step 2: Install All Dependencies
```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install streamlit requests-cache retry-requests pandas
```

### Step 3: Run the Application
```bash
streamlit run temperature_monitor.py
```

The app will open automatically in your browser at `http://localhost:8501`

## How to Use

### 1. **Select Location Type**
   - **Single Location**: Enter custom latitude/longitude for specific area
   - **Multiple Locations**: Automatically shows predefined disaster-prone locations

### 2. **Monitor Current Conditions**
   - View 4 key metrics: Temperature, Wind Speed, Precipitation, Humidity
   - Risk assessment updates automatically

### 3. **Understand Risk Levels**
   - 🔴 **CRITICAL (8-10)**: Immediate action required - evacuation recommended
   - 🟠 **HIGH (5-7)**: Be prepared - stay alert and prepare supplies
   - 🟢 **SAFE (0-4)**: Normal conditions - maintain preparedness

### 4. **Follow Recommendations**
   - App provides specific action steps based on current risk
   - Emergency contacts available in sidebar
   - Daily forecast helps plan ahead

### 5. **Share Updates**
   - Screenshots or reports can be sent to disaster management teams
   - Data refreshes automatically every hour

## Weather Parameters Explained

| Parameter | Warning Threshold | Critical Threshold | Disaster Type |
|-----------|-------------------|-------------------|---------------|
| Temperature | 40°C | 45°C | Heat Wave / Heat Stress |
| Temperature | -10°C | -20°C | Blizzard / Avalanche |
| Wind Speed | 40 km/h | 60 km/h | Storm / Tornado |
| Precipitation | 20 mm | 50 mm | Flash Flood |
| Heat + Humidity | >30°C + >80% RH | - | Heat Stress |

## Emergency Contacts (Afghanistan Example)
- **National Emergency**: 119
- **Fire Department**: 118
- **Ambulance**: 115
- **Disaster Management**: +93-771-200-200

## Data Source
- **API**: Open-Meteo (Free, No API Key Required)
- **Update Frequency**: Hourly
- **Coverage**: Global
- **Accuracy**: High-resolution weather data

## System Requirements
- Python 3.8+
- Internet connection
- Modern web browser
- 50MB disk space

## Troubleshooting

### App won't start
```bash
# Verify all packages are installed
pip list | findstr "streamlit requests-cache"

# If missing, reinstall
pip install -r requirements.txt
```

### Data not updating
- Check internet connection
- Clear cache: Delete `.cache` folder
- Restart the app

### Wrong coordinates
- Open sidebar and adjust latitude/longitude
- Find correct coordinates: https://www.latlong.net/

## Customization

Edit the locations in the code (around line 128):
```python
locations = [
    {"name": "Your City, Country", "lat": 34.52, "lon": 69.17},
    # Add more locations...
]
```

Update emergency contacts (around line 59):
```python
st.sidebar.write("""
- **Your Emergency**: [Number]
- **Your Fire**: [Number]
""")
```

## Performance Notes
- First load: ~3-5 seconds (API call)
- Subsequent loads: <1 second (cached data)
- Hourly refresh: Automatic
- Memory usage: ~50-100MB

## License
Free for disaster management and community safety use.

## Support
For issues or questions, check the code comments or review the Open-Meteo API documentation:
https://open-meteo.com/

---

**Last Updated**: May 2026
**Version**: 2.0 (Disaster Management Edition)
# mechatronics-research-journey
