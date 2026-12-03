def ex_1():

    import sys

    max_1 = -sys.maxsize - 1 # Setting max_1 to -9223372036854775808
    min_1 = sys.maxsize # Setting min_1 to 9223372036854775807

    total_1 = 0
    total_2 = 0
    n_students = int(input("Enter the number of students in the class: "))
    for student in range(n_students):
        print(f"\nStudent number: {student + 1}")
        for subject in range(2):
            if subject == 0:
                result = float(input("Enter student mark for subject 1: "))
                total_1 += result
                
                # Finds the maximum and minimum of someone's grade, first iteration just sets the grade because min and max are the largest possible integers possible.
                if result > max_1:
                    max_1 = result
                if result < min_1:
                    min_1 = result
            else:
                total_2 += float(input("Enter student mark for subject 2: "))
    avg_subject_1 = total_1 / n_students
    avg_subject_2 = total_2 / n_students

    print(f"Average for subject 1 is: {avg_subject_1:.2f}")
    print(f"Average for subject 2 is: {avg_subject_2:.2f}")
    print("The lowest score for subject 1 is :", min_1)
    print("The highest score for subject 1 is :", max_1)

def ex_2():
    total_sales_euro = 0
    total_sales_qty = 0
    total_items_sold = 0

    while True:
        items_sold = int(input("Please enter the number of items in this sale (0 to exit): "))
        if items_sold == 0:
            print("Programs ending. Thank you!")
            break

        total_sales_qty += 1
        for item in range(items_sold):
            total_items_sold += 1
            total_sales_euro += float(input(f"Enter item price {item + 1}: "))

    average_sale_euro = total_sales_euro / total_sales_qty
    average_items_per_sale = total_items_sold / total_sales_qty
    
    print(f"Total sales: {total_sales_euro} euros")
    print(f"Average spend per sale: {average_sale_euro} euros")
    print(f"Average items sold per sale: {average_items_per_sale}")

exercises = {
    1: ex_1,
    2: ex_2,
    # 3: ex_3,
    # 4: ex_4,
    # 5: ex_5,
    # 6: ex_6,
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