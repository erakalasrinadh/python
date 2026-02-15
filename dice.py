import random
print("Welcome to the dice game!")
while True:
    user_input = input("press 'enter' to roll the dice or press 'q' to quit: ")
    if user_input == "q":
        print("Thanks for playing!")
        break
    elif user_input == "":
        number = random.randint(1, 6)
        print(f"your number is {number}")
    else:
        print("Invalid input, please try again.")