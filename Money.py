## 13

a = int(input("Enter the number of cents : "))
t = a // 200
a = a % 200
l = a // 100
a = a % 100
q = a // 25
a = a % 25
d = a // 10
a = a % 10
n = a // 5
a = a % 5
p = a

print("No. of toonies : ",t)
print("No. of loonies : ",l)
print("No. of quarters : ",q)
print("No. of dimes : ",d)
print("No. of nickels : ",n)
print("No. of pennies : ",p)

