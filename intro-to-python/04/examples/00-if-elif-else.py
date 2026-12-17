# 00-if-elif-else.py
# if, elif, and else
# These are the main methods of adding flow control to your program
# You may have seen them in passing, but lets actually examine how they function.

print("=== if, elif, and else ===")

age = 21

# if statements are pretty simple at their core
# IF the boolean expression is true, it does what's specified, otherwise it skips it
# you can chain it with an else block, which is what executes if the expression is false

if age > 17:
    print("You are an adult")
else:
    print("You are a child")
print("This message is always printed\n")

# You can take this one step further and chain it with an elif block, which is what's shown below
if age < 18:  # 0-17
    print("You are a child")
elif age < 21:  # 18-20
    print("You are an adult, but cannot purchase alcohol")
elif age < 65:  # 21-64
    print("You are an adult, and can purchase alcohol")
    print(f"They just kill you at {age+1} you know")
else:  # 65+
    print("lol ok unc")
print("This message is always printed\n")

# It may be tempting to only use if, but keep in mind this is functionally different than elif
# The following is NOT the same:
if age < 18:  # 0-17
    print("You are a child")
if age < 21:  # 0-20
    print("You are an adult, but cannot purchase alcohol")
if age < 65:  # 0-64
    print("You are an adult, and can purchase alcohol")
    print(f"They just kill you at {age+1} you know")
print("lol ok unc")
print("This message is always printed\n")

# This can also be useful in some cases, since every single if block is evaluated, 
# rather than only following a single path
