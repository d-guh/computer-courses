# 02-combined-nested.py
# Combined and nested conditionals

print("=== Combined and Nested Conditionals ===")

# There are many ways to go about handling multiple conditions, as we have covered
# But we can also combine conditions!

print("=== Combined Conditionals ===")

# Review of simple if-else:
age = 18
if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")

# Example with double relational comparison
# This is read as: "if age is greater than or equal to 8 and age is less than or equal to 12"
# AKA: "age must be between 8 and 12"
if (age >= 8 and age <= 12):
    print("YOU ARE ALLOWED. WELCOME!")
else:
    print("SORRY! YOU ARE NOT ALLOWED. BYE!")

# PRO TIP: this can also be written as:
# This is read as: "if 8 is less than or equal to age and age is less than or equal to 12"
# AKA: "age must be between 8 and 12"
if (8 <= age <= 12):
    print("YOU ARE ALLOWED. WELCOME!")
else:
    print("SORRY! YOU ARE NOT ALLOWED. BYE!")

# Keep combining!
# You can combine as many times as needed using boolean operators!
a = 1
b = 0
c = 1
if (a == 1 and b == 1 and c == 1):
    print("yes")
else:
    print("no")


print("\n=== Nested Conditionals ===")
# Nested conditionals are similar to combined conditionals, but you can execute any code inside of the first condition before checking the next condition(s)
a = 1
b = 0
c = 1
if a == 1:
    if b == 1:
        if c == 1:
            print("yes")
        else:
            print("no")
    else:
        print("no")
else:
    print("no")
print()

# A more meaningful example:
choice = input("Would you like to take a survey? (y/N): ").lower()

if choice == 'y':
    name = input("What is your name?: ")
    age = int(input("How old are you?: "))
    favorite_drink = "Apple Juice"
    if age >= 21:
        favorite_drink = input("What is your favorite drink?: ")

    print("SURVEY RESULTS")
    print(f"Name : {name}")
    print(f"Age  : {age}")
    print(f"Drink: {favorite_drink}")
else:
    print("Ok bye!")
