print('=================================')
print('                 **Word Inverter**')
print('=================================')
print()
while True:
    word=str(input('Enter Here:'))
    print()
    x=word[::-1]
    if word==x:
        print('========================================')
        print('Hmmm..... Nothing changed. /- [')
        print(f'See for your self "{word}" is "{x}" when even inverted.')
        print('========================================')
    else:
        print('=================================')
        print(f"So, the reverse of {word} is {x.capitalize()}.")
        print('=================================')
    input()
    print('=================================')
