print('if elif else - Exercise')
# Create a calculator which handles +,-,*,/ and outputs answer based on the mode/ operator used
# Hint: use 3 separate inputs 
# Bonus: Extend functionality with extra mode so it also does celsius to fahrenheit conversion
# formula is: temp in C*9/5 + 32 = temp in f

mode = input(" select a mode for calculation  + , -  , * ,  / , and f is celsius to fahranheit for calculation")

num1=float(input("add number for the calculator or add number for the calculation of fahreheit"))

if mode != "f":
     num2=float(input("add number for the calculator"))
if mode ==  "+": 
    print(f" addition: {num1+num2}")
elif mode == "-":
    print(f" subraction: {num1-num2}")
elif mode == "*":
    print(f"multiplication: {num1*num2}")
elif mode == "/":
    print(f"division: {num1/num2}")
elif mode == "f": 
     num3 = (num1 * 9/5 + 32)
     print(f"fahranheit: {num3}")
else:
    print("Calculation complete")