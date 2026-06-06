## 27

import math

var = int(input("enter the year "))
a = var % 19
b = var // 100
c = var % 100
d = b // 4
e = b % 4
f = math.floor((b + 8)/25)
g = math.floor((b - f + 1)/3)
h = ((19*a) + b - d - g + 15) % 30
i = math.floor((c/4))
k = math.floor((c%4))
l = (32 + 2*e + 2*i - h - k) % 7
m = math.floor((a + 11*h + 22*l)/451)
month = math.floor((h + l - 7*m + 114)/31)
day = ((h + 1 - 7*m + 114)%31) + 1

print("Date of Easter : ",day,"/",month,"/",var )
