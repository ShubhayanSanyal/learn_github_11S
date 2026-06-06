## 24

d = int(input("Enter number of days : "))
h = int(input("Enter number of hours : "))
m = int(input("Enter number of minutes : "))
s = int(input("Enter number of seconds : "))

fs = (86400*d) + (3600*h) + (60*m) + s

print ("Total time : ", fs, " seconds")
