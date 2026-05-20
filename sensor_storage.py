sensor_data = [ 45 , 55, 23 , 66 ,78 , 53, 78, 95]
print(sensor_data)
print(max(sensor_data))  # Output: 95
print(min(sensor_data))  # Output: 23
print(sum(sensor_data))  # Output: 43
print(len(sensor_data))  # Output: 8
average = sum(sensor_data) / len(sensor_data)
print(average)  # Output: 59.125
print(sorted(sensor_data))  # Output: [23, 45, 53, 55, 66, 78, 78, 95]  
if average > 40:
    print("Average is above 60 and it dangerous")
else:    print("Average is below 60 and it is safe")
