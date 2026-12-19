class Library:
    def __init__(self, list_of_books, name):
        self.books_list = list_of_books
        self.name = name
        self.lend_dict = {}  # Isme save hoga ki kisne kaunsi book li hai

    def display_books(self):
        print(f"\n--- {self.name} mein maujood kitabein ---")
        for book in self.books_list:
            print(f"- {book}")

    def lend_book(self, user, book):
        if book not in self.books_list:
            print(f"Sorry, '{book}' hamari library mein nahi hai.")
        elif book in self.lend_dict:
            print(f"Ye kitab abhi '{self.lend_dict[book]}' ne li hui hai.")
        else:
            self.lend_dict[book] = user
            print("Aapko kitab issue kar di gayi hai. Record update ho gaya!")

    def add_book(self, book):
        self.books_list.append(book)
        print(f"'{book}' ko library mein add kar diya gaya hai.")

    def return_book(self, book):
        if book in self.lend_dict:
            self.lend_dict.pop(book)
            print(f"Shukriya! '{book}' wapas jama ho gayi hai.")
        else:
            print("Ye kitab issue hi nahi ki gayi thi.")

# Main Program
if __name__ == '__main__':
    my_library = Library(
        ['Python Basics', 'Data Structures', 'Rich Dad Poor Dad', 'Algorithms'],
        "Meri Library"
    )

    while True:
        print(f"\n=== Welcome to {my_library.name} ===")
        print("1. Books Dekhein")
        print("2. Book Issue Karein")
        print("3. Nayi Book Add Karein")
        print("4. Book Return Karein")
        print("5. Exit")

        choice = input("Apna option chunein (1-5): ")

        if choice == '1':
            my_library.display_books()
        elif choice == '2':
            book = input("Book ka naam likhein: ")
            user = input("Apna naam likhein: ")
            my_library.lend_book(user, book)
        elif choice == '3':
            book = input("Jo book add karni hai uska naam likhein: ")
            my_library.add_book(book)
        elif choice == '4':
            book = input("Return karne wali book ka naam likhein: ")
            my_library.return_book(book)
        elif choice == '5':
            print("Library system band ho raha hai. Alvida!")
            break
        else:
            print("Galat option chuna hai, kripya 1 se 5 ke beech chunein.")