# 06-adventure-game-hint.py
# HINT for the adventure game activity
# Try to start without using this first!

print("=== Adventure Game! (Hint) ===")

print("""
Ooooo spooky story lore...
(Be creative!)
""")

choice = input("You come to a room with 3 doors labeled A, B, and C. Which one do you choose? (A/B/C): ").lower()

if choice == 'a':
    print("You enter the door labeled A and get jumpscared by freddy fazbear!")
    print("You died!")
    exit()
elif choice == 'b':
    print("You enter the door labeled B and find a bunch of gold!")
    print("You win!")
    exit()
elif choice == 'c':
    print("You enter the door labeled C and find... ANOTHER 3 DOORS!")
    choice2 = input("""Rather than choosing a door; you're lowkey done with ts. You can:
    1. BREAK DOWN THE DOORS
    2. Uhhh idk
    3. Get up and leave""")

    if choice2 == '1':
        print("YOU BREAK DOWN THE DOORS GRAHHHH")
    elif choice2 == '2':
        print("¯\\_(ツ)_/¯")
    elif choice3 == '3':
        print("You turn around and leave, avoiding whatever trouble was ahead...")
else:
    print("Ok how about next time you pick an actual option PAL")
    print("(Or the program could have input validation, but thats a lot of work and uses next weeks topic... LOOPS)")
    exit()
