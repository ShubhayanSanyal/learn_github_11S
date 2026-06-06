## 34
a = int(input("Enter the number of day old bread "))
n = (a * (250 * ((60/100))))
x = ((250 * a) - n)
y = 250 * a

a = f"{a:.2f}"
n = f"{n:.2f}"
x = f"{x:.2f}"
y = f"{y:.2f}"
print("The original price is Rs. ",y)
print("The discount is Rs. ",n)
print("The total price is Rs. ",x)
