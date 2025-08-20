# This program demonstrates a simple Library management system using a Python class.
# The data (the list of books) is stored in the computer's memory and is not
# saved to a file, which means it will be lost when the program ends.

class Library:
    """
    A class to represent a library and manage its collection of books.
    """
    def __init__(self):
        """
        Initializes a new Library instance.
        
        The books are stored in a list, and the number of books is
        tracked as a separate variable for convenience.
        """
        self.books = []
        self.no_of_books = 0

    def addBook(self, book_name):
        """
        Adds a new book to the library's collection.
        
        Args:
            book_name (str): The title of the book to add.
        """
        # Append the new book to the list.
        self.books.append(book_name)
        # Update the book count.
        self.no_of_books = len(self.books)
        print(f"Book '{book_name}' has been added.")

    def showAllBooks(self):
        """
        Prints the title of every book currently in the library's collection.
        """
        # Check if the library is empty.
        if self.no_of_books == 0:
            print("The library currently has no books.")
            return

        print("\nHere are all the books in the library:")
        # Iterate through the list of books and print each one.
        for book in self.books:
            print(f"- {book}")
        print("\n")
            
    def getNumberOfBooks(self):
        """
        Returns the total number of books in the library.
        
        Returns:
            int: The total count of books.
        """
        return self.no_of_books

# --- Program Execution ---

# This section runs when the script is executed directly.
if __name__ == "__main__":
    # Create an instance of the Library class.
    # At this point, the library is empty.
    my_library = Library()
    
    # Let's add some books.
    print("--- Adding books to the library ---")
    my_library.addBook("The Hitchhiker's Guide to the Galaxy")
    my_library.addBook("Pride and Prejudice")
    my_library.addBook("To Kill a Mockingbird")
    
    # Now, let's see all the books in the library.
    my_library.showAllBooks()
    
    # And let's get the total number of books using the method.
    total_books = my_library.getNumberOfBooks()
    print(f"The library currently has a total of {total_books} books.")
    
    # Demonstration of non-persistence.
    # When this program finishes running, the 'my_library' object will be destroyed.
    # The books you added will be gone, and if you run the program again,
    # the library will start from scratch.
    print("\n--- Program finished ---")
    print("Note: The books added are stored in memory and will not be saved.")
    print("Run the program again, and the library will be empty.")
