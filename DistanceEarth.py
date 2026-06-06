## 12

import math

t1 = int(input("Enter the latitude of point 1 : "))
g1 =  int(input("Enter the longitude of point 1 : "))
t2 =  int(input("Enter the latitude of point 2 : "))
g2 =  int(input("Enter the longitude of point 2 : "))

t1 = math.radians(t1)
g1 = math.radians(g1)
t2 = math.radians(t2)
g2 = math.radians(g2)

d = 6371.01 * math.acos(math.sin(t1) * math.sin(t2) + math.cos(t1) * math.cos(t2) * math.cos(g1 - g2))

print("distance : ", d, " km")
