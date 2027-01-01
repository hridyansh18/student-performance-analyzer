import csv
import os
from flask import Flask, jsonify, render_template, request
from mysql.connector import Error
from db_connection import connect_database

app = Flask(__name__)


def grade_from_percentage(pct: float) -> tuple[str, str]:
    if pct >= 90:
        return "A+", "Pass"
    if pct >= 80:
        return "A", "Pass"
    if pct >= 70:
        return "B", "Pass"
    if pct >= 60:
        return "C", "Pass"
    if pct >= 40:
        return "D", "Pass"
    return "Fail", "Fail"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/students", methods=["GET"])
def list_students():
    q = (request.args.get("q") or "").strip()
    conn = connect_database()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
    cur = conn.cursor(dictionary=True)
    try:
        if q:
            like = f"%{q}%"
            if q.isdigit():
                cur.execute(
                    """
                    SELECT student_id, name, email, age, course, marks
                    FROM students
                    WHERE student_id = %s OR name LIKE %s OR email LIKE %s OR course LIKE %s
                    ORDER BY student_id DESC
                    """,
                    (int(q), like, like, like),
                )
            else:
                cur.execute(
                    """
                    SELECT student_id, name, email, age, course, marks
                    FROM students
                    WHERE name LIKE %s OR email LIKE %s OR course LIKE %s
                    ORDER BY student_id DESC
                    """,
                    (like, like, like),
                )
        else:
            cur.execute("SELECT student_id, name, email, age, course, marks FROM students ORDER BY student_id DESC")

        rows = cur.fetchall()
        for r in rows:
            pct = float(r["marks"])
            grade, status = grade_from_percentage(pct)
            r["grade"] = grade
            r["status"] = status
        return jsonify(rows)
    finally:
        cur.close()
        conn.close()

@app.route("/api/students", methods=["POST"])
def create_student():
    data = request.get_json(force=True)
    try:
        name = str(data["name"]).strip()
        email = str(data["email"]).strip()
        age = int(data["age"])
        course = str(data["course"]).strip()
        marks = float(data["marks"])
    except (KeyError, TypeError, ValueError):
        return jsonify({"error": "Invalid input fields"}), 400

    if not name or not email or not course:
        return jsonify({"error": "Name, email, and course are required"}), 400

    conn = connect_database()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO students (name, email, age, course, marks) VALUES (%s, %s, %s, %s, %s)",
            (name, email, age, course, marks),
        )
        conn.commit()
        return jsonify({"message": "Student added", "student_id": cur.lastrowid}), 201
    except Error as err:
        conn.rollback()
        return jsonify({"error": str(err)}), 400
    finally:
        cur.close()
        conn.close()


@app.route("/api/students/<int:student_id>", methods=["PUT"])
def edit_student(student_id: int):
    data = request.get_json(force=True)
    conn = connect_database()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("SELECT * FROM students WHERE student_id = %s", (student_id,))
        existing = cur.fetchone()
        if not existing:
            return jsonify({"error": "Student not found"}), 404

        name = str(data.get("name", existing["name"])).strip() or existing["name"]
        email = str(data.get("email", existing["email"])).strip() or existing["email"]
        age = int(data["age"]) if data.get("age") not in (None, "") else existing["age"]
        course = str(data.get("course", existing["course"])).strip() or existing["course"]
        marks = float(data["marks"]) if data.get("marks") not in (None, "") else existing["marks"]

        cur.execute(
            """
            UPDATE students
            SET name = %s, email = %s, age = %s, course = %s, marks = %s
            WHERE student_id = %s
            """,
            (name, email, age, course, marks, student_id),
        )
        conn.commit()
        return jsonify({"message": "Student updated"})
    except Error as err:
        conn.rollback()
        return jsonify({"error": str(err)}), 400
    finally:
        cur.close()
        conn.close()


@app.route("/api/students/<int:student_id>", methods=["DELETE"])
def remove_student(student_id: int):
    conn = connect_database()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
    cur = conn.cursor()
    try:
        cur.execute("DELETE FROM students WHERE student_id = %s", (student_id,))
        conn.commit()
        if cur.rowcount == 0:
            return jsonify({"error": "Student not found"}), 404
        return jsonify({"message": "Student deleted"})
    finally:
        cur.close()
        conn.close()


@app.route("/api/csv-report", methods=["GET"])
def csv_report():
    csv_path = os.path.join(os.path.dirname(__file__), "student.csv")
    if not os.path.exists(csv_path):
        return jsonify({"error": "student.csv not found"}), 404

    students = []
    totals = {"Python": 0, "DBMS": 0, "Maths": 0}
    top_subject = {
        "Python": {"name": "", "marks": -1},
        "DBMS": {"name": "", "marks": -1},
        "Maths": {"name": "", "marks": -1},
    }
    pass_count = 0
    topper = {"name": "", "percentage": -1.0}

    with open(csv_path, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row["Name"].strip()
            py = int(row["Python"])
            dbms = int(row["DBMS"])
            maths = int(row["Maths"])
            pct = (py + dbms + maths) / 300 * 100
            grade, status = grade_from_percentage(pct)
            if status == "Pass":
                pass_count += 1
            if pct > topper["percentage"]:
                topper = {"name": name, "percentage": round(pct, 2)}

            for subj, val in [("Python", py), ("DBMS", dbms), ("Maths", maths)]:
                totals[subj] += val
                if val > top_subject[subj]["marks"]:
                    top_subject[subj] = {"name": name, "marks": val}

            students.append({
                "name": name,
                "python": py,
                "dbms": dbms,
                "maths": maths,
                "percentage": round(pct, 2),
                "grade": grade,
                "status": status,
            })

    count = len(students)
    return jsonify({
        "total_students": count,
        "pass_count": pass_count,
        "fail_count": count - pass_count,
        "pass_rate": round((pass_count / count) * 100, 2) if count else 0,
        "topper": topper,
        "averages": {k: round(v / count, 2) for k, v in totals.items()} if count else {},
        "subject_toppers": top_subject,
        "records": students,
    })


if __name__ == "__main__":
    app.run(debug=True)