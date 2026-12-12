# Multiplication table

number = int(input("Enter number"))

for i in range (1, 11) :

    result = number * i
    print(f"{number} x {i} = {result}")

# Sum of numbers 

total = 0

for number in range(1, 101) :
    total = total + number

print(total)

# Password attempt

correct_password = "123!" 
attempts = 0

while attempts <= 2:

    password = input("Enter your password")

    if password == correct_password:
        print("Log in successful")
        break

    else:
        print("Incorrect password")
        attempts += 1

    if attempts == 3:
        print("Your account is locked")

