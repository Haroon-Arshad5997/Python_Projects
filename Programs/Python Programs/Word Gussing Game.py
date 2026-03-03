import random
import time

Word = {
    "Cactus": {
        "hint1": "It has spikes.",
        "hint2": "Sometimes it has a beautiful flower on it.",
        "hint3": "It is found in sunny areas without water."
    },
    "Ant": {
        "hint1": "It is one of the smallest animals.",
        "hint2": "It runs continuously are day-time.",  
        "hint3": "It is the most hardworking animal."
    },
    "Balloon": {
        "hint1": "This thing can fly.",
        "hint2": "It has no engine.",
        "hint3": "Sometimes it flies, sometimes not, depending on the gases."
    },
    "Ship": {
        "hint1": "It floats on water.",
        "hint2": "Sometimes big, sometimes small.",
        "hint3": "It can lift cars and men."
    },
    "Apple": {
        "hint1": "It is a fruit.",
        "hint2": "It is red.",
        "hint3": "An ........... a day, keeps the doctors away."
    },
    "Elephant": {
        "hint1": "It is a big animal.",
        "hint2": "It has a trunk and two tusks.",
        "hint3": "It can defeat a lion."
    }
}

while True:
    start = input("\nEnter 'Y' to Start OR 'N' to Exit: ")

    if start.upper() == "Y":
        cho_word = random.choice(list(Word.keys()))
        hint1 = Word[cho_word]["hint1"]
        hint2 = Word[cho_word]["hint2"]
        hint3 = Word[cho_word]["hint3"]

        first_try = input(f"\nHint:\n{hint1}\nWhat is it: ")
        
        if first_try.lower() == cho_word.lower():
            print(f" Congratulations! The word was '{cho_word}'.")
            time.sleep(1)
        else:
            print("\n❌ Wrong. Try again.")
            second_try = input(f"\nHint:\n{hint2}\nWhat is it: ")
            if second_try.lower() == cho_word.lower():
                print(f" Congratulations! The word was '{cho_word}'.")
                time.sleep(1)
            else:
                print("\n❌ Wrong. Last chance.")
                third_try = input(f"\nHint:\n{hint3}\nWhat is it: ")
                if third_try.lower() == cho_word.lower():
                    print(f" Congratulations! The word was '{cho_word}'.")
                    time.sleep(1)
                else:
                    print(f"\n You lose. The correct word was '{cho_word}'.")
                    time.sleep(1)
                    
    elif start.upper() == "N":
        print("\nExiting game... Bye Bye.")
        time.sleep(1)
        exit()
        
    else:
        print("❌ Invalid choice. Please enter 'Y' or 'N'.")
        time.sleep(1)
