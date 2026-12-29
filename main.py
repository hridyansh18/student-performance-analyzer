import csv

# Tracking variables
higher_percentage = 0
topper = ""

pass_count = 0
fail_count = 0
total_student = 0

total_python = 0
total_dbms = 0
total_maths = 0

higher_python = 0
python_topper = ""

higher_dbms = 0
dbms_topper = ""

higher_maths = 0
maths_topper = ""

# Reading data from CSV
with open("student.csv", "r") as file:
    reader = csv.DictReader(file)
    print("=== Student Performance Analyzer ===")

    for row in reader:
        name = row["Name"]
        python = int(row["Python"])
        dbms = int(row["DBMS"])
        maths = int(row["Maths"])

        total_marks = python + dbms + maths
        percentage = (total_marks / 300) * 100
        print(f"{name} - Percentage : {percentage:.2f}%")

        # Grade calculation
        if percentage >= 90:
            print("Grade : A+")
        elif percentage >= 80:
            print("Grade : A")
        elif percentage >= 70:
            print("Grade : B")
        elif percentage >= 60:
            print("Grade : C")
        elif percentage >= 40:
            print("Grade : D")
        else:
            print("Grade : Fail")

        # Overall Topper update
        if percentage > higher_percentage:
            higher_percentage = percentage
            topper = name

        # Totals & Pass/Fail count
        total_student += 1
        total_python += python
        total_dbms += dbms
        total_maths += maths

        if percentage >= 40:
            pass_count += 1
        else:
            fail_count += 1

        # Subject-wise Topper update
        if python > higher_python:
            higher_python = python
            python_topper = name

        if dbms > higher_dbms:
            higher_dbms = dbms
            dbms_topper = name

        if maths > higher_maths:
            higher_maths = maths
            maths_topper = name

# Final Report Generation
if total_student > 0:
    total_rate = (pass_count / total_student) * 100
    python_rate = total_python / total_student
    dbms_rate = total_dbms / total_student
    maths_rate = total_maths / total_student

    # Class Topper Section
    print("\n=== Class Topper ===")
    print(f"Topper : {topper}")
    print(f"Highest Percentage : {higher_percentage:.2f}%")

    # Class Result Section
    print("\n=== Class Result ===")
    print(f"Total Student : {total_student}")
    print(f"Pass Student : {pass_count}")
    print(f"Fail Student : {fail_count}")
    print(f"Pass Rate : {total_rate:.2f}%")

    # Subject-wise Average Section
    print("\n=== Average Subject Rate ===")
    print(f"Python Avg : {python_rate:.2f}")
    print(f"DBMS Avg : {dbms_rate:.2f}")
    print(f"Maths Avg : {maths_rate:.2f}")

    # Subject-wise Topper Section
    print("\n=== Subject Wise Topper ===")
    print(f"Python Topper : {python_topper} ({higher_python} Marks)")
    print(f"DBMS Topper : {dbms_topper} ({higher_dbms} Marks)")
    print(f"Maths Topper : {maths_topper} ({higher_maths} Marks)")

else:
    print("\nNo student records found!")
