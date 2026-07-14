import json
import student_utils

students = []

for i in range(3):
    print("Enter details of Student", i + 1)
    name = input("Enter Name: ")

    marks = []

    for j in range(3):
        while True:
            try:
                mark = float(input(f"Enter Subject {j+1} Marks: "))
                if mark < 0 or mark > 100:
                    raise ValueError("Marks should be between 0 and 100.")
                marks.append(mark)
                break

            except ValueError as e:
                print("Invalid Input!", e)


    average = student_utils.calculate_average(*marks)
    grade = student_utils.get_grade(average)

    students.append({
        "Name": name,
        "Average": round(average, 2),
        "Grade": grade
    })
