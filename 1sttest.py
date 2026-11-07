import random
secret = random.randint(1, 50)
attempts = 0
won = False

print("Welcome to the number guessing game!")
print("guess a number between 1 and 50")
print("you have 5 attempts, good luck!")

while attempts < 5 and not won:
    guess = int(input("\n enter your guess: "))

    attempts = attempts + 1

    if guess == secret:
        print("congratulations! ypu guessed the correct number!")
        won = True

    else:
        difference = abs(secret - guess)

        if difference > 20:
            print("ice cold! you are very far away")
        elif difference > 10:
            print("Cold! You are still far away.")
        elif difference > 5:
            print("Warm! You are getting closer.")
        else:
            print("Hot! You are very close!")

        remaining = 5 - attempts

        print("Remaining lives: ", end="")

        for i in range(remaining):
            print("❤️", end=" ")

        print()

if won:
    print("\nYou Win! Well done!")
else:
    print("\nGame Over! You have used all 5 attempts.")
    print("The secret number was:", secret)