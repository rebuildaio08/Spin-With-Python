# This program creates a simple text-based quiz game similar to "Who Wants to Be a Millionaire".
# It uses a list of dictionaries to store questions, options, and the correct answer,
# which is a more robust and scalable approach than separate lists.

# Data structure to hold the questions, options, and correct answers.
# Using a list of dictionaries makes the data clean and easy to manage.
quiz_questions = [
    {
        "question": "Which company created Facebook?",
        "options": ["A. Python", "B. Javascript", "C. Meta", "D. None"],
        "answer": "C",
        "prize": 10000
    },
    {
        "question": "Which animal is India's national animal?",
        "options": ["A. Tiger", "B. Elephant", "C. Buffalo", "D. Lion"],
        "answer": "A",
        "prize": 20000
    },
    {
        "question": "Who is the flying super hero in the MCU?",
        "options": ["A. Captain America", "B. Black Panther", "C. Iron Man", "D. Black Widow"],
        "answer": "C",
        "prize": 70000
    }
]

def play_game():
    """
    Main function to run the quiz game.
    """
    current_winnings = 0
    
    print("Welcome to the quiz game!")
    print("Answer the questions correctly to increase your winnings.\n")

    # Loop through each question in the quiz_questions list.
    for i, q in enumerate(quiz_questions):
        print(f"Question for Rs. {q['prize']:,}:")
        print(f"{i+1}. {q['question']}")
        
        # Display the options in a formatted way.
        # This handles any number of options in the future.
        for option in q['options']:
            print(f"   {option}")
        
        # Get the user's input and ensure it's a valid option.
        while True:
            user_answer = input("Enter your option (A, B, C, or D): ").upper()
            if user_answer in ["A", "B", "C", "D"]:
                break
            else:
                print("Invalid input. Please enter A, B, C, or D.")

        # Check if the user's answer is correct.
        if user_answer == q['answer']:
            print("Correct answer! You've won this round.")
            current_winnings += q['prize']
            print(f"Your current winnings are: Rs. {current_winnings:,}\n")
        else:
            # If the answer is wrong, the game ends.
            print("Wrong answer! Game over.")
            print(f"You are taking home: Rs. {current_winnings:,}")
            return  # Exit the function, which ends the game.
    
    # This block of code is reached only if the player answers all questions correctly.
    print("Congratulations! You have answered all the questions correctly!")
    print(f"You are taking home the total amount of: Rs. {current_winnings:,}")

# Run the game when the script is executed.
if __name__ == "__main__":
    play_game()

