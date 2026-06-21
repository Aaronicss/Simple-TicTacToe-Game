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
    while True:
        try:
            move = int(input("Enter your move: "))
            if arr[move-1] in ["O", "X"]:
                print("Select a different tile")
                continue
            arr[move-1] = "O"
            break
        except:
            print("Please make a valid input")

def computerMove(arr):
    numbers = [item for item in arr if isinstance(item, int)]
    computer_move = random.choice(numbers)
    index = arr.index(computer_move)
    arr[index] = "X"

def winChecker(arr):
        for a, b, c in win_condition:
            if arr[a] == arr[b] == arr[c]:
                if arr[a] == "O":
                    return "O"
                else:
                    return "X"
        return None

win_condition = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]
]

win = False
showBoard(arr)
while True:
    userMove(arr)

    win = winChecker(arr)
        
    if win == "O":
        showBoard(arr)
        print("Congratulations you won!")
        play_again = input("Do you want to play again? [y/n]? ")
        if play_again == "y":
            arr = [1, 2, 3, 4, "X", 6, 7, 8, 9]
            showBoard(arr)
            win = ""
            continue
        break

    if win == "X":
        showBoard(arr)
        print("Congratulations you lost!")
        play_again = input("Do you want to play again? [y/n]? ")
        if play_again == "y":
            arr = [1, 2, 3, 4, "X", 6, 7, 8, 9]
            showBoard(arr)
            win = ""
            continue
        break
    
    computerMove(arr)
    showBoard(arr)
    
    win = winChecker(arr)

    if win == "O":
        showBoard(arr)
        print("Congratulations you won!")
        play_again = input("Do you want to play again? [y/n]? ")
        if play_again == "y":
            arr = [1, 2, 3, 4, "X", 6, 7, 8, 9]
            showBoard(arr)
            win = ""
            continue
        break

    if win == "X":
        showBoard(arr)
        print("Congratulations you lost!")
        play_again = input("Do you want to play again? [y/n]? ")
        if play_again == "y":
            arr = [1, 2, 3, 4, "X", 6, 7, 8, 9]
            showBoard(arr)
            win = ""
            continue
        break

    # Check if draw
    if all(isinstance(item, str) for item in arr):
        print("Its a draw!")
        play_again = input("Do you want to play again? [y/n]? ")
        if play_again == "y":
            arr = [1, 2, 3, 4, "X", 6, 7, 8, 9]
            showBoard(arr)
            continue
        break