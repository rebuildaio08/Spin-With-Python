# This program implements a simple secret code language in Python.
# It can both encode and decode messages based on a set of specific rules.
# The code is organized into functions for clarity and reusability.

import random
import string

def generate_random_chars(length=3):
    """
    Generates a random string of a specified length.
    
    Args:
        length (int): The desired length of the random string.
        
    Returns:
        str: A string of random lowercase letters.
    """
    return ''.join(random.choices(string.ascii_lowercase, k=length))

def code_message(message):
    """
    Encodes a given message according to the secret code rules.
    
    Rules:
    - If a word has at least 3 characters:
        - Remove the first letter and append it to the end.
        - Prepend and append three random characters.
    - If a word has less than 3 characters:
        - Simply reverse the string.
        
    Args:
        message (str): The string message to encode.
        
    Returns:
        str: The encoded message.
    """
    words = message.split()
    coded_words = []
    
    for word in words:
        if len(word) >= 3:
            # Rule 1: Move first letter to end and add random characters.
            first_letter = word[0]
            rest_of_word = word[1:]
            
            random_start = generate_random_chars()
            random_end = generate_random_chars()
            
            coded_word = random_start + rest_of_word + first_letter + random_end
            coded_words.append(coded_word)
        else:
            # Rule 2: Reverse the string.
            coded_word = word[::-1]
            coded_words.append(coded_word)
            
    return " ".join(coded_words)

def decode_message(message):
    """
    Decodes a given message according to the secret code rules.
    
    Rules:
    - If a word has at least 3 characters:
    - Remove the three characters from the start and end.
    - Remove the last letter of the remaining part and append it to the beginning.
    - If a word has less than 3 characters:
    dQ- Simply reverse the string.
    dQ
    Args:
        message (str): The string message to decode.
        
    Returns:
        str: The decoded message.
    """
    words = message.split()
    decoded_words = []
    
    for word in words:
        # The minimum length for a coded word from a 3-char word is 7 (3 + 3 + 1).
        if len(word) >= 7:
            # Rule 1: Remove random characters and move last letter to the beginning.
            # Step 1: Remove the random characters.
            temp_word = word[3:-3]
            # Step 2: Move the last letter (which was the original first) to the beginning.
            last_letter = temp_word[-1]
            rest_of_word = temp_word[:-1]
            
            decoded_word = last_letter + rest_of_word
            decoded_words.append(decoded_word)
        else:
            # Rule 2: Reverse the string.
            decoded_word = word[::-1]
            decoded_words.append(decoded_word)
            
    return " ".join(decoded_words)

def main():
    """
    The main function to run the interactive secret code program.
    """
    print("Welcome to the Secret Code Language Program!")
    
    while True:
        choice = input("\nDo you want to (C)ode or (D)ecode a message? Or (Q)uit? ").upper()
        
        if choice == 'C':
            message = input("Enter your message to code: ")
            coded_message = code_message(message)
            print(f"\nCoded message: {coded_message}")
            
        elif choice == 'D':
            message = input("Enter your message to decode: ")
            decoded_message = decode_message(message)
            print(f"\nDecoded message: {decoded_message}")
            
        elif choice == 'Q':
            print("Thank you for using the program. Goodbye!")
            break
            
        else:
            print("Invalid choice. Please enter 'C', 'D', or 'Q'.")

# This ensures the main function is called only when the script is executed directly.
if __name__ == "__main__":
    main()
