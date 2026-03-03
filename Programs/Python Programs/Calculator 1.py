import time
print('====================================================================================')
print('			               **Calculator**')
print('====================================================================================')
val1=int(input("Enter value of a:"))
val2=int(input("Enter value of b:"))
choice=str(input(". Enter MUL for multiplication\n. Enter ADD for addition\n. Enter SUB for subtraction\n. Enter DVI for division\nType choice:"))
if choice == ('MUL' or 'mul') :
 print(f"{val1}*{val2}={val1*val2}")
 time.sleep(2.5)
elif choice == ('ADD' or 'add'):
 print(f"{val1}+{val2}={val1+val2}")
 time.sleep(2.5)
elif choice == ('SUB' or 'sub'):
            print(f"{val1}-{val2}={val1-val2}")
            reverse=str(input('Enter REV to reverse the process:'))
            if reverse==('REV' or 'rev'):
              print(f"{val2}-{val1}={val2-val1}")
            elif reverse==' ' or reverse!=('REV' or 'rev'):
                  exit()
elif choice ==('DVI' or 'dvi') :
            if val2 == 0:
                print("0")
            elif val2 != 0:
                 print(f"{val1}/{val2}={val1/val2}")
                 reverse=str(input('Enter REV to reverse the process:'))
                 if reverse==('REV'or 'rev'):
                    print(f"{val2}/{val1}={val2/val1}")
                 elif reverse==' ' or reverse!=('REV' or 'rev'):
                     exit()
else:
 print("Bhai choice theek se likh... ADD, MUL, SUB, DVI hi likhna tha 😒")
input()
exit()