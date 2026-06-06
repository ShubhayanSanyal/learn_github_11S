## 22

p = int(input("Enter the pressure : "))
v = int(input("Enter the volume : "))
t = int(input("Enter the temperature : "))

t = t + 273.15
n = (p * v)/(8.314*t)

print("amount : ",n," moles")
