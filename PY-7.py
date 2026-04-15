import random
def roll_dice():
    return random.randint(1, 6)
def decide_winner(player, computer):
    if player > computer:
        return "Player"
    elif computer > player:
        return "Computer"
    else:
        return "Tie"
def save_result(player_score, computer_score, winner):
    with open("scores.txt", "a") as file:
        file.write(f"Player: {player_score}, Computer: {computer_score}, Winner: {winner}\n")
def read_results():
    try:
        with open("scores.txt", "r") as file:
            print("\nPrevious Game Results:")
            print(file.read())
    except FileNotFoundError:
        print("No previous records found.")
def play_game():
    rounds = int(input("Enter number of rounds: "))
    
    player_score = 0
    computer_score = 0

    for i in range(1, rounds + 1):
        input(f"\nPress Enter to roll dice (Round {i})...")
        
        player_roll = roll_dice()
        computer_roll = roll_dice()
        
        print(f"Player rolled: {player_roll}")
        print(f"Computer rolled: {computer_roll}")
        
        winner = decide_winner(player_roll, computer_roll)
        
        if winner == "Player":
            player_score += 1
        elif winner == "Computer":
            computer_score += 1
        
        print(f"Result: {winner}")
    print("\nFinal Scores:")
    print("Player:", player_score)
    print("Computer:", computer_score)

    if player_score > computer_score:
        final_winner = "Player"
    elif computer_score > player_score:
        final_winner = "Computer"
    else:
        final_winner = "Tie"

    print(" Winner:", final_winner)
    save_result(player_score, computer_score, final_winner)
    read_results()
play_game()
