# SCENARIO:
# A library has a large number of books. Users can:
# 1) Sort all book titles alphabetically (calls sorting.py)
# 2) Search for a specific book title (calls searching.py)
# The system runs in terminal and accepts user input.

from sorting import merge_sort   
from searching import linear_search   

BOOKS = [
    "Data Structures", "Algorithms Unlocked", "Operating Systems",
    "Database Systems", "Computer Networks", "Artificial Intelligence",
    "Python Crash Course", "Clean Code", "Deep Learning", "Machine Learning",
    "Linear Algebra", "Discrete Mathematics", "Compiler Design",
    "Software Engineering", "Game Programming", "Cloud Computing",
    "Web Development", "Java Programming", "C Programming", "C++ Programming",
    "Cybersecurity Basics", "Ethical Hacking", "Quantum Computing",
    "Mobile App Development", "Networking Essentials", "Data Mining",
    "Computer Graphics", "Neural Networks", "Distributed Systems",
    "Big Data Fundamentals", "Data Visualization", "Digital Logic Design"
]

# SCENARIO: "Librarian wants to print a clean alphabetical list of all books."
def sort_books():
    print("\nSorting all book titles alphabetically...")
    sorted_list = merge_sort(BOOKS)
    for b in sorted_list:
        print("-", b)
    print("\nTotal books:", len(sorted_list))


# Search for a book
# SCENARIO: "User wants to check if the library has a particular book."
# Uses linear search because the original list is unsorted.
def search_book():
    title = input("\nEnter the book title to search: ").strip()

    idx = linear_search(BOOKS, title)
    if idx == -1:
        print("Book NOT found.")
    else:
        print(f"Book FOUND at position {idx} in the unsorted list.")



def main():
    while True:
        print("\n====== LIBRARY SYSTEM ======")
        print("1. Sort all books")
        print("2. Search for a book")
        print("3. Exit")
        choice = input("\nChoose an option: ")

        if choice == "1":
            sort_books()
        elif choice == "2":
            search_book()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
