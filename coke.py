summ = 50

while summ > 0:
    print("Amount due: " + str(summ))
    x = input("Insert coin: ")
    if x == "25" or x == "10" or x == "5":
        summ = summ - int(x)

print("Change owed: " + str(abs(summ)))