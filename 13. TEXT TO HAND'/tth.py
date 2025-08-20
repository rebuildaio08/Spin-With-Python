"""
Text to Handwriting Converter

This script uses the 'pywhatkit' library to convert a given text string
into a handwriting-style image. It demonstrates how to customize the
output color and filename.

How to run:
1. Install the library: pip install pywhatkit
2. Run this script: python your_file_name.py
"""

import pywhatkit as pw

def convert_text_to_handwriting(text, filename="handwriting.png", color=(0, 0, 138)):
    """
    Converts a string of text into a handwriting-style image file.

    Args:
        text (str): The text content to be converted.
        filename (str): The name of the output image file (e.g., "my_notes.png").
                        Defaults to "handwriting.png".
        color (tuple): The RGB color of the "ink". This is an RGB tuple,
                        e.g., (255, 0, 0) for red or (0, 0, 138) for blue.
    """
    print(f"Converting text to handwriting image: '{filename}'...")
    try:
        pw.text_to_handwriting(text, save_to=filename, rgb=color)
        print(f"Successfully saved to {filename}")
    except Exception as e:
        print(f"An error occurred: {e}")

# --- EXAMPLE USAGE ---
if __name__ == "__main__":
    # Define a sample text string
    my_text = """Python is a high-level, general-purpose programming language.
Its design philosophy emphasizes code readability with its use of significant indentation.
It is an interpreted language that is widely used for web development,
data science, artificial intelligence, and more."""

    # 1. Convert text to a handwriting image in a deep blue color (default)
    print("--- Example 1: Creating a blue handwriting image ---")
    convert_text_to_handwriting(my_text) # Uses default filename and color

    # 2. Convert the same text to a red handwriting image with a different filename
    print("\n--- Example 2: Creating a red handwriting image ---")
    convert_text_to_handwriting(my_text, filename="red_handwriting.png", color=(255, 0, 0))

    # 3. You can also use a different text string
    another_text = "This is a second example with a different text in a purple color."
    print("\n--- Example 3: Creating a purple handwriting image ---")
    convert_text_to_handwriting(another_text, filename="purple_notes.png", color=(128, 0, 128))

    print("\nAll conversions complete.")

