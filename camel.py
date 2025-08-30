x = input("camelCase: ")
y = ""

for i in x:
    if i >= "A" and i <= "Z":
        y = y + "_" + i.lower()
    else:
        y = y + i
    
print(y)