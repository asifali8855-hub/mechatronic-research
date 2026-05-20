sensor ={
    "temperature": 25,
    "humidity": 60,
    "water_level": 80,
    "smoke": 23
}
heat_index = (sensor["temperature"] * 1.8) + 32
print("Heat Index:", heat_index)
print(sensor["temperature"])
print(sensor["humidity"])
print(sensor["water_level"])
print(sensor["smoke"])  
if sensor["temperature"] > 30:
    print("Temperature is above 30 degrees, it is hot.")
else:    print("Temperature is below 30 degrees, it is comfortable.")
if sensor["humidity"] > 70:
    print("Humidity is above 70%, it is humid.")
else:    print("Humidity is below 70%, it is dry.")
if sensor["water_level"] > 75:
    print("Water level is above 75%, it is high.")
else:    print("Water level is below 75%, it is low.")  
