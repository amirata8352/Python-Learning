# ==========================================================
# # Project Name: Rock, Paper, Scissors Game
# # Description: A simple game played against the computer.
# # Developer   : AmirAta
# ==========================================================

import random
randomNumber = random.randint(0, 2)

print("rock, scissors, paper?")

player_1 = input("Player_1 make your move: ")
if player_1 not in ["rock", "paper", "scissors"]:
    print("Something went wrong!...")
else:
    if randomNumber == 0:
        computerMove = "rock"
    elif randomNumber == 1:
        computerMove = "paper"
    elif randomNumber == 2:
        computerMove = "scissors"
        
    player_2 = computerMove
    print(f"Player_2 make your move: {computerMove}")
    
    if player_1 == player_2:
        print("It's a tie!...")
    elif player_1 == "rock":
        if player_2 == "scissors":
            print("Player_1 won!...")
        elif player_2 == "paper":
            print("Player_2 won!...")
    elif player_1 == "paper":
        if player_2 == "scissors":
            print("Player_2 won!...")
        elif player_2 == "rock":
            print("Player_1 won!...")
    elif player_1 == "scissors":
        if player_2 == "rock":
            print("Player_2 won!...")
        elif player_2 == "paper":
            print("Player_1 won!...")

print("----------------")