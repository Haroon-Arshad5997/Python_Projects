to_do = {}
no = int(input('Enter number of tasks: '))

i = 1
while i <= no:
    task = input(f'Enter To-Do Task number {i}: ')
    to_do[i] = task
    i += 1

print()
i = 1
print()
print('=======================================================================')
while i <= no:
    print(f'{i}. {to_do[i]}')
    i += 1
print('=======================================================================')
print()
while True:
    choice = input('\nEnter number of Task done or Type "Exit" to exit: ')
    
    if choice.isdigit():
        choice = int(choice)
        if choice in to_do:
            to_do[choice] += ' *X'
        else:
            print('Invalid Task number.')
    elif choice.lower() == 'exit':
        break
    else:
        print("Please enter a valid number or 'Exit'.")
    print()
    print('=======================================================================')
    print("\nUpdated To-Do List:")
    i = 1
    print('=======================================================================')
    while i <= no:
        print(f"{i}. {to_do[i]}")
        i += 1
    print('=======================================================================')
    print()