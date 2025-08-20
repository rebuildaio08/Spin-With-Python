# A proper way to validate an email address in Python using regular expressions.
# Regular expressions are a powerful tool for pattern matching and are the standard
# way to validate complex strings like email addresses.

import re

# Define a regular expression pattern for a valid email.
# This pattern is robust but still understandable.
# Let's break it down:
# ^          - Matches the start of the string.
# [a-z0-9\._]+ - Matches one or more lowercase letters, digits, dots (.), or underscores (_).
# @          - Matches the literal '@' symbol.
# [a-z0-9]+   - Matches one or more lowercase letters or digits for the domain name (e.g., 'gmail').
# \.         - Matches the literal '.' symbol. It needs to be escaped with a backslash.
# [a-z]{2,4} - Matches a top-level domain with 2 to 4 characters (e.g., 'com', 'org', 'info').
# $          - Matches the end of the string.
email_pattern = "^[a-z0-9\._]+[@][a-z0-9]+[\.][a-z]{2,4}$"

def validate_email(email_address):
    """
    Validates an email address against a predefined regular expression pattern.
    
    Args:
        email_address (str): The email string to validate.
        
    Returns:
        bool: True if the email is valid, False otherwise.
    """
    if re.search(email_pattern, email_address):
        return True
    else:
        return False

# Example usage of the validation function
if __name__ == "__main__":
    while True:
        # Using a try-except block to gracefully handle potential user input errors.
        try:
            user_email = input("Enter your email (or 'exit' to quit): ")
            if user_email.lower() == 'exit':
                print("Exiting the program. Goodbye!")
                break
            
            if validate_email(user_email):
                print("✔️ Right email. It is a valid format!")
            else:
                print("❌ Wrong email. The format is not valid.")
        except Exception as e:
            print(f"An error occurred: {e}. Please try again.")

