# BMi Calculator
height = float(input("Enter your height in meters: "))
weight = float(input("Enter your weight in kg: "))  

# Calculating BMI
bmi = weight / (height ** 2)

# using round function to limit decimal places
bmi_rounded = round(bmi,2)

print("Your BMI is: " + str(bmi_rounded))