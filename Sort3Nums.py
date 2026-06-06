## 33

import math

a = int(input("enter the 1st number "))
b = int(input("enter the 1st number "))
c = int(input("enter the 1st number "))

print(min(a,b,c))
m = (a + b + c) - min(a,b,c) - max(a,b,c)
print (m)
print(max(a,b,c))


