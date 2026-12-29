Student Performance Analyzer

A Python-based command-line application that reads student exam marks from a CSV dataset (student.csv) and generates a comprehensive academic performance report, including individual percentages, automated grade assignment, pass/fail analytics, overall class topper, and subject-wise toppers.

Table of Contents

• Features
• Tech Stack & Requirements
• Project Structure
• Grading System
• Input CSV Format
• Installation & Usage
• Sample Output
• Edge Cases Handled
• Future Enhancements
• Author

Features

• Automated Percentage & Grade Calculation: Computes each student's total marks out of 300, percentage (formatted to 2 decimal places), and assigns a corresponding letter grade (A+ to Fail).
• Class Result Summary: Tracks total enrolled students, total passed students, total failed students, and calculates the overall class pass rate percentage.
• Overall Class Topper Detection: Identifies the top-performing student across all subjects along with their highest percentage.
• Subject-Wise Analytics: Calculates the class average score and identifies the individual subject topper with highest marks for Python, DBMS, and Maths.
• Zero External Dependencies: Built purely using Python's standard library (csv module), making it lightweight and easy to run anywhere.

Tech Stack & Requirements

• Language: Python 3.x
• Built-in Module Used: csv (csv.DictReader)
• External Libraries: None required

Project Structure

Show Code
Download diagram SVG
(Note: If your Python script has a different filename, update main.py accordingly when running the commands below.)

Grading System

Each subject is evaluated out of 100 marks (Total = 300 marks). Grades are assigned based on the overall percentage:

Percentage Range	Grade	Result Status
90.00% – 100.00%
	A+	Pass
80.00% – 89.99%
	A	Pass
70.00% – 79.99%
	B	Pass
60.00% – 69.99%
	C	Pass
40.00% – 59.99%
	D	Pass
Below 40.00%
	Fail	Fail

Grading SystemExport to Sheets

Input CSV Format

Place a file named student.csv in the same folder as your Python script. The file must contain the exact column headers Name,Python,DBMS,Maths:
csv
Name,Python,DBMS,Maths
Aman,85,78,90
Rahul,65,72,68
Priya,92,88,95
Rohit,35,40,45
Neha,75,82,80
Use code with caution.

Installation & Usage

1. Clone the repository:bash
git clone https://github.com/hridyansh18/student-performance-analyzer.git
Use code with caution.
2. Navigate to the project directory:bash
cd student-performance-analyzer
Use code with caution.
3. Run the script:bash
python main.py
Use code with caution.

Sample Output

text
=== Student Performance Analyzer ===
Aman - Percentage : 84.33%
Grade : A
Rahul - Percentage : 68.33%
Grade : C
Priya - Percentage : 91.67%
Grade : A+
Rohit - Percentage : 40.00%
Grade : D
Neha - Percentage : 79.00%
Grade : B

=== Class Topper ===
Topper : Priya
Highest Percentage : 91.67%

=== Class Result ===
Total Student : 5
Pass Student : 5
Fail Student : 0
Pass Rate : 100.00%

=== Average Subject Rate ===
Python Avg : 70.40
DBMS Avg : 72.00
Maths Avg : 75.60

=== Subject Wise Topper ===
Python Topper : Priya (92 Marks)
DBMS Topper : Priya (88 Marks)
Maths Topper : Priya (95 Marks)
Use code with caution.

Edge Cases Handled

• Empty CSV File: Safely checks if total_student > 0: before computing averages or pass rates to prevent ZeroDivisionError.
• Exact Boundary Scores: Accurately classifies boundary percentages such as 40.00% as Pass (Grade : D) and 39.67% as Fail.

Future Enhancements

• Support for tie-breaking when multiple students share the same highest score.
• Exporting the generated summary report to a .txt or .csv output file.
• Dynamic subject detection so the script works with any number of subjects.

Author

• Hridyansh — GitHub Profile
