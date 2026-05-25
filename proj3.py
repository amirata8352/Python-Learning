# =================================================================
# Project Name: Sensor Voltage Calibration & Monitoring System
# Description: Simulates a 5-step sensor calibration loop. Tracks 
#              absolute deviation from reference voltage, triggers 
#              emergency alerts, and evaluates system stability.
# Developer   : AmirAta
# =================================================================

print("==========================================")
print("⚡ VOLTAGE CALIBRATION & MONITORING SYSTEM")
print("==========================================")

ReferenceVoltage = 220.00
TotalDifference = 0
success = True

for num in range(1, 6):
    Voltage = float(input("Enter the Voltage: "))
    Difference = abs(Voltage - ReferenceVoltage)
    
    if Difference >= 5:
        print("Difference is too much, program is stopping!..")
        success = False
        break
        
    TotalDifference += Difference

print("\n-----------------")
if success == True:
    print("Calibration completed successfully!")
    print(f"The mid of Differences is {TotalDifference / num}V\nOver!")
else:
    print("Program failed because of too much voltage differences.")
print("-----------------")