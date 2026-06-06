a = float( input ("Enter a price of the food"))
tip = float ((18 * a)/100)
tax = float ((12 * a)/100)
a = a + tax + tip
new_tip = f"{tip:.2f}"
new_tax = f" {tax:.2f}"


print ("Total : ",a, " tip : ", new_tip, " tax : ",new_tax, sep="\n" )