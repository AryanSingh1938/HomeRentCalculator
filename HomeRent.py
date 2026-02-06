# Home_Rent = int(input("Enter your flat rent:"))
# Food = int(input("Enter the amount of food you ordered:"))
# Electricity = int(input("Enter the total electricity spend:"))
# charge_per_unit = int(input("Enter charge per unit:"))
# No_of_roomates = int(input("Enter total no. of roommates"))

# Total_ElectricityBill = Electricity*charge_per_unit

# Total_home_rent = (Home_Rent+Food+Total_ElectricityBill)/No_of_roomates
# print("Total RoomRent of each individual is:",Total_home_rent)

import time
import sys

def typing_animation(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

Home_Rent = int(input("Enter your flat rent: "))
Food = int(input("Enter the amount of food you ordered: "))
Electricity = int(input("Enter the total electricity spend: "))
charge_per_unit = int(input("Enter charge per unit: "))
No_of_roomates = int(input("Enter total no. of roommates: "))

Total_ElectricityBill = Electricity * charge_per_unit
Total_home_rent = (Home_Rent + Food + Total_ElectricityBill) / No_of_roomates

typing_animation("\nCalculating your share...")
time.sleep(1)

typing_animation(f"✨ Each roommate should pay: ₹{Total_home_rent:.2f}")
