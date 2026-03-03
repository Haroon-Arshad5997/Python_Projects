import time
x=float(input('Enter Length 1:'))
y=float(input('Enter Length 2:'))
z=float(input('Enter Length 3:'))
s=float((x+y+z)/2)
print(f'So the area of the triangle according to the inputs are {(s*(s-x)*(s-y)*(s-z))/2}')
time.sleep(2.5)