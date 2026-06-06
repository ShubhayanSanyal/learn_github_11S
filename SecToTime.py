## 25

s = int(input("Enter time in seconds: "))
d = s // 86400
s = s % 86400
h = s // 3600
s = s % 3600
m = s // 60
s = s % 60
print(f"{d}:{h:02}:{m:02}:{s:02}")
