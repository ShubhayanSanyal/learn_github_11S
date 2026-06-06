## 32

a = int(input("Enter a 4 digit number "))
sum,d = 0,0
if a > 9999 or a < 1000:
    print("invalid")
else :
    for i in range (0,4):
        d = a % 10
        sum += d
        a= int(a/10)

    print ("the sum of digits is: ", sum)
