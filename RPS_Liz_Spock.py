# Rock Paper Scissors (Lizard Spock)

import random

print("==================================================")
print("Welcome to Rock, Paper Scissors! (Lizard Spock...)")
print("==================================================")

# Values assigned to each option so to be manipulated later.

rock = 0
paper = 0
scissors = 0
lizard = 0
spock = 0

print("Your options are:")
print("  1. Rock")
print("  2. Paper")
print("  3. Scissors")
print("  4. Lizard")
print("  5. Spock")

# Value assigned to player through their input.

player = int(input("Please enter your selection (1, 2, 3, 4 or 5): "))

if player == 1:
    print("You chose: Rock!")
    rock += 1
elif player == 2:
    print("You chose: Paper!")
    paper += 1
elif player == 3:
    print("You chose: Scissors!")
    scissors += 1
elif player == 4:
    print("You chose: Lizard!")
    lizard += 1
else:
    print("You chose: Spock!")
    spock += 1

# Selection for computer's choice. Randomly generated.
# Value assigned to computer through random module.

computer = random.randint(1, 5)

if computer == 1:
    print("The computer chose: Rock!")
    rock += 1
elif computer == 2:
    print("The computer chose: Paper!")
    paper += 1
elif computer == 3:
    print("The computer chose: Scissors!")
    scissors += 1
elif computer == 4:
    print("The computer chose: Lizard!")
    lizard += 1
else:
    print("The computer chose: Spock!")
    spock += 1

# Standard Outcomes for rock, paper scissors in favour of the player:
# Can't simply say if player > computer because of the added values of Lizard and Spock.

if player == computer:
    print("You have tied...")
elif player == 1 and computer == 3:
    print("Rock crushes Scissors! You win!")
elif player == 2 and computer == 1:
    print("Paper covers Rock! You win!")
elif player == 3 and computer == 2:
    print("Scissors cuts Paper! You win!")

# Standard Outcomes for rock, paper scissors in favour of the computer:

if computer == 1 and player == 3:
    print("Rock crushes Scissors! You lose...")
elif computer == 2 and player == 1:
    print("Paper covers Rock! You lose...")
elif computer == 3 and player == 2:
    print("Scissors cuts Paper! You lose...")

# Added Outconmes for Lizard and Spock in favour of the player:

if player == 4 and computer == 2:
    print("Lizard eats Paper! You win!")
elif player == 4 and computer == 5:
    print("Lizard poisons Spock! You win!")
elif player == 5 and computer == 1:
    print("Spock vaporizes Rock! You win!")
elif player == 5 and computer == 3:
    print("Spock smashes Scissors! You win!")

# Added Outcomes for Lizard and Spock in favour of the computer:

if computer == 4 and player == 2:
    print("Lizard eats Paper! You lose...")
elif computer == 4 and player == 5:
    print("Lizard poisons Spock! You lose...")
elif computer == 5 and player == 1:
    print("Spock vaporizes Rock! You lose...")
elif computer == 5 and player == 3:
    print("Spock smashes Scissors! You lose...")