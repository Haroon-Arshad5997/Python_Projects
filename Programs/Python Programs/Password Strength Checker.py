import time
password=input("Enter Password:")
score=0

if any(char.isupper() for char in password):
 score+=1
 
if any(char.islower() for char in password):
 score+=1
 
if any(char.isdigit() for char in password):
 score+=1
 
if any(char in '@#%^&*_-(){}[]|\\?/:;<>,.' for char in password):
 score+=1
 
if score==1:
    print("Weak password.")
elif score==2:
    print('A bit strong.')
elif score==3:
     print('A little weak.')
elif score==4:
    print('Max strength.')
time.sleep(2.5)