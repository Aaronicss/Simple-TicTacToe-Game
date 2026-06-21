arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
counter = 0

for x in range(3):
    print("+-------",end="")
print("+")
for x in range(3):
    for x in range(3):
        print("|       ",end="")
    print("|")
    for y in range(3):
        print(f"|   {arr[counter]}   ",end="")
        counter+=1
    print("|") 
    for x in range(3):
        print("|       ",end="")
    print("|")    
    for x in range(3):
        print("+-------",end="")
    print("+")

    for x in range(3):
        pass