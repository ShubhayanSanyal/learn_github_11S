## 19

m = int(input("Enter the mass of water : "))
t = int(input("Enter the temperature change of water : "))

e = m * 4.186 * t

print ("required energy : ",e," J ")

cost = ((8.9 * e) / 3600000 )

print("Cost : Rs. ",cost)
