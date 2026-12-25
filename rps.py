import random
print("welcome to rock paper scissors")
def ai():
    game_move = ["rock","paper","scissors"]
    current_ai_move = random.choice(game_move)
    return current_ai_move
def player():
    while True:
        current_ai_move = ai()
        player_move = input("choose between rock paper scissors:")
        if player_move not in ["rock", "paper", "scissors"]:
            print ("invalid move try again")
        elif current_ai_move== "rock" and player_move == "paper":
            print("you win")
            print(f"the ai played {current_ai_move}")
        elif current_ai_move == "scissors" and player_move == "rock":
            print("you win")
            print(f"the ai played {current_ai_move}")
        elif current_ai_move == "rock" and player_move == "scissors":
            print("ai wins")
            print(f"the ai played {current_ai_move}")
        elif current_ai_move == "scissors" and player_move == "paper":
            print("ai wins")
            print(f"the ai played {current_ai_move}")
        elif current_ai_move == "paper" and player_move == "rock":
            print("ai wins")
            print(f"the ai played {current_ai_move}")
        elif current_ai_move == "paper" and player_move == "scissors":
            print("you win")
            print(f"the ai played {current_ai_move}")
        elif current_ai_move == "scissors" and player_move == "scissors" or current_ai_move == "paper" and player_move == "paper" or current_ai_move == "rock" and player_move == "rock":
            print("it is a tie")
            print(f"the ai played {current_ai_move}")
player()
        
