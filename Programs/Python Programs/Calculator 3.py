import time
while True:
    exp=input("Enter Expression OR Enter \"Exit\":")
    if exp.lower() != "exit":
        result=eval(exp)
        result=str(result)
        if "." in result:
            result=float(result)
            print()
            print('=======================================================================')
            print(f"{exp} = {result:.2f}")
            print('=======================================================================')
            print()
            time.sleep(1)
        elif "." not in result:
            result=int(result)
            print()
            print('=======================================================================')
            print(f"{exp} = {result}")
            print('=======================================================================')
            print()
            time.sleep(1)
    else:
        print()
        print('=======================================================================')
        print(" "*25+"Have a good day!  ☺")
        print('=======================================================================')
        print()
        time.sleep(1)
        exit()
