student_data_905600 = {'math': 57,'eng': 54,'urdu': 41,'quran': 43,'isl': 41,'pakst': 34,'phy': 59,'chem': 57,'comp': 49}
Data = {'Haroon Arshad': student_data_905600,'905600': student_data_905600,'Haroon': student_data_905600}
print()
print('=======================================================================')
print(' ' * 22 + 'Student Management System')
print('=======================================================================')
print()
while True:
    En_stData = input('Enter Name or Stno.: ')
    if En_stData in Data:
        x = Data[En_stData]
        print('=======================================================================')
        print('Access Accepted!')
        print('=======================================================================')

        while True:
            choice = input('Enter "Result" to find the result of all subjects\nEnter "Grade" to find your grade\nEnter Choice: ')
            if choice.upper() == "RESULT":
                print('=======================================================================')
                print(f"Qur'an           : {x['quran']} out of 50")
                print(f"Islamiyat        : {x['isl']} out of 50")
                print(f"Pak. Studies     : {x['pakst']} out of 50")
                print(f"Physics          : {x['phy']} out of 60")
                print(f"Chemistry        : {x['chem']} out of 60")
                print(f"Math             : {x['math']} out of 75")
                print(f"English          : {x['eng']} out of 75")
                print(f"Urdu             : {x['urdu']} out of 75")
                print(f"Computer         : {x['comp']} out of 50")
                print(f"Total Number     : 545")
                obtained = (
                    x['urdu'] + x['eng'] + x['math'] + x['phy'] +
                    x['chem'] + x['isl'] + x['quran'] + x['comp'] + x['pakst']
                )
                print(f"Obtained Marks   : {obtained}")
                print('=======================================================================')
                z = input('Enter 1 to exit or press Enter to go back: ')
                if z == '1':
                    exit()

            elif choice.upper() == "GRADE":
                obtained = (
                    x['urdu'] + x['eng'] + x['math'] + x['phy'] +
                    x['chem'] + x['isl'] + x['quran'] + x['comp'] + x['pakst']
                )
                ob_marks = (obtained / 545) * 100
                if ob_marks >= 90:
                    grade = 'A+'
                elif ob_marks >= 80:
                    grade = 'A'
                elif ob_marks >= 70:
                    grade = 'B'
                elif ob_marks >= 60:
                    grade = 'C'
                elif ob_marks >= 50:
                    grade = 'D'
                elif ob_marks > 30:
                    grade = 'E'
                else:
                    grade = 'F'
                print('=======================================================================')
                print(f"Your Grade is: {grade}")
                print('=======================================================================')
                z = input('Enter 1 to exit or press Enter to go back: ')
                if z == '1':
                    exit()

            else:
                print("Invalid choice. Try again.\n")
    else:
        print('=======================================================================')
        print('Not found! Check name or student number.')
        print('=======================================================================')