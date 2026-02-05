# BMI Calculator Program

print("🧮 Welcome to BMI Calculator")

# Taking input from user
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

# BMI formula
bmi = weight / (height * height)

print("\nYour BMI is:", round(bmi, 2))

# Checking BMI category
if bmi < 18.5:
    print("Category: Underweight")
elif bmi >= 18.5 and bmi < 25:
    print("Category: Normal weight")
elif bmi >= 25 and bmi < 30:
    print("Category: Overweight")
else:
    print("Category: Obese")
