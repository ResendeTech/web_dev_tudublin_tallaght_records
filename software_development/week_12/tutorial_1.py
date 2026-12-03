def ex_1():
    for i in range(1, 11):
          for j in range(1, 11):
            print(f"{i} * {j} = {i * j}")
    
    # Cooler version
    for i in range(1, 11):
        for j in range(1, 11):
            print(i * j, end="\t")
        print() # makes a new line for the table

def ex_2():
    i = 1
    j = 1
    while i <= 10:
        while j <= 10:
            print(f"{i} * {j} = {i * j}")
            j += 1
        j = 1
        i += 1
    
    # Or the coooler way!
    i = 1
    j = 1
    while i <= 10:
        while j <= 10:
            print(i * j, end="\t")
            j += 1
        print()
        j = 1
        i += 1

def ex_3():
    rows = int(input("how many rows you want? "))
    cols = int(input("how many columns you want? "))
    n_row = 0
    n_col = 0
    while n_row < rows:
        while n_col < cols:
            print("*", end="")
            n_col += 1
        print()
        n_col = 0
        n_row += 1

def ex_4():
    i = 1
    j = 1
    while i <= 5:
        while j <= i:
            print(str(i), end="")
            j += 1
        print()
        j = 1
        i += 1

def ex_5():
    sum = int(input("Input a number between 2 and 12: "))
    i = 1
    j = 1
    counter = 0
    while i <= 6:
        while j <= 6:
            if i + j == sum:
                counter += 1
                print(f"{i} + {j} = {i + j}")
            j += 1
        j = 1
        i += 1
    print(f"There are {counter} combinations that equal {sum} from 2 dice")

def ex_6():
    size = int(input("Enter size of square: "))
    for row in range(1, size + 1):
        for col in range(1, size + 1):
            if 1 < row < size and 1 < col < size:
                    print(" ", end="")
            else:
                print("X", end="")
        print()        

def ex_7():
    s = "abcdefgh"

    for i in range(len(s)):
        if i % 3 == 0:
            print(s[i], end="")

def ex_8():
    for i in range(1, 4):
        for j in range(1, 4):
            print(i * j, end=" ")
        print()

               
               



exercises = {
    1: ex_1,
    2: ex_2,
    3: ex_3,
    4: ex_4,
    5: ex_5,
    6: ex_6,
    # 7: ex_7,
    # 8: ex_8,
    # 9: ex_9,
    # 10: ex_10
}

while True:
    exercise_choice = int(input("Which exercise do you want to choose? If you want every exercise, type '100':  "))

    if int(exercise_choice) in exercises:
        exercises[exercise_choice]()
    elif exercise_choice == 100:
            for exercise in exercises.values():
                exercise()
    else:
        print("Invalid number. Please input another number")