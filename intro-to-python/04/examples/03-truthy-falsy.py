# 03-truthy-falsy.py
# Truthy and falsy values

print("=== Truthy and Falsy Values ===")
# These are more common in languages like PHP and JavaScript (Web)
# But they're usually a "feature" of any weakly typed/interpreted language

number = 7
if number:
    print("This will print because 7 is truthy.")

number = 0
if number:
    print("This will NOT print because 0 is falsy.")

# Truthy Values
print("\n=== Truthy Values ===")
if [1, 2]:
    print("Non-empty list is truthy")

if -4:
    print("-4 is truthy")  # (any non zero)

# Falsy Values
print("\n=== Falsy Values ===")
if not 0:
    print("0 is falsy")

if not []:
    print("Empty list is falsy")

# bool() makes this much more clear!
print("\n=== bool() ===")
print(bool(7))        # True
print(bool(0))        # False
print(bool([1,2,3]))  # True
print(bool([]))       # False
print(bool(None))     # False
print(bool(""))       # False - Empty strings are falsy!
print(bool("0"))      # True - PHP tangent*
print(bool("1"))      # True
