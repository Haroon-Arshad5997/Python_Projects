import time
while True:
    Exp=input("Enter Expression OR Enter \'Exit\' to exit:")
    if Exp.lower() != "exit":
        result = eval(Exp)
        print()
        print('=======================================================================')
        print(f"{Exp}={result:.2f}")
        print('=======================================================================')
        print()
        time.sleep(0.91)
    else:
        print()
        print('=======================================================================')
        print(" "*25+"Have a good day!  ☺")
        print('=======================================================================')
        print()
        time.sleep(0.91)
        break
