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
print("This message always runs")
