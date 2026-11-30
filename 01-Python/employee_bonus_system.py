# Employee Salary and Bonus Eligibility System

days_worked = 20 
perfomance_score = 80
is_suspended = False

name = input("What is your name?")
daily_salary = float(input("What is your daily salary?"))
days_worked = int(input("How many days did you work?"))
perfomance_score = float(input("What is your perfomance score?"))
is_suspended = input("Were you suspended? (yes/no):").strip().lower()

basic_salary = daily_salary * days_worked
bonus = 0

if days_worked >= 20 and perfomance_score >= 80 and is_suspended == "no":
    print("You are eligible for bonus")
    bonus = basic_salary * 0.10

else:
    print("You are not eligible for bonus")

total_payment = basic_salary + bonus

print("\n======Salary Report======")

print(f"Employee Name: {name}")
print(f"Daily Salary: {daily_salary}")
print(f"Days Worked: {days_worked}")
print(f"Perfomance Score: {perfomance_score}")
print(f"Basic Salary: Ksh{basic_salary:,.2f}")
print(f"Bonus Ksh {bonus:,.2f}")
print(f"Total Payment: Ksh {total_payment:,.2f}")

print("============================")






