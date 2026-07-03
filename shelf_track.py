

def create_book_table():
    '''This function creates the book table.'''
    try:
        cursor.execute(
            '''
            CREATE TABLE IF NOT EXISTS
            book(
            id INTEGER PRIMARY KEY,
            title TEXT,
            authorID INTEGER,
            qty INTEGER,
            FOREIGN KEY (authorID) REFERENCES author(id)
            )
            '''
        )
        db.commit()
        print("Book table has been created.")

    except Exception as e:
        db.rollback()
        print("Error:", e)


def insert_default_books():
    '''This function inserts the default books' information
    into the book table.'''
    try:
        # Check if the table already contains data.
        cursor.execute('''SELECT COUNT(*) FROM book ''')
        count = cursor.fetchone()[0]

        # Insert default books if table is empty.
        if count == 0:

            book_info = [
                (3001, 'A Tale of Two Cities', 1290, 30),
                (3002, "Harry Potter and the Philosopher's Stone", 8937, 40),
                (3003, 'The Lion, the Witch and the Wardrobe', 2356, 25),
                (3004, 'The Lord of the Rings', 6380, 37),
                (3005, "Alice's Adventures in Wonderland", 5620, 12)
            ]

            cursor.executemany(
                '''INSERT INTO book(id, title, authorID, qty)
                VALUES (?, ?, ?, ?)''', book_info
            )

            db.commit()
            print("Values have been added to the book table.")

    except Exception as e:
        db.rollback()
        print("Error:", e)


def create_author_table():
    '''This function creates the author table.'''
    try:
        cursor.execute(
            '''
            CREATE TABLE IF NOT EXISTS
            author(id INTEGER PRIMARY KEY, name TEXT, country TEXT)
            '''
        )
        db.commit()
        print("Author table has been created.")

    except Exception as e:
        db.rollback()
        print("Error:", e)


def insert_default_authors():
    '''This function inserts the default authors' information
    into the author table.'''
    try:
        # Check if the table already contains data.
        cursor.execute('''SELECT COUNT(*) FROM author ''')
        count = cursor.fetchone()[0]

        # Insert default books if table is empty.
        if count == 0:

            author_info = [
                (1290, 'Charles Dickens', 'England'),
                (8937, 'J.K. Rowling', 'England'),
                (2356, 'C.S. Lewis', 'Ireland'),
                (6380, 'J.R.R. Tolkien', 'South Africa'),
                (5620, 'Lewis Carroll', 'England')
            ]

            cursor.executemany(
                '''INSERT INTO author(id, name, country)
                VALUES (?, ?, ?)''', author_info
            )

            db.commit()
            print("Values have been added to the author table.")

    except Exception as e:
        db.rollback()
        print("Error:", e)


def get_valid_id(prompt):

    while True:
        user_input = input(prompt)

        if user_input.isdigit() and len(user_input) == 4:
            return int(user_input)

        print("ID must be exactly 4 digits.")


def register_author(author_id):
    '''This author registers a new author if the Author ID does not exist.'''

    print("Author ID does not exist."
          "\nPlease register the author first.")

    author_name = input("Please enter the author's name: ")
    author_country = input("Please enter the author's country: ")

    try:
        cursor.execute(
            '''
            INSERT INTO author(id, name, country)
            VALUES (?, ?, ?)
            ''', (author_id, author_name, author_country)
        )
        db.commit()
        print("Author successfully registered.")

    except Exception as e:
        db.rollback()
        print("Error registering author: ", e)


def enter_book():
    '''This function will enable the user to enter a book into the database.'''
    # Prompt user to enter book information.
    book_id = get_valid_id("Enter the ID of the book you would like to add: ")

    # Check if the ID already exists
    cursor.execute('''SELECT * FROM book WHERE id = ?''',
                   (book_id,)
                   )
    if cursor.fetchone():
        print("A book with this ID already exists.")
        return

    book_title = input("Please enter the title of the book: ")

    author_id = get_valid_id("Please enter the author's ID: ")

    # Check if the author exists.
    cursor.execute('''SELECT * FROM author WHERE id = ?''',
                   (author_id,)
                   )
    author = cursor.fetchone()

    if author is None:
        register_author(author_id)

    while True:
        try:
            book_qty = int(input("Please enter the quantity of the book: "))
            break
        except ValueError:
            print("Please enter a valid number for quantity.")

    new_book = book_id, book_title, author_id, book_qty

    try:
        cursor.execute('''
        INSERT INTO book(id, title, authorID, qty)
        VALUES (?, ?, ?, ?)
        ''', new_book)

        db.commit()
        print("Book was added successfully!")
    except sqlite3.IntegrityError:
        print("A book with this ID already exists.")


