## 28

height = float(input("Enter height in metres: "))
weight = float(input("Enter weight in kilograms: "))

bmi = weight / (height * height)

print("BMI =", round(bmi, 2))
