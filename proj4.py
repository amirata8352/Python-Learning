# ====================================================================
# Project Name: Furnace Temperature Monitoring & Control System
# Description: Monitors furnace temperature logs, handles automatic 
#              boosting/cooling commands, and evaluates overall system 
#              stability with average metrics.
# Developer   : AmirAta
# ====================================================================

print("===========================================")
print("🔥 FURNACE TEMPERATURE MONITORING SYSTEM")
print("===========================================")

is_running = True
rounds = 0
Total = 0

print("The temperature should be between 140 to 160\nPlease Enter the temperature or Enter exit to finish or If you are finished Enter done")

while is_running:
    user_input = input()
    
    if user_input == "exit":
        print("exiting..")
        break
        
    elif user_input == "done":
        if rounds > 0:
            print(f"Operation is completed.\nThe mid of the temperature is {Total/rounds} ")
        else:
            print("Something is wrong...\nPlease restart the application")
        break
        
    else:
        temperature = float(user_input)
        
        if 0 <= temperature <= 139:
            rounds += 1
            Total += temperature
            
            preset = True
            while preset:
                command = input("Warning: Low Temperature! Boost the Heating Elements\nEnter 0 to start the boosting\n")
                
                if command == "0":
                    print("Boosting started")
                    preset = False
                elif command == "1":
                    print("Command is not right for this situation\nPlease Enter the best command")
                    preset = False
                else:
                    print("Command does not exist\nplease enter again!")
                    
        elif temperature > 160:
            rounds += 1
            Total += temperature
            
            preset = True
            while preset:
                command = input("Warning: High Temperature! Turn on the Cooling System\nEnter 1 to start the boosting")
                
                if command == "1":
                    print("Cooling started")
                    preset = False
                elif command == "0":
                    print("Command is not right for this situation\nPlease Enter the best command")
                    preset = False
                else:
                    print("Command does not exist\nplease enter again!")
                    
        else:
            print("Temperature is Normal")
            rounds += 1
            Total += temperature
print("-----------------")