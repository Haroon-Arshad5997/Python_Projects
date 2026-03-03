import time
data={205600:{'name':'Haroon','balance':120000000},
      505400:{'name':'Ali','balance':28000000},
      905600:{'name':'Arshad','balance':360000000}}
time.sleep(0.55)
print('=======================================================================')
time.sleep(0.55)
print('                      💰 Welcome to Desi Bank 💰 ')
time.sleep(0.55)
print('=======================================================================')
time.sleep(0.55)
print()
pin1=int(input('Enter PIN:	'))
if pin1 in data:
    x=data[pin1]
    print('Access Accepted!')
else:
    print('Access Denied!')
    pin2=int(input('Enter PIN:	'))
    if pin2 in data:
        x=data[pin2]
        print('Access Accepted!')
    else:
        print(f'Access Denied!')
        pin3=int(input('Enter PIN:	'))
        if pin3 in data:
            x=data[pin3]
            print(f'Access Accepted!')
        else:
            print('Access Denied!')
            input()
            exit()
while True:
    print()
    time.sleep(0.55)
    print('======================')
    time.sleep(0.55)
    print('1. Show Balance');time.sleep(0.45);print('2. Deposit');time.sleep(0.45);print('3. Withdraw Money');time.sleep(0.45);print('4. Exit')
    time.sleep(0.45)
    print('======================')
    time.sleep(0.45)
    choice=int(input('Enter Choice:'))
    if choice==1:
        print('======================')
        time.sleep(0.55)
        print(f"Name:\t{x['name']}\nCurrent Balance:   Rs{x['balance']}")
        time.sleep(0.55)
        print('======================')
        time.sleep(0.55)
        input()
    elif choice==2:
        time.sleep(0.55)
        print('======================')
        time.sleep(0.55)
        deposit=int(input('How much to Deposit: Rs'))
        time.sleep(0.55)
        x["balance"]+=deposit
        print(f'Your Updated Balance is:  Rs{x["balance"]}')
        time.sleep(0.55)
        print('======================')
        time.sleep(0.55)
        input()
    elif choice==3:
        time.sleep(0.55)
        print('======================')
        time.sleep(0.55)
        withdraw=int(input('How much to Withdraw: Rs'))
        time.sleep(0.55)
        x["balance"]-=withdraw
        print(f'Your Updated Balance is:   Rs{x["balance"]}')
        time.sleep(0.55)
        print('======================')
        input()
    elif choice==4:
        print()
        time.sleep(0.55)
        print('======================')
        print('Thank you for visiting!')
        print('======================')
        time.sleep(1)
        exit()
