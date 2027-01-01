from db_connection import connect_database



def _prompt_int(prompt, allow_blank=False, default=None):
    while True:
        raw = input(prompt).strip()
        if allow_blank and raw == "":
            return default
        try:
            return int(raw)
        except ValueError:
            print("Please enter a valid whole number.")


def _prompt_float(prompt, allow_blank=False, default=None):
    while True:
        raw = input(prompt).strip()
        if allow_blank and raw == "":
            return default
        try:
            return float(raw)
        except ValueError:
            print("Please enter a valid number.")


def _print_student(student, detailed=True):
    student_id, name, email, age, course, marks = student
    print(f"ID: {student_id} | Name: {name} | Course: {course} | Marks: {marks}")
    if detailed:
        print(f"Email: {email} | Age: {age}")


def add_student():
    name = input("Enter Student Name: ").strip()
    email = input("Enter Email: ").strip()
    age = _prompt_int("Enter Age: ")
    course = input("Enter Course: ").strip()
    marks = _prompt_float("Enter Marks: ")

    query = """
    INSERT INTO students (name, email, age, course, marks)
    VALUES (%s, %s, %s, %s, %s)
    """
    values = (name, email, age, course, marks)

    connection = connect_database()
    if not connection:
        print("Failed to connect to the database.")
        return

    cursor = connection.cursor()
    try:
        cursor.execute(query, values)
        connection.commit()
        print("Student Added Successfully!")
    finally:
        cursor.close()
        connection.close()


def view_students():
    connection = connect_database()
    if not connection:
        print("Failed to connect to the database.")
        return

    cursor = connection.cursor()
    try:
        cursor.execute("SELECT * FROM students")
        students = cursor.fetchall()
        print("\n=== Student Records ===")
        if not students:
            print("No student records found.")
            return
        for student in students:
            _print_student(student, detailed=False)
    finally:
        cursor.close()
        connection.close()


def search_student():
    student_id = _prompt_int("Enter Student ID to search: ")

    connection = connect_database()
    if not connection:
        print("Failed to connect to the database.")
        return

    cursor = connection.cursor()
    try:
        cursor.execute("SELECT * FROM students WHERE student_id = %s", (student_id,))
        student = cursor.fetchone()
        if student:
            print("\n=== Student Details ===")
            _print_student(student, detailed=True)
        else:
            print("Student not found.")
    finally:
        cursor.close()
        connection.close()


def update_student():
    student_id = _prompt_int("Enter Student ID to update: ")

    connection = connect_database()
    if not connection:
        print("Failed to connect to the database.")
        return

    cursor = connection.cursor()
    try:
        cursor.execute("SELECT * FROM students WHERE student_id = %s", (student_id,))
        student = cursor.fetchone()
        if not student:
            print("Student not found.")
            return

        print("\n=== Current Student Details ===")
        _print_student(student, detailed=True)

        name_input = input("Enter New Name (leave blank to keep current): ").strip()
        email_input = input("Enter New Email (leave blank to keep current): ").strip()
        age = _prompt_int("Enter New Age (leave blank to keep current): ", allow_blank=True, default=student[3])
        course_input = input("Enter New Course (leave blank to keep current): ").strip()
        marks = _prompt_float("Enter New Marks (leave blank to keep current): ", allow_blank=True, default=student[5])

        name = name_input or student[1]
        email = email_input or student[2]
        course = course_input or student[4]

        update_query = """
        UPDATE students
        SET name = %s, email = %s, age = %s, course = %s, marks = %s
        WHERE student_id = %s
        """
        cursor.execute(update_query, (name, email, age, course, marks, student_id))
        connection.commit()
        print("Student Updated Successfully!")
    finally:
        cursor.close()
        connection.close()


def delete_student():
    student_id = _prompt_int("Enter Student ID to delete: ")

    connection = connect_database()
    if not connection:
        print("Failed to connect to the database.")
        return

    cursor = connection.cursor()
    try:
        cursor.execute("SELECT * FROM students WHERE student_id = %s", (student_id,))
        student = cursor.fetchone()
        if not student:
            print("Student not found.")
            return

        while True:
            confirm = input(f"Are you sure you want to delete student {student[1]}? (y/n): ").strip().lower()
            if confirm == "y":
                cursor.execute("DELETE FROM students WHERE student_id = %s", (student_id,))
                connection.commit()
                print("Student Deleted Successfully!")
                break
            if confirm == "n":
                print("Deletion Cancelled.")
                break
            print("Invalid Choice. Please enter 'y' or 'n'.")
    finally:
        cursor.close()
        connection.close()


def display_menu():
    print("\n=== Student Management System ===")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student by ID")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")


def main():
    from dotenv import load_dotenv

    load_dotenv()
    actions = {
        "1": add_student,
        "2": view_students,
        "3": search_student,
        "4": update_student,
        "5": delete_student,
    }

    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "6":
            print("Exiting Student Management System. Goodbye!")
            break

        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()