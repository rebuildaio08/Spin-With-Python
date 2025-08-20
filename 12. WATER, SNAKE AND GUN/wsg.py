"""
Snake, Water, Gun Game

This program allows a user to play the classic game against the computer.
It uses a function to determine the winner based on the rules.

Rules:
- Gun beats Snake
- Snake beats Water
- Water beats Gun
"""

import random

# --- GAME LOGIC FUNCTIONS ---

def get_computer_choice():
    """
    Randomly selects a choice for the computer from the available options.
    """
    choices = ["snake", "water", "gun"]
    return random.choice(choices)

def get_user_choice():
    """
    Prompts the user to enter a choice and validates the input.
    """
    # A dictionary to map user input numbers to game choices
    choice_map = {
        0: "snake",
        1: "water",
        2: "gun"
    }
    while True:
        try:
            user_input = int(input("Enter your choice:\nPress 0 for Snake, 1 for Water, or 2 for Gun: "))
            if user_input in choice_map:
                return choice_map[user_input]
            else:
                print("Invalid input. Please enter 0, 1, or 2.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def determine_winner(player_choice, computer_choice):
    """
    Compares the player's choice and the computer's choice to determine the winner.
    Returns 'win', 'lose', or 'draw'.
    """
    # Define the winning conditions
    if player_choice == computer_choice:
        return "draw"
    
    # Check for player win scenarios
    if (player_choice == "gun" and computer_choice == "snake") or \
       (player_choice == "snake" and computer_choice == "water") or \
       (player_choice == "water" and computer_choice == "gun"):
        return "win"
    
    # If no win or draw, it must be a loss
    return "lose"

def play_game():
    """
    Main function to run a single round of the game.
    """
    print("\n--- NEW ROUND ---")
    player = get_user_choice()
    computer = get_computer_choice()
    
    print(f"\nYou chose: {player}")
    print(f"Computer chose: {computer}")
    
    result = determine_winner(player, computer)
    
    if result == "win":
        print("\n🎉 You win! 🎉")
    elif result == "lose":
        print("\n😭 You lose. 😭")
    else:
        print("\n🤝 It's a draw! 🤝")

# --- MAIN PROGRAM LOOP ---
if __name__ == "__main__":
    print("Welcome to Snake, Water, Gun!")
    while True:
        play_game()
        
        # Ask the user if they want to play again
        play_again = input("\nDo you want to play another round? (yes/no): ").lower()
        if play_again != "yes":
            print("Thanks for playing! Goodbye.")
            break