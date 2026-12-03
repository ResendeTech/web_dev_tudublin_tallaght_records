while True:
    gender_bool = False

    h_mother_f_bool = False
    h_mother_i_bool = False

    h_father_f_bool = False
    h_father_i_bool = False

    choice = input("Enter 'y' to calculate a height, anything else to exit: ")
    if choice == 'y':
        while True:
            if not gender_bool:
                gender = input("Enter the gender of the child (1 for female, 0 for male): ")
            
            if not gender.isdigit() or int(gender) not in range(0, 2):
                print("Error, the value entered is either not 0, 1 or a number. Please try again")
                continue
            gender_bool = True
            
            if not h_mother_f_bool:
                height_mother_feet = input("Enter the height of the mother in feet (forego inches for now): ")
                if not height_mother_feet.isdigit() or int(height_mother_feet) != round(int(height_mother_feet)):
                    print("Error, please enter a whole number")
                    continue
                h_mother_f_bool = True

            if not h_mother_i_bool:
                height_mother_inches = input("Enter the remaining height of the mother in inches: ") 

                if not height_mother_inches.isdigit() or int(height_mother_inches) != round(int(height_mother_inches)):
                    print("Error, please enter a whole number")
                    continue
                if int(height_mother_inches) < 0 or int(height_mother_inches) > 11:
                    print("Error, please enter a whole number from 0 to 11.")
                    continue
                h_mother_i_bool = True

            
            height_mother_feet = int(height_mother_feet)
            height_mother_inches = int(height_mother_inches)
            
            height_mother = int((height_mother_feet) * 12) + height_mother_inches

            if not h_father_f_bool:
                height_father_feet = input("Enter the height of the father in feet (forego inches for now): ")

                if not height_father_feet.isdigit() or int(height_father_feet) != round(int(height_father_feet)):
                    print("Error, please enter a whole number")
                    continue
                h_father_f_bool = True

            if not h_father_i_bool:
                height_father_inches = input("Enter the remaining height of the father in inches: ")

                if not height_father_inches.isdigit() or int(height_father_inches) != round(int(height_father_inches)):
                    print("Error, please enter a whole number")
                    continue

                if int(height_father_inches) < 0 or int(height_father_inches) > 11:
                    print("Error, please enter a whole number from 0 to 11.")
                    continue
                h_father_i_bool = True
            
            height_father_feet = int(height_father_feet)
            height_father_inches = int(height_father_inches)

            height_father = (int(height_father_feet) * 12) + height_father_inches

            gender = int(gender)
            if gender == 0:
                HEIGHT_MALE_CHILD = int(((height_mother * 13/12) + height_father) / 2)
                son_in_feet = HEIGHT_MALE_CHILD // 12
                son_in_inches = HEIGHT_MALE_CHILD % 12
                print(f"Your future male child is estimated to grow to {round(son_in_feet)} feet and {round(son_in_inches)} inches")
                break
            else:
                HEIGHT_FEMALE_CHILD = int(((height_father * 12/13) + height_mother) / 2)
                daughter_in_feet = HEIGHT_FEMALE_CHILD // 12
                daughter_in_inches = HEIGHT_FEMALE_CHILD % 12
                print(f"Your future female child is estimated to grow to {round(daughter_in_feet)} feet and {round(daughter_in_inches)} inches")
                break
    else:   
        print("Goodbye!")
        break


