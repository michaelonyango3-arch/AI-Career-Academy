# Password Attempt System

correct_password = "123!"
attempts = 0

while attempts < 3:
    password = input("Enter your password: ")

    if password == correct_password:
        print("Login successful!")
        break
    else:
        print("Incorrect password")
        attempts += 1

    if attempts == 3:
        print("Your account is locked.")