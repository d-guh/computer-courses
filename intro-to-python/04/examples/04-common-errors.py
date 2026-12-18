# 04-common-errors.py
# Common conditional errors!

print("=== Common Conditional Errors and Mistakes ===")

age = 18

print("=== Syntax Errors ===")
# Syntax Error = instead of ==
# This one is pretty easy to catch, but remember that = (assignment) and == (equality) are different
#if age = 18:  # INCORRECT
#    print("Adult")

# CORRECT:
if age == 18:
    print("Adult")

print("=== Incorrect Boundary Checking ===")
score = 50
# Incorrect boundary/limits
# Intended: pass with a score of 50 or higher
if score > 50:  # DOESN'T INCLUDE 50
    print("Incorrect: Pass")

# Correct
if score >= 50:
    print("Correct: Pass")

print("=== Incorrect chained comparison ===")
# Chained comparison written incorrectly
# Or just flipped comparators in general

# Intended: Check if score is between 1 and 10
score = 5

# Incorrect: Checks if score is LESS THAN 1 and LESS THAN 10
if 1 > score < 10:
    print("Incorrect: In range")

# Incorrect: Checks if score is LESS THAN 1 and GREATER THAN 10
if 1 > score > 10:
    print("Incorrect: In range")

# Correct: Checks if score is GREATER THAN 1 and LESS THAN 10
if 1 < score < 10:
    print("Correct: In range")

# Also: Between 1 and 10 (inclusive)*
if 1 <= score <= 10:
    print("Correct: In range (inclusive)")

print("=== Incorrect use of 'or' ===")
# This one is probably the most important mistake.
# Even if it reads ok, English can sometimes mistake the use of and/or versus logical and/or.
animal = "fih"

# Incorrect: ALWAYS TRUE!!!
if animal != "cat" or animal != "dog":
    print("Incorrect: Not a cat or dog")

# Correct: neither cat nor dog
if animal != "cat" and animal != "dog":
    print("Correct: Not a cat or dog")

# Also correct and often clearer
if animal not in ("cat", "dog"):
    print("Correct: Not a cat or dog")

print("=== Operator Precedence ===")
# and is evaluated before or
# make sure to use parenthesis if its not clear or when order matters!
is_admin = True
is_owner = False
is_active = False

# Could cause issues!
# Example: inactive admin!
if is_admin or is_owner and is_active:
    print("Incorrect: Authorized to Admin area!")

# If active status should apply to both:
if (is_admin or is_owner) and is_active:
    print("Correct: Authorized to Admin area!")


print("=== Incorrect Variable Checking ===")
temperature = 32
minimum = 0
maximum = 100

# Bug: checks minimum twice (sign flipped wrong way), so maximum has no effect
if temperature >= minimum and temperature >= maximum:
    print("Bugged: Within range")

# Correct (FIXED)
if temperature >= minimum and temperature <= maximum:
    print("Correct: Within range")

# Correct (Better)
if minimum <= temperature <= maximum:
    print("Correct: Within range")
