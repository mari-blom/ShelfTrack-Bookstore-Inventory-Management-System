# ShelfTrack – Bookstore Inventory Management System

ShelfTrack is a Python command-line application developed as part of the HyperionDev Software Engineering Bootcamp. The application enables bookstore staff to manage a book inventory using an SQLite database.

The program automatically creates the required database and tables on first launch, populates them with sample data, and provides an easy-to-use menu for managing books and authors.

This project demonstrates the use of Python, SQLite, SQL, relational databases, modular programming, data validation, and exception handling.

---

## Features

- Add new books to the inventory
- Register new authors when adding books
- Update author information
- Delete books from the inventory
- Search for books by their ID
- View details of all books and authors
- Automatically create and populate the database
- Validate user input
- Handle database and input errors gracefully
- Use SQL INNER JOIN to retrieve related data

---

## Technologies Used

- Python 3
- SQLite3
- SQL

---

## Project Structure

```text
ShelfTrack-Bookstore-Inventory-Management-System/
│
├── shelf_track.py
└── README.md
```

---

## Database

The application automatically creates an SQLite database named **ebookstore.db** when it is run for the first time.

Two tables are created:

### Book

| Column   | Description |
|----------|----------------------------------------|
| id       | Book ID (Primary Key)                  |
| title    | Book title                             |
| authorID | Foreign Key linked to the Author table |
| qty      | Quantity in stock                      |

### Author

| Column | Description |
|---------|-------------|
| id      | Author ID (Primary Key) |
| name    | Author's name |
| country | Author's country |

The database is automatically populated with the following sample books:

- A Tale of Two Cities
- Harry Potter and the Philosopher's Stone
- The Lion, the Witch and the Wardrobe
- The Lord of the Rings
- Alice's Adventures in Wonderland

along with their corresponding authors.

---

## Database Relationship

```text
Author
------
id (PK)
name
country
     ▲
     │
     │
Book
------
id (PK)
title
authorID (FK)
qty
```

The application uses an **INNER JOIN** to retrieve author information when displaying and updating book details.

---

## Main Menu

```text
Main Menu

1. Enter book
2. Update book
3. Delete book
4. Search books
5. View details of all books
0. Exit
```

---

## Functionality

### Enter Book

Allows the user to:

- Add a new book
- Enter a unique Book ID
- Enter the book title
- Assign an existing author
- Register a new author if necessary
- Specify the stock quantity

### Update Book

Displays the current author information before allowing the user to:

- Update the author's name
- Update the author's country
- Update both the author's name and country

### Delete Book

Allows the user to delete a book by entering its ID.

Before deletion, the application displays the current book information and asks for confirmation.

### Search Books

Searches the database using the Book ID and displays:

- Book ID
- Title
- Author ID
- Quantity

### View Details of All Books

Displays every book together with its author information in a user-friendly format.

Example:

```text
--------------------------------------------------
Title: A Tale of Two Cities
Author's Name: Charles Dickens
Author's Country: England
--------------------------------------------------
Title: Harry Potter and the Philosopher's Stone
Author's Name: J.K. Rowling
Author's Country: England
--------------------------------------------------
```

---

## Input Validation

The application validates user input by ensuring:

- Book IDs contain exactly four digits
- Author IDs contain exactly four digits
- Quantities are valid integers
- Duplicate book IDs cannot be added
- Books exist before updating or deleting them

---

## Error Handling

The application includes exception handling for:

- Invalid menu selections
- Incorrect numerical input
- Duplicate primary keys
- Database errors
- Missing records

Clear and user-friendly error messages are displayed whenever an error occurs.

---

## Code Structure

The program is organised into reusable functions, including:

- Creating database tables
- Populating default data
- Validating IDs
- Registering authors
- Entering books
- Updating books
- Deleting books
- Searching books
- Viewing all books

This modular design improves readability, maintainability, and code reuse.

---

## Security

To improve security and data integrity, the application:

- Uses parameterized SQL queries (`?` placeholders)
- Validates user input before database operations
- Prevents duplicate primary keys
- Uses a context manager (`with sqlite3.connect(...)`) to automatically manage the database connection

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/mari-blom/ShelfTrack-Bookstore-Inventory-Management-System.git
```

2. Navigate to the project folder:

```bash
cd ShelfTrack-Bookstore-Inventory-Management-System
```

3. Run the application:

```bash
python shelf_track.py
```

When the program is run for the first time, it automatically:

- Creates the `ebookstore.db` database
- Creates the `book` and `author` tables
- Inserts the default books and authors

No manual database setup is required.

---

## Testing

The application was tested to verify:

- Database creation
- Table creation
- Default data insertion
- Adding books
- Registering authors
- Updating author information
- Deleting books
- Searching books
- Viewing all books
- Input validation
- Error handling

---

## Concepts Demonstrated

- Python programming
- SQLite databases
- CRUD operations
- SQL queries
- INNER JOIN
- Primary and Foreign Keys
- Parameterized SQL statements
- Functions and modular programming
- Data validation
- Exception handling
- Context managers
- Relational database design

---

## Learning Outcomes

This project demonstrates the ability to:

- Design and implement a relational database
- Build a complete CRUD application
- Work with related database tables
- Write modular and maintainable Python code
- Validate user input and handle errors effectively
- Retrieve related data using SQL joins
- Manage database connections safely

## Author

**Mari Blom**

Aspiring Software Developer with a strong foundation in Python, SQL, SQLite, Git, HTML, CSS, Bootstrap, and Django. Passionate about building clean, maintainable, and user-focused software solutions.

GitHub: https://github.com/mari-blom
