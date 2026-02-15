"""num =1 
while num<5:
    print(num)
    num +=1"""
    
password="python123"
while True:
    p=(input("Enter the password: "))
    if p== password:
        print("Welcome")
        break
    else:
        print("Wrong password, try again")
print("login successful")