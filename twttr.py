x = input("Input: ")
vowel = "AEIOUaeiou"
y = ""

for i in x:
    if vowel.find(i) == -1:
        y += i
        
print(y)