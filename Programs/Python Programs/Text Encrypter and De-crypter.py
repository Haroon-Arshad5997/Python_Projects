import time
import random

#This function will Encrypt. So, This is the Encrypter
def encrypt(cip_text,key):
    encrypt_list=[]
    for i in cip_text:
        i=chr(ord(i)*key)
        encrypt_list.append(i)
    x=''.join(encrypt_list)
    print(f"So, The Encrypted text will be {x} having key {key}.\a")
    return encrypt_list

#This function will Decrypt. So, This is the Decrypter
def decrypt(x):
    decrypt_list=[]
    for j in x:
        j=chr(ord(j)//key)
        decrypt_list.append(j)
    y=''.join(decrypt_list)
    print(f"The Decrypted text is \"{y}\".\n\a")
    
#Input/Output Process
while True:
    cip_text=input("\nEnter Text:")
    key=random.randint(1,100)
    z=encrypt(cip_text,key)                       #Called the function of encrypt()
    while True:
        time.sleep(1)
        choice=str(input("\nEnter \"Decrypt\" to see the original text OR Enter \"Exit\" to close:"))
        
        if choice.lower()=="decrypt":         #If choice is to Decrypt the text then this is the set of statements.
          j=z.copy()                                      #The data given by encrypt() funtion is equal to j.
          decrypt(j)
          
        elif choice.lower()=="exit":            #If choice is to exit the program then these are the set of statements.
            print("========================")
            print("Bye... Have a nice day.\a")
            print("========================")
            time.sleep(1)
            exit()
            
        else:                                               #If the choice is invalid according to the services of the program.
            print("Invalid choice.\n\a")
            time.sleep(1)

