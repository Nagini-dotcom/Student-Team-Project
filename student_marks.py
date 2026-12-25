# Student Marks Management System

name = input("Enter student name: ")

try:
    mark1 = int(input("Enter Subject 1 marks: "))
    mark2 = int(input("Enter Subject 2 marks: "))
    mark3 = int(input("Enter Subject 3 marks: "))

    if (mark1 < 0 or mark1 > 100 or
        mark2 < 0 or mark2 > 100 or
        mark3 < 0 or mark3 > 100):

        print("Invalid marks entered. Marks must be between 0 and 100.")

    else:
        total = mark1 + mark2 + mark3
        average = total / 3

        print("\n----- Student Result -----")
        print("Student Name:", name)
        print("Total Marks:", total)
        print("Average:", average)

        if average >= 40:
            print("Result: PASS")
        else:
            print("Result: FAIL")

except ValueError:
    print("Invalid input! Please enter numbers only.")