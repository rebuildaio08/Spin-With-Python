# This program demonstrates the use of Python's 're' module for regular expressions.
# Regular expressions, or regex, are a powerful way to find, match, and manipulate text based on patterns.
# The 're' module is built into Python, so no installation is required.

import re

# --- 1. Basic Matching with re.search() ---
# re.search() scans through a string looking for the first location where the pattern produces a match.
# It returns a match object if successful, or None if no match is found.
print("--- 1. Using re.search() ---")
pattern = r"Python"
text = """Regular expressions are a powerful tool for working with strings and text data in Python.
Whether you're matching patterns, replacing text, or extracting information, regular expressions
make it easy to perform complex string operations with just a few lines of code. With a little bit
of practice, you'll be able to use regular expressions to solve all sorts of string-related
problems in Python.
"""
match = re.search(pattern, text)

if match:
    print(f"Match found! The matched text is: '{match.group()}'")
    print(f"The match starts at index: {match.start()} and ends at index: {match.end()}")
else:
    print("No match found.")

# --- 2. Finding all Matches with re.findall() ---
# re.findall() returns a list of all non-overlapping matches in the string.
# It's useful for extracting multiple occurrences of a pattern.
print("\n--- 2. Using re.findall() ---")
pattern_find_all = r"[a-z]+at"  # Matches one or more lowercase letters followed by 'at'
text_find_all = "The cat is in the hat."
matches = re.findall(pattern_find_all, text_find_all)
print(f"Original text: '{text_find_all}'")
print(f"Found all matches for the pattern '{pattern_find_all}': {matches}")

# --- 3. Replacing Text with re.sub() ---
# re.sub() replaces all occurrences of the pattern in the string with a new string.
print("\n--- 3. Using re.sub() ---")
new_text = re.sub(pattern_find_all, "dog", text_find_all)
print(f"Text after substitution: '{new_text}'")

# --- 4. Iterating Through Matches with re.finditer() ---
# re.finditer() returns an iterator yielding match objects for all non-overlapping matches.
# This is useful when you need more information than just the matched text, such as the position.
print("\n--- 4. Using re.finditer() ---")
pattern_finditer = r"[A-Z]+ython"
text_finditer = """Regular expressions are a powerful tool 
for working with strings and text data in Python.
Whether you're matching patterns, replacing text, 
or extracting information, regular expressions 
make it easy to perform complex string operations 
with just a few lines of code. With a little bit 
of practice, you'll be able to use regular 
expressions to solve all sorts of string-related 
problems in Python and Cython.
"""
matches = re.finditer(pattern_finditer, text_finditer)

for match in matches:
    print(f"Found match: '{match.group()}'")
    print(f"  - Span (start, end index): {match.span()}")
    print(f"  - Extracted text from original string: '{text_finditer[match.start():match.end()]}'")

# --- 5. Common Regex Symbols and their Meanings ---
print("\n--- 5. Common Regex Symbols ---")
print("Here are some common symbols used in regular expressions:")
print("  - []: Represents a character class (e.g., [a-z] matches any lowercase letter)")
print("  - ^: Matches the beginning of the string")
print("  - $: Matches the end of the string")
print("  - .: Matches any character (except newline)")
print("  - ?: Matches zero or one occurrence of the preceding character/group")
print("  - |: Acts as an OR operator (e.g., 'cat|dog' matches either 'cat' or 'dog')")
print("  - *: Matches zero or more occurrences of the preceding character/group")
print("  - +: Matches one or more occurrences of the preceding character/group")
print("  - {}: Indicates the number of occurrences of the preceding RE to match (e.g., [0-9]{3})")
print("  - (): Encloses a group of REs to capture or apply an operator to")

# --- 6. Practical Example: Extracting an Email Address ---
print("\n--- 6. Practical Example: Extracting an Email Address ---")
text_email = "Please contact me at john.doe@example.co.uk or jane.smith@domain.com."
# This pattern matches one or more word characters, followed by '@', then more word characters,
# then a dot, and finally two or more word characters.
pattern_email = r"\w+@\w+\.\w+" 
matches_email = re.findall(pattern_email, text_email)

print(f"Original text: '{text_email}'")
print(f"Found email addresses: {matches_email}")
