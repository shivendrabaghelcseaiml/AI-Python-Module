# Student Grade Calculator

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def main():
    print("=" * 40)
    print("       STUDENT GRADE CALCULATOR")
    print("=" * 40)

    name = input("Enter student name: ")

    subjects = int(input("Enter number of subjects: "))

    marks = []

    for i in range(subjects):
        mark = float(input(f"Enter marks for subject {i + 1}: "))

        if mark < 0 or mark > 100:
            print("Invalid marks! Enter marks between 0 and 100.")
            return

        marks.append(mark)

    total = sum(marks)
    percentage = total / subjects
    grade = calculate_grade(percentage)

    print("\n" + "=" * 40)
    print("             RESULT")
    print("=" * 40)

    print("Student Name :", name)
    print("Total Marks  :", total)
    print("Percentage   :", round(percentage, 2), "%")
    print("Grade        :", grade)

    if grade == "F":
        print("Result       : FAIL")
    else:
        print("Result       : PASS")

    print("=" * 40)


if __name__ == "__main__":
    main()