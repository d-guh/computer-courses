# 05-report-card-demo.py
# Report card / final grade program
# I kept this as simple as possible for reference/as an example, but there's some much fancier stuff that can be done here

print("=== Report Card + Final Grade Calculator Program ===")

math_choice = input("Enter grades for math? (y/N): ").lower()
if math_choice == 'y':
    math_grades = []
    math_grades.append(int(input("Assignment 1: ")))
    math_grades.append(int(input("Assignment 2: ")))
    math_grades.append(int(input("Assignment 3: ")))

    math_average = sum(math_grades) / len(math_grades)
    
    if math_average >= 90:
        math_letter = 'A'
    elif math_average >= 80:
        math_letter = 'B'
    elif math_average >= 70:
        math_letter = 'C'
    elif math_average >= 60:
        math_letter = 'D'
    else:
        math_letter = 'F'

english_choice = input("Enter grades for english? (y/N): ").lower()
if english_choice == 'y':
    english_grades = []
    english_grades.append(int(input("Assignment 1: ")))
    english_grades.append(int(input("Assignment 2: ")))
    english_grades.append(int(input("Assignment 3: ")))

    english_average = sum(english_grades) / len(english_grades)

    if english_average >= 90:
        english_letter = 'A'
    elif english_average >= 80:
        english_letter = 'B'
    elif english_average >= 70:
        english_letter = 'C'
    elif english_average >= 60:
        english_letter = 'D'
    else:
        english_letter = 'F'

science_choice = input("Enter grades for science? (y/N): ").lower()
if science_choice == 'y':
    science_grades = []
    science_grades.append(int(input("Assignment 1: ")))
    science_grades.append(int(input("Assignment 2: ")))
    science_grades.append(int(input("Assignment 3: ")))

    science_average = sum(science_grades) / len(science_grades)

    if science_average >= 90:
        science_letter = 'A'
    elif science_average >= 80:
        science_letter = 'B'
    elif science_average >= 70:
        science_letter = 'C'
    elif science_average >= 60:
        science_letter = 'D'
    else:
        science_letter = 'F'

print("== GRADE SUMMARY ==")
if math_choice == 'y':
    print(f"Math: {math_average:.2f} ({math_letter})")
if english_choice == 'y':
    print(f"English: {english_average:.2f} ({english_letter})")
if science_choice == 'y':
    print(f"Science: {science_average:.2f} ({science_letter})")

if math_choice != 'y' and english_choice != 'y' and science_choice != 'y':
    print("You are a bum")
