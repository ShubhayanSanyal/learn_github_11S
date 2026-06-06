## 23

import math

n = int(input("Enter n : "))
s = int(input("Enter s : "))

a = (n * s * s)/(4 * math.tan(math.pi/n))

print ("Area : ",a)
