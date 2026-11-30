# Employee eligibility experiment

age = 25
perfomance = 60
days_worked = 15
is_suspended = True

if age >= 18 and perfomance >= 80 and days_worked >= 20 and not is_suspended:
    print("Employee qualifies for the bonus")

elif age < 18:
    print("Employee does not meet the age requirement")

else:
    print("Employee does not qualify for the bonus")