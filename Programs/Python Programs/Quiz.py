score=0
print('================================================================================================')
print('				      ! QUIZ CHALLANGE !')
print('================================================================================================')
print()
print('***Information***\nThere will be 10 questions in this challenge. The more Correct answers you will give the more you will have points.\nYour score will be out of 10.')
print()
q1=str(input("1. What is the tallest mountain in the world above sea level?\nA) K2\tB) Mount Kilimanjaro\nC) Mount Everest\t D) Mount Elbrus\nEnter choice:"))
if q1=="C":
    score+=1
print()
q2=str(input('2. Which planet is known as the "Red Planet"?\nA) Venus\tB) Mars \nC) Saturn\tD) Mercury\nEnter choice:'))
if q2=="B":
    score+=1
print()
q3=str(input('3. What is the smallest country in the world?\nA) Monaco\tB) San Marino\nC) Vatican City \tD) Liechtenstein\nEnter choice:'))
if q3=='C':
    score+=1
print()
q4=str(input('4. How many bones are in the adult human body?\nA) 198\tB) 206 \nC) 210\tD) 201\nEnter choice:'))
if q4=='B':
    score+=1
print()
q5=str(input('5. What is the main ingredient in traditional Japanese miso soup?\nA) Soybeans\t B) Tofu\nC) Seaweed\tD) Rice\nEnter choice:'))
if q5=='A':
    score+=1
print()
q6=str(input('6. Who painted the Mona Lisa?\nA) Vincent van Gogh\tB) Pablo Picasso\nC) Leonardo da Vinci \tD) Michelangelo\nEnter choice:'))
if q6=='C':
    score+=1
print()
q7=str(input('7. What is the chemical symbol for gold?\nA) Gd\tB) Ag\nC) Au\tD) Go\nEnter choice:'))
if q7=='C':
    score+=1
print()
q8=str(input('8. Which is the only mammal capable of true flight?\nA) Flying squirrel\tB) Sugar glider\nC) Bat\tD) Lemur\nEnter choice:'))
if q8=='C':
    score+=1
print()
q9=str(input('9. In which year did World War II end?\nA) 1940\tB) 1943\nC) 1945\tD) 1948\nEnter choice:'))
if q9=='C':
    score+=1
print()
q10=str(input('10. What is the capital of Canada?\nA) Toronto\tB) Montreal\nC) Ottawa\tD) Vancouver\nEnter choice:'))
if q10=='C':
    score+=1
print()
print('================================================================================================')
print(f'			       Congratulations!You got {score}/10.')
print('================================================================================================')
input()