## 21

import math

a = int(input("Enter the first side "))
b = int(input("Enter the first side "))
c = int(input("Enter the first side "))

s =  (a + b + c)/2

ar = math.sqrt(s*(s-a)*(s-b)*(s-c))

print ("Area : ", ar)
