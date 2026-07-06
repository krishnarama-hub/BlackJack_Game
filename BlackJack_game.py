import random

print("""
 ____  _            _          _            _    
| __ )| | __ _  ___| | __     | | __ _  __| | __
|  _ \| |/ _` |/ __| |/ /  _  | |/ _` |/ _` |/ /
| |_) | | (_| | (__|   <  | |_| | (_| | (_|   < 
|____/|_|\__,_|\___|_|\_\  \___/ \__,_|\__,_|\_\
""")

print("----------Welcome To The BlackJack Game Arena----------")

import random

print("BLACKJACK GAME OF THE ARENA")

DECK = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10]

USER = []
COMPUTER = []

# Initial cards
for i in range(2):
    USER.append(random.choice(DECK))
    COMPUTER.append(random.choice(DECK))

play = True

while play:

    print("-" * 100)
    print("USER:", USER)
    print("COMPUTER:", COMPUTER[0])   # Hide dealer second card
    print("-" * 100)

    sum1 = sum(USER)
    sum2 = sum(COMPUTER)

    # Ace handling for user
    while sum1 > 21 and 11 in USER:
        USER.remove(11)
        USER.append(1)
        sum1 = sum(USER)

    # Ace handling for computer
    while sum2 > 21 and 11 in COMPUTER:
        COMPUTER.remove(11)
        COMPUTER.append(1)
        sum2 = sum(COMPUTER)

    print("USER TOTAL:", sum1)

    # Blackjack checks
    if sum1 == 21 and len(USER) == 2 and sum2 == 21 and len(COMPUTER) == 2:
        print("DRAW! Both have Blackjack.")
        break

    elif sum1 == 21 and len(USER) == 2:
        print("USER has Blackjack!")
        print("USER WINS")
        break

    elif sum2 == 21 and len(COMPUTER) == 2:
        print("COMPUTER has Blackjack!")
        print("COMPUTER WINS")
        break

    # User bust
    if sum1 > 21:
        print("USER BUSTED!")
        print("COMPUTER WINS")
        break

    another_card = input("Write HIT or STAND: ").upper()

    if another_card == "HIT":
        USER.append(random.choice(DECK))

    elif another_card == "STAND":

        # Dealer plays
        while sum2 < 17:
            COMPUTER.append(random.choice(DECK))
            sum2 = sum(COMPUTER)

            while sum2 > 21 and 11 in COMPUTER:
                COMPUTER.remove(11)
                COMPUTER.append(1)
                sum2 = sum(COMPUTER)

        print("-" * 100)
        print("FINAL CARDS")
        print("USER:", USER, "TOTAL =", sum1)
        print("COMPUTER:", COMPUTER, "TOTAL =", sum2)
        print("-" * 100)

        if sum2 > 21:
            print("COMPUTER BUSTED!")
            print("USER WINS")

        elif sum1 > sum2:
            print("USER WINS")

        elif sum2 > sum1:
            print("COMPUTER WINS")

        else:
            print("DRAW")

        break