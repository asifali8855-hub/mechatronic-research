def check_temperature(temp):
    if temp < 0:
        return "Freezing"
    elif 0 <= temp < 15:
        return "Cold"
    elif 15 <= temp < 25:
        return "Warm"
    else:
        return "Hot"
    
check_temperature(-5)  # Output: "Freezing"
check_temperature(200)  # Output: "Hot"
check_temperature(10)  # Output: "Cold"
check_temperature(20)  # Output: "Warm"
check_temperature(0)   # Output: "Cold"
print(check_temperature(-5))  # Output: "Freezing"
print(check_temperature(200))  # Output: "Hot"
print(check_temperature(10))  # Output: "Cold"          
print(check_temperature(20))  # Output: "Warm"
