import random
arr = [1, 2, 3, 4, "X", 6, 7, 8, 9]

def showBoard(arr):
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

def userMove(arr):
    move = int(input("Enter your move: "))
    arr[move-1] = "O"
    print(arr)

def computerMove(arr):
    numbers = [item for item in arr if isinstance(item, int)]
    computer_move = random.choice(numbers)
    index = arr.index(computer_move)
    arr[index] = "X"

showBoard(arr)
userMove(arr)
computerMove(arr)
showBoard(arr)
userMove(arr)
computerMove(arr)

win_condition = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]
]


# if arr == win_condition:
#     return win
# return no win yet