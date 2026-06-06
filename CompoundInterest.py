## 9
a = int(input("Enter the principal "))
i = 1
for i in range(1,4) :
    b = a*((1 + 4/100)**i)
    nb = f"{b:.2f}"
    print(f"amount in year {i} is", nb)
