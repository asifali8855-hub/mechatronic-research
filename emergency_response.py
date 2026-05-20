def emergency_system(smoke, fire):

    if smoke and fire:
        print("Activate Alarm")

    elif smoke:
        print("Check Smoke Source")

    else:
        print("System Safe")


emergency_system(True, True)
emergency_system(True, False)
def emergency(wheather, traffic):

    if wheather and traffic :
        print("Delay Travel Plans")
    elif wheather:
        print("Drive Cautiously")
    else:
        print("Travel Plans On Schedule")   

emergency(True, True)
emergency(True, False)
emergency(False, True)
emergency(False, False) 
print(emergency(True, True))
print(emergency(True, False))
print(emergency(False, True))
print(emergency(False, False))