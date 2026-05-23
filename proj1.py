# ====================================================================
# Project Name: Server Room Environmental Monitoring System
# Description: Monitors room temperature and humidity independently 
#              to trigger safety alerts for cooling and short-circuits.
# Developer   : AmirAta
# ====================================================================

print("=========================================")
print("🌡️ SERVER ROOM ENVIRONMENTAL MONITOR 🖥️")
print("=========================================")

Temperature = float(input("Please enter the Temperature of the room (Standard: 18 to 24): "))
Humidity = float(input("Please enter the Humidity of the room (Standard: below 60%): "))

if Temperature > 24:
    print("WARNING: Temperature is too high! Activate auxiliary cooling.")
elif Temperature < 18:
    print("WARNING: Temperature is too low!")
else: 
    print("Temperature is normal")

if Humidity >= 60:
    print("WARNING: High humidity detected! Risk of short circuit.")
else: 
    print("Humidity is normal")

print("Over")
print("-----------------")