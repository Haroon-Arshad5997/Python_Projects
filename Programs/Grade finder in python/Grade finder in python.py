import time
per=float(input("Enter Percentage:"))

if per >= 90:      #if percentage is greater then 90 then A+
    grade='A+'
elif per >= 80:    #if percentage is greater then 80 then A
 grade='A'
elif per >= 70:    #if percentage is greater then 70 then B
    grade='B'
elif per >= 60:    #if percentage is greater then 60 then C
    grade='C'
elif per >= 50:    #if percentage is greater then 50 then D
    grade='D'
elif per > 30:     #if percentage is greater then 30 then E
    grade= 'E'
elif per <= 30:    #if percentage is less then 30 then F
    grade='F'

if per > 30:
    print("Your Grade is",grade)
else:
    print("Your Grade is",grade,".")
    time.sleep(1)
    print("Blah Blah Blah (Decipline is more better Motivation).")
    time.sleep(1)
input("Enter Any Thing:")
