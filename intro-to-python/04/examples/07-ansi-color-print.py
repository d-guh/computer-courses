# === ANSI escape sequences ===
# ANSI escape sequences for colors/formatting within the terminal
# Made up of two parts: escape sequence + command/control
# Useful link: https://gist.github.com/fnky/458719343aabd01cfb17a3a4f7296797

# The escape sequence (ESC) can be represented a few ways. We'll use: \x1B  (hexadecimal 1B)

# To set color:
# ESC[1;34;{...}m
# To set basic color:
# ESC[{...}m
# To clear color:
# ESC[0m

# Basic colors:
# Color Name | Foreground Color Code | Background Color Code
# Black      | 30                    | 40
# Red        | 31                    | 41
# Green      | 32                    | 42
# Yellow     | 33                    | 43
# Blue       | 34                    | 44
# Magenta    | 35                    | 45
# Cyan       | 36                    | 46
# White      | 37                    | 47
# Default    | 39                    | 49

print("Normal text")
print("\x1b[32mI'm so GREEN\x1b[0m")  # Green, then reset so text goes back to white for the next line
print("Normal text")

# === Printing one character at a time (or delay between lines)
import time

# == Delay between Lines ==
# This is the simplest/easiest to do
# Simply add a sleep() between each print statement
print("john: Hello")
time.sleep(1) # 1 second
print("dguy: yo")
time.sleep(1)
print("john: What's up?")
time.sleep(1)
# ^ Combine this with color for aura points

# == Delay between characters ==
# This is a bit trickier, but with the use of a function we can make this easy to reuse!

# BASIC:
message = "i am a slow speaker..."

for letter in message:
    print(letter, end='', flush=True)
    # end='' so it doesn't print each character on a new line!
    # flush=True or it will just print all at once anyways!
    time.sleep(0.1)  # 0.1 seconds per character
print() # newline after message is done so they dont blend together

# ^ this is great but we can't reuse it unless we copy & paste!
# lets fix that!

# BETTER FUNCTION:
# This function takes:
# message = The message to be slow printed
# delay = The delay between characters
# between = The character to place between characters in the message, defaults to '' (nothing) if not provided
def slow_print(message, delay, between=''):
    for letter in message:
        print(letter, end=between, flush=True)
        time.sleep(delay)
    print()

slow_print("i am a slow speaker...", 0.1)  # Same as BASIC but it only takes one line! we can reuse and change timings!

slow_print("i am dying...", 0.2, ' ')  # Has a longer delay and puts a space between each character (this person is weak/dying)

slow_print("\x1b[32mI'm so GREEN\x1b[0m", 0.1)  # Note that color works but there will be slight pauses where the color is inserted as it prints the escape/cmd chars individually
# ^ also color may break if you add a between value!

slow_print("I am also valid syntax", 0.1, between=' ')

# FANCY FUNCTION:
# This is the same as above but with the added functionality of color!
# And some added code to make the function easier to read/understand
def slow_print_fancy(message: str, delay: float, between='', color='') -> None:
    print(color, end='')  # set specified color (or do nothing)
    for letter in message:
        print(letter, end=between, flush=True)
        time.sleep(delay)
    print("\x1b[0m")  # reset color

slow_print_fancy("i am so very GREEN GRAHHHHH!!!", 0.1, '', "\x1b[32m")

slow_print_fancy("I am also valid syntax", 0.1, color="\x1b[33m")  # Also valid syntax, note we skipped between (since it had a default, this is allowed)

# FOR YOUR USE (ADD AT TOP OF PROGRAM):
# ===================================
import time

def slow_print_char(message: str, delay=0.1, between='', color='') -> None:
    print(color, end='')  # set specified color (or do nothing)
    for letter in message:
        print(letter, end=between, flush=True)
        time.sleep(delay)
    print("\x1b[0m")  # reset color

def slow_print_word(message: str, delay=0.2, between=' ', color='') -> None:
    print(color, end='')  # set specified color (or do nothing)
    for word in message.split():
        print(word, end=between, flush=True)
        time.sleep(delay)
    print("\x1b[0m")  # reset color

def slow_print_fancy(message: str, word_delay=0.2, char_delay=0.1, word_between=' ', char_between='', color='') -> None:
    print(color, end='')  # set specified color (or do nothing)
    for word in message.split():
        for char in word:
            print(char, end=char_between, flush=True)
            time.sleep(char_delay)
        print(end=word_between)
        time.sleep(word_delay)
    print("\x1b[0m")  # reset color

# use slow_print_...() later in the program to do slow printing!
# ===================================

# Examples using default delay values:
slow_print_char("I am speaking one letter at a time...")

slow_print_word("I am speaking one word at a time...")

slow_print_fancy("I am speaking with a combination of both!")

# Examples using supplied delay values:
# USE CONSTANTS/VARIABLES!!!
SLEEP_TIME = 0.1
SLEEP_TIME_WORD = 0.2
slow_print_char("I am speaking one letter at a time...", SLEEP_TIME)

slow_print_word("I am speaking one word at a time...", SLEEP_TIME_WORD)

# which one of these makes more sense at a glance?!:
slow_print_fancy("I am speaking with a combination of both!", SLEEP_TIME_WORD, SLEEP_TIME)
slow_print_fancy("I am speaking with a combination of both!", 0.2, 0.1)  # try to avoid "magic numbers" if at all possible
