def check_balance():
    print(f"your current balance is: ${balance}")
def deposit():
    global balance
    amount = float(input("enter amount to deposit: "))
    balance += amount
    print(f"you have successfully deposited ${amount}")
def withdraw():
    global balance
    amount = float(input("enter amount to withdraw: "))
    if amount > balance:
        print("insufficient funds!")
    else:
        balance -= amount
        print(f"you have successfully withdrawn ${amount}")
    
balance = 0.0
while True:    
    print("welcome to simple bank! please select an option(1-4):")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    user_choice = input("enter your choice: ")
    if user_choice == "1":
        check_balance()
    elif user_choice == "2":
        deposit()
    elif user_choice == "3":
        withdraw()
    elif user_choice == "4":
        print("thank you for using simple bank! goodbye!")
        break
    else:
        print("invalid choice! please select a valid option(1-4).")
