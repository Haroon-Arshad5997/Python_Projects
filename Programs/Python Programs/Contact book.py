contact={'Haroon':{'name':'Haroon','no.':'(+92)321 4200782'},'Arshad':{'name':'Arshad','no.':'(+92)301 8280501'},'Sumra':{'name':'Sumra','no.':'(+92)321 4200783'}}
print("=======================================================================")
print("                                          💰 Contact Book 💰")
print("=======================================================================")
print()

while True:
    choice0=str(input("Enter 'menu':"))
    if choice0.lower()=='menu':
        choice1=str(input('Enter starting alphabet of contacts:'))
        for n in contact:
            
            if n.lower().startswith(choice1):
                print("--------------------------------------")
                print(contact[n]['name'])
                print(contact[n]['no.'])
                print("--------------------------------------")
                
    elif choice0.lower()!='menu' or choice0.lower()=='':
        x=str(input("Enter name:"))
        X=x.capitalize()
        
        if X in contact:
            
            y=contact[X]
            print()
            print("--------------------------------------")
            print(f"Name:{y['name']}\nContact no.:{y['no.']}")
            print("--------------------------------------")
            z=int(input('Enter 1 to exit:'))
            if z==1:
              exit()
            elif z!=1:
                input()
                
        else:
            
            print("--------------------------------------")
            print('Contact not found :\\')
            print("--------------------------------------")
            z=int(input('Enter 1 to exit:'))
            if z == 1:
              exit()
            elif z!=1:
                input()