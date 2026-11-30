age = 16 

if age>= 18:
    print("You're an adult")
else: 
    print("You're not an adult")

# understanding comparison operators

password = "python123"

if password == "python123":
    print("Access granted")

temperature = 30

if temperature != 25:
    print("Temperature is not 25")

balance = 5000

if balance > 1000:
    print("Sufficient balance")

age = 16

if age < 18:
    print("You are below 18")

score = 70 

if score >= 70:
    print("You've passed")

items = 5

if items <= 5:
    print("You can proceed")

# Elif statement

score = 75 

if score >= 80:
    print("Excellent")

elif score >= 70: 
    print("Very good")

elif score >= 60:
    print("Good")

elif score >= 50:
    print("Pass")

else: 
    print("Fail")

# Logical operators
# The and operator

days_worked = 25
perfomance_score = 90

if days_worked >= 20 and perfomance_score >= 80:
    print("Employee qualifies for a bonus")
else:
    print("Employee does not qualify")

# The or operator 

order_amount = 3000
premium_member = True

if order_amount >= 5000 or premium_member == True:
    print("Free delivery approved")
else:
    print("Delivery fee applies")

# The not operator
is_suspended = False

if is_suspended:
    print("Account is active")
else:
    print("Account is suspended")

# combining logical operators

age = 25
has_id = False
is_suspended = True

if age >= 18 and has_id and not is_suspended:
    print("Access granted")
else:
    print("Access denied")

