# STUDENT GRADING SYSTEM

# Collect Information

name = input("What is your name?")
score = float(input("What is your score?"))

# Initialize variables
grade = ""
result = ""

if score < 0 or score > 100:
    print("Invalid score. Please enter a score between 0 and 100.")

elif score >= 80:
    grade = "A"
    result = "Pass"

elif score >= 70:
    grade = "B"
    result = "Pass"

elif score >= 60:
    grade = "C"
    result = "Pass"

elif score >= 50:
    grade = "D"
    result = "Pass"

else:
    grade = "F"
    result = "Fail"

# Display the results

if 0 <= score <= 100:
    print("\n=====STUDENT REPORT=====")
    print(f"Student name: {name}")
    print(f"Examination score: {score}")
    print(f"Grade: {grade}")
    print(f"Result: {result}")
    print("======================")