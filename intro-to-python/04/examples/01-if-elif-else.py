# 01-if-elif-else.py
# if, elif, and else
# These are the main methods of adding flow control to your program
# You may have seen them in passing, but lets actually examine how they function.

print("=== if, elif, and else ===")

age = 21

# if statements are pretty simple at their core
# IF the boolean expression is true, it does what's specified, otherwise it skips it
# you can chain it with an else block, which is what executes if the expression is false
# Note that execution will always resume as normal after the if if/else is concluded, regardless of the conditional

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
print("lol ok unc")  # This is a LOGIC ERROR!
print("This message is always printed\n")

# This can also be useful in some cases, since every single if block is evaluated, 
# rather than only following a single path

# Note that we managed to determine/print age, without storing extra boolean variables!
# You can still use variables however, lets look at the previous example again:

age = int(input("Enter your age: "))
is_child = age < 18
is_adult = age >= 18
is_senior = age > 65
is_human = is_child or is_adult  # Always true!

# Rather than always printing all the details, we can use if to only print what's useful!
print(f"age: {age}")
if is_child:
    print("You are a child")
if is_adult:
    print("You are an adult")
if is_senior:
    print("lol ok unc")
if is_human:
    print("This message is always* printed\n")

# In short, make sure to weigh the use of if vs elif, as there are different uses for each
