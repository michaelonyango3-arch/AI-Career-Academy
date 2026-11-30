print("=================================")
print(" SALARY CALCULATOR")
print("=================================")

name = input("Enter your name: ")
daily_salary = float(input("Enter your daily salary: "))
days_worked = int(input("Enter the number of days worked: "))

# Calculate total salary

total_salary = daily_salary * days_worked

print("\n========== SALARY REPORT ==========")

print(f"Name: {name}")
print(f"Daily Salary: Ksh{daily_salary}")
print(f"Days Worked: {days_worked}")
print(f"Total Salary: Ksh{total_salary:.2f}")

print("======================================")



