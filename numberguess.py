import random
num =1
print("here we a ganme of guessing the number! you have 10 chances to guess the number between 1 and 100")
secret_num = random.randint(1,100)
attempts = 10
guess_num = False
while num<=10:
    print("you have", attempts, "chances left")
    user_number = int(input("enter your guess: "))
    if user_number == secret_num:
        print("congratulations! you guessed the secret_number", secret_num, "number in", num, "chances!")
        guess_num = True
        break
    else:
        if user_number < secret_num:
           higher_or_lower = "higher"
        else:
            higher_or_lower = "lower"
        print("wrong guess! try a", higher_or_lower, "number.")
    num += 1
    attempts -= 1
if guess_num == False:
    print("sorry! you ran out of chances. the secret number was", secret_num)
print("thank you for playing the game!")