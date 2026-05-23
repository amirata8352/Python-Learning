# ====================================================================
# Project Name: Quality Control & Automated Part Sorting System
# Description: Evaluates component dimensions (Length & Weight).
# Developer   : AmirAta
# ====================================================================

print("=========================================")
print("🤖 INDUSTRIAL QUALITY CONTROL SYSTEM 🤖")
print("=========================================")

Length = float(input("Please Enter the Length of the object per mm (Standard: 45 to 50): "))
Weight = float(input("please Enter the Weight of the Object per gr (Standard: 90 to 110): "))

if Weight > 90 and Weight < 110:
    if Length < 50 and Length > 45:
        print("STATUS: Quality Approved. Part is ready to pack.")
    elif Length > 50:
        print("STATUS: Dimensions out of range. Send to Rework station")
elif Weight < 90: 
    print("CRITICAL: Underweight! Move part to Scrap bin")
else:
    print("STATUS: Rejected. Unspecified defect.")

print("Over")
print("----------------")