# grade_calculator

def calculate_grade(marks):
    if marks < 0 or marks > 100:
        return "Invalid marks! Please enter marks between 0 and 100."

    if marks >= 90 and marks <= 100:
        return "Grade A+ : Excellent Performance"
    elif marks >= 80:
        return "Grade A : Very Good"
    elif marks >= 70:
        return "Grade B : Good"
    elif marks >= 60:
        return "Grade C : Average"
    elif marks >= 40:
        return "Grade D : Pass"
    else:
        return "Grade F : Fail"


# ---- Main Program ----
try:
    marks = float(input("Enter your marks (0-100): "))
    result = calculate_grade(marks)
    print(result)

except ValueError:
    print("Invalid input! Please enter numeric marks only.")
