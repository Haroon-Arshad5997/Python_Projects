import random
while True:
    print()
    print('===========================================================================')
    print('		        	      Guessing Game')
    print('===========================================================================')
    print()
    G_num=random.randint(1,10)
    while True:
        Ented_num=0
        Ented_num=int(input('Enter Number:'))
        
        if Ented_num>=0 and Ented_num<=10:		# If entered number is greater then or equal to 0 and less then or equal to 10.
            
            if Ented_num>G_num:		# If entered number is greater then G_num, Then display 'High'.
                print('High')
                
            elif Ented_num<G_num:	 #If entered number is lesser then G_num, Then display 'Low'.
                print('Low')
                
            elif Ented_num==G_num:	 #If entered number is equal to G_num, Then display a 'Congratulations message'.
                print()
                print('===========================================================================')
                print()
                print(f'Congratulations! The number was {G_num}.')
                print()
                print('===========================================================================')
                str(input("Press 'Enter' to continue:"))
                break