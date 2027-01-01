# Student Performance Analyzer (Student Management System)

A command-line Python and MySQL application for managing student records (`students` table), including adding, viewing, searching, updating, and deleting records with environment-based database configuration.

## Features

- **Add Student (`add_student`)**: Prompts for name, email, age, course, and marks, then inserts a parameterized record into MySQL.
- **View All Students (`view_students`)**: Fetches and displays student records from the `students` table.
- **Search Student (`search_student`)**: Looks up a single student by `student_id` and displays full details.
- **Update Student (`update_student`)**: Shows current values and lets you update individual fields while leaving others blank to keep existing values.
- **Delete Student (`delete_student`)**: Confirms before deleting a student record by `student_id`.
- **Interactive CLI Loop (`main`)**: Menu-driven loop (`1-6`) until the user chooses Exit.
- **Environment-Based Config (`db_connection.py`)**: Reads database credentials via `python-dotenv` and `os.getenv`.

## Project Structure

```text
student_performance_analyzer/
├── main.py              # CLI menu loop and CRUD operations
├── db_connection.py     # MySQL connection helper using environment variables
├── schema.sql           # Database and students table DDL script
├── requirements.txt     # Python dependencies
├── .env.example         # Template for environment variables
├── .env                 # Local secrets (gitignored; do not commit)
├── .gitignore           # Ignored files and virtual environment rules
└── README.md            # Project documentation
```

## Prerequisites

- **Python 3.10+**
- **MySQL Server** (running locally, e.g., on `localhost:3306`)
- **MySQL Workbench** (optional, for running `schema.sql` and inspecting tables)

## Setup Instructions

### 1. Create the Database and Table

Run `schema.sql` in **MySQL Workbench** (open the file and click **Execute / Run**):

```sql
CREATE DATABASE IF NOT EXISTS student_management;
USE student_management;

CREATE TABLE IF NOT EXISTS students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    age INT NOT NULL,
    course VARCHAR(100) NOT NULL,
    marks FLOAT NOT NULL
);
```

If you prefer the CLI and `mysql` is in your `PATH`:

- **Command Prompt (CMD) / Git Bash / macOS / Linux**:
  ```bash
  mysql -u root -p < schema.sql
  ```
- **Windows PowerShell**:
  ```powershell
  Get-Content .\schema.sql | mysql -u root -p
  ```

### 2. Create and Activate a Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

On macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy `.env.example` to `.env` and fill in your local MySQL credentials:

```powershell
Copy-Item .env.example .env
```

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password_here
DB_NAME=student_management
```

### 5. Configure `.gitignore`

Make sure `.gitignore` ignores secrets and local environment artifacts (avoid a bare `*` rule, which ignores tracked source files as well):

```gitignore
.env
.venv/
__pycache__/
*.pyc
```

## Running the Application

```powershell
python main.py
```

Menu options:

1. Add Student
2. View All Students
3. Search Student by ID
4. Update Student
5. Delete Student
6. Exit

## Troubleshooting

- **`'mysql' is not recognized...` in PowerShell**: Use MySQL Workbench to run `schema.sql`, or add your MySQL `bin` directory (for example, `C:\Program Files\MySQL\MySQL Server 8.0\bin`) to Windows `PATH`.
- **`The '<' operator is reserved for future use.`**: PowerShell does not support `<` input redirection; use `Get-Content .\schema.sql | mysql -u root -p` or run the SQL in MySQL Workbench.
- **Database connection fails**: Confirm MySQL is running on `localhost:3306`, `.env` (not `.evn.example`) exists in the project root, and `load_dotenv()` is called before `connect_database()`.
- **Duplicate email error**: `students.email` has a `UNIQUE` constraint; use a different email or update the existing student.
