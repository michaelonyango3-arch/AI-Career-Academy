# Number guessing game

secret_number = 25
attempts = 0
guessed_correctly = False

while attempts < 5:

    guess = int(input("Guess a random number"))

    attempts += 1

    if guess == secret_number:
        print("Correct")
        
        guessed_correctly = True 
        break

    elif guess > secret_number:
        print("Too high")

    else:
        print("Too low")




print(f"Number of attempts:{attempts}")

if not guessed_correctly:
    print("Game over! You used all your attempts")

    