def update_book():
    '''This function updates a specific book, using the book's ID'''
    book_id = get_valid_id(
        "Enter the ID of the book you would like to update: ")

    # Retrieve author info using INNER JOIN
    cursor.execute(
        '''
        SELECT book.title, author.id, author.name, author.country
        FROM book
        INNER JOIN author
        ON book.authorID = author.id
        WHERE book.id = ?
        ''', (book_id,)
    )

    result = cursor.fetchone()

    if result is None:
        print("Book not found.")
        return

    title, author_id, author_name, author_country = result

    # Display current information
    print("\nCurrent details: ")
    print(
        "-" * 50
        + f"\n\nTitle: {title}"
        + f"\nAuthor's Name: {author_name}"
        + f"\nAuthor's Country: {author_country}"
        + "\n"
        + "-" * 50
       )
    print("What would you like to update:"
          "\n1. Author's Name"
          "\n2. Author's Country"
          "\n3. Author's Name and Country")
    try:
        choice = int(input("Please enter your choice: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if choice == 1:
        new_name = input("Enter the new Author's Name: ")
        cursor.execute(
            '''UPDATE author
            SET name = ?
            WHERE id = ?''', (new_name, author_id)
        )
        db.commit()
        print("The Author's Name has been changed.")

    elif choice == 2:
        new_country = input("Enter the new Author's Country: ")
        cursor.execute(
            '''UPDATE author
            SET country = ?
            WHERE id = ?''', (new_country, author_id)
        )
        db.commit()
        print("The Author's Country has been changed.")

    elif choice == 3:
        new_name = input("Enter the new Author's Name: ")
        new_country = input("Enter the new Author's Country: ")
        cursor.execute(
            '''UPDATE author
            SET name = ?, country = ?
            WHERE id = ?''', (new_name, new_country, author_id)
        )
        db.commit()
        print("The Author's Name and Country has been changed.")


def delete_book():
    '''This function will enable a user to delete a book's
    information from the database, using the book ID.'''

    book_id = get_valid_id(
        "Enter the ID of the book you would like to delete: ")

    # Check if the book exists.
    cursor.execute(
        '''
        SELECT * FROM book
        WHERE id = ?
        ''', (book_id,)
    )

    book = cursor.fetchone()

    if book is None:
        print("Book not found.")
        return

    # Display current book info.
    print("Current book details: \n"
          f"Book ID: {book[0]}\n"
          f"Book Title: {book[1]}\n"
          f"Author ID: {book[2]}\n"
          f"Quantity: {book[3]}\n"
          )

    confirm = input(
        "Are you sure you want to delete this book? (Y/N): ").upper()

    if confirm == "Y":
        cursor.execute('''DELETE FROM book WHERE id = ? ''', (book_id,))
        db.commit()
        print(f"Book with {book_id} has been deleted.")

    else:
        print("The book has not been deleted.")


def search_book():
    '''This function will enable the user to search for a certain book
    according to the book's ID.'''

    book_id = get_valid_id("Enter the ID of the book you are searching for: ")

    # Check if the book exists.
    cursor.execute(
        '''
        SELECT * FROM book
        WHERE id = ?
        ''', (book_id,)
    )

    book = cursor.fetchone()

    if book is None:
        print("Book not found.")
        return

    # Display current book info.
    print("Searched book details: \n"
          f"Book ID: {book[0]}\n"
          f"Book Title: {book[1]}\n"
          f"Author ID: {book[2]}\n"
          f"Quantity: {book[3]}\n"
          )


def view_all_books():
    '''This function will let the user view all books.
    It will display the Title, Author's Name and Author's Country'''

    cursor.execute(
        '''SELECT book.title, author.name, author.country
        FROM book
        JOIN author
        ON book.authorID = author.id'''
    )
    results = cursor.fetchall()

    titles = []
    author_names = []
    author_countries = []

    for title, author_name, author_country in results:
        titles.append(title)
        author_names.append(author_name)
        author_countries.append(author_country)

    print("\nDetails:")

    for title, author_name, author_country in zip(
            titles, author_names, author_countries):

        print(
             "-" * 50
             + f"\n\nTitle: {title}"
             + f"\nAuthor's Name: {author_name}"
             + f"\nAuthor's Country: {author_country}"
             )

    print("-" * 50)


def main():
    
    global db, cursor

    with sqlite3.connect("ebookstore.db") as db:
        cursor = db.cursor()

        create_author_table()
        insert_default_authors()
        create_book_table()
        insert_default_books()

        while True:

            print(
                "Main menu:"
                "\n1. Enter book"
                "\n2. Update book"
                "\n3. Delete book"
                "\n4. Search books"
                "\n5. View details of all books"
                "\n0. Exit"
            )
            try:
                menu_input = int(input("Enter your selection: "))
            except ValueError:
                print("Please enter a valid number.")
                continue

            if menu_input == 1:
                enter_book()

            elif menu_input == 2:
                update_book()

            elif menu_input == 3:
                delete_book()

            elif menu_input == 4:
                search_book()

            elif menu_input == 5:
                view_all_books()

            elif menu_input == 0:
                print("Goodbye!")
                break

            else:
                print("Invalid selection. Please try again.")

if __name__ == "__main__":
    main()
