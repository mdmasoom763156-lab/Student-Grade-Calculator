def calculate_grade(marks):

    if marks >= 90:
        return "A"

    elif marks >= 80:
        return "B"

    elif marks >= 70:
        return "C"

    elif marks >= 60:
        return "D"

    else:
        return "F"


name = input("Enter student name: ")

while True:

    marks = int(input("Enter marks: "))

    if 0 <= marks <= 100:
        break

    else:
        print("Invalid marks")


grade = calculate_grade(marks)

print("Student:", name)
print("Grade:", grade)