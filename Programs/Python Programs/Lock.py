import time
while True:
    x=input("Enter Password:")
    if x=='P@ssw0rd':
        print("Password Accepted")
        time.sleep(0.50)
        print("Welcome Master!")
        time.sleep(0.50)
        exit()
    else:
        print("\aWrong Password :(")