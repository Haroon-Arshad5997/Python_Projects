import statistics
list1 = []
while True:
    x = input("Enter Number and Enter 'Exit' when done giving values: ")
    if x.lower() == "exit":
        break
    elif not x.isalpha() and x is not ('' and " "):
        list1.append(float(x))
while True:
    choice=str(input("\n>>> User request:"))
    if list1:
        if "mean" in choice.lower():
            print(f'Answer >>> {statistics.mean(list1)}')
        elif "median" in choice.lower():
            print(f'Answer >>> {statistics.median(list1)}')
        elif "mode" in choice.lower():
            print(f'Answer >>> {statistics.mode(list1)}')
        else:
            print("🚫 Your choice not found.")
