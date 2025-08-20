"""
Typing Speed Test

This program measures a user's typing speed and accuracy.
It presents a random paragraph for the user to type and then calculates
their speed in words per second and the number of mistakes.
"""

from time import time
import random

def calculate_errors(original_text, user_input):
    """
    Calculates the number of mistakes by comparing each character of the
    original text and the user's input.
    
    Args:
        original_text (str): The text the user was supposed to type.
        user_input (str): The text the user actually typed.
    
    Returns:
        int: The total number of errors.
    """
    errors = 0
    # Iterate through the characters up to the length of the shorter string
    for i in range(min(len(original_text), len(user_input))):
        if original_text[i] != user_input[i]:
            errors += 1
    
    # Add any remaining characters from the longer string as errors
    errors += abs(len(original_text) - len(user_input))
    
    return errors

def calculate_speed(start_time, end_time, user_input):
    """
    Calculates the typing speed in words per second.
    
    Args:
        start_time (float): The time when the user started typing.
        end_time (float): The time when the user finished typing.
        user_input (str): The text the user typed.
    
    Returns:
        float: The typing speed in words per second.
    """
    time_taken = end_time - start_time
    # Avoid division by zero if the user finishes instantly
    if time_taken == 0:
        return 0.0
    
    # Speed is calculated as total characters typed divided by time taken.
    # We use 5 as an average word length to approximate words per minute.
    # The original code calculated w/s, so we'll stick to that.
    speed_wps = (len(user_input) / 5) / time_taken
    return round(speed_wps, 2)

def main():
    """
    Main function to run the typing test game loop.
    """
    # A list of paragraphs for the user to type
    typing_tests = [
        "A paragraph is a self-contained unit of discourse in writing dealing with a particular point or idea.",
        "my name is raj.",
        "welcome to wscube tech jodhpur"
    ]
    
    while True:
        ready_check = input("\nReady to test? (yes/no): ").lower()
        
        if ready_check == "yes":
            # Select a random paragraph for the user
            test_paragraph = random.choice(typing_tests)
            
            print("\n" + "="*20 + " TYPING TEST " + "="*20)
            print("Type the following paragraph and press Enter when you're done:")
            print("\n" + test_paragraph)
            
            # Start the timer
            start_time = time()
            
            # Get user's input
            user_input = input("\nEnter: ")
            
            # End the timer
            end_time = time()
            
            # Calculate and display results
            errors = calculate_errors(test_paragraph, user_input)
            speed = calculate_speed(start_time, end_time, user_input)
            
            print("\n" + "="*53)
            print(f"Speed: {speed} words/second")
            print(f"Errors: {errors}")
        
        elif ready_check == "no":
            print("\nThank you. Goodbye!")
            break
        
        else:
            print("\nWrong input. Please type 'yes' or 'no'.")

if __name__ == "__main__":
    main()
