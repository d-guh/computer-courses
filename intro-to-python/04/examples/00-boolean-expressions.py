# 00-boolean-expressions.py
# Boolean expressions
# These are the expressions you use to control flow.
# When combined with if statements or other flow control constructs, they can be referred to as conditionals, since they conditionally control which code is executed.

print("=== Boolean Expressions ===")

# Boolean expressions can be used outside of flow control, and as always, can be stored into variables!
# Lets see some examples.

# We will start with a simple boolean expression using only boolean/logical operators.
print(True and False)  # False
print(True and True)  # True
print(True or False)  # True
print(not True)  # False
print()

# This is nice, but lets do something more meaningful using boolean/logical operators and some relational/comparison operators.
age = int(input("Enter your age: "))
is_child = age < 18
is_adult = age >= 18
is_senior = age > 65
is_human = is_child or is_adult  # Always true!

print(f"age: {age}")
print(f"child?: {is_child}")
print(f"adult?: {is_adult}")
print(f"senior?: {is_senior}")
print(f"human?: {is_human}")

# Remember, you can always combine these using logical operators!
