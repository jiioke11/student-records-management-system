# Students Records Management System

A simple Student Records Management System built using Python and SQLite. The application demonstrates how to create a relational database, store student information, and retrieve records using SQL queries.

## Features

- Create a student database automatically.
- Create a students table if it doesn't already exist.
- Store student information, including ID, first name, last name, email, and year of birth.
- Insert multiple student records using `executemany()`.
- Prevent duplicate primary key entries using `INSERT OR IGNORE`.
- Retrieve and display student records.
- Commit database changes and close the connection.

## Technologies Used

- **Python** – Application logic.
- **SQLite** – Database management.
- **SQL** – Table creation, data insertion, and retrieval.

## Database Structure

The application uses one table: `students`.

| Column | Description |
|---|---|
| id | Primary key identifying each student |
| first_name | Student's first name |
| last_name | Student's last name |
| email | Student's email address |
| year_of_birth | Student's year of birth |

## Getting Started

### Prerequisites

- Python 3 installed on your computer.

No additional packages are required because SQLite is included in Python's standard library through the `sqlite3` module.

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/jiioke11/student-records-management-system.git
   ```

2. Navigate into the project directory:

   ```bash
   cd student_records_management_system
   ```

3. Run the application:

   ```bash
   python main.py
   ```

The application automatically creates `students.db` and the `students` table if they do not already exist.

## How It Works

1. Connects to the SQLite database.
2. Creates the students table.
3. Inserts multiple student records.
4. Retrieves student IDs, names, and email addresses.
5. Displays the retrieved records in the terminal.
6. Commits changes and closes the database connection.

## Key Concepts Demonstrated

- Database connectivity with Python.
- SQLite database creation.
- SQL table creation.
- Primary keys.
- Multiple record insertion with `executemany()`.
- Duplicate handling with `INSERT OR IGNORE`.
- Data retrieval using `SELECT`.
- Retrieving query results using `fetchall()`.

## Project Structure

```text
students-records-management/
│
├── main.py
├── students.db  (created automatically)
└── README.md
```

## Future Improvements

- Add functionality to register new students interactively.
- Implement student record search.
- Add update and delete operations.
- Introduce a menu-driven interface.

## Author

Author: Marvellous Chijioke