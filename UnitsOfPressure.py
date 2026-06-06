## 31
# 1 kPa = 0.145 psi
# 1 kPa = 7.500 mm of Hg column
# 1 kPa = 0.0099 atm

a = float(input("enter the pressure in kilopascals "))
psi = a * 0.145
mmHg = a * 7.500
atm = a * 0.0099

print(a, "kPa = ", psi, " pounds per sqare inch")
print(a, "kPa = ", mmHg, " millimetres of mercury")
print(a, "kPa = ", atm, " atmospheres")
