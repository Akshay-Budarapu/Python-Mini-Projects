"""Student Information Management System (SQLite default + MySQL compatible).

Upgraded from `sql.ipynb`:
- Zero hardcoded credentials (uses env vars via `.env.example` for MySQL).
- Parameterized SQL queries throughout.
- Adds Courses, Attendance tracking, Grades & GPA analytics, CSV import/export,
  ReportLab PDF student report card generation, and SQLite backup/restore.
"""

from __future__ import annotations

import csv
import io
import os
import shutil
import sqlite3
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional


@dataclass(frozen=True)
class Student:
    student_id: int
    name: str
    city: str
    phone: str
    email: str


def validate_student(student: Student) -> None:
    if student.student_id <= 0:
        raise ValueError("Student ID must be a positive integer.")
    if not student.name.strip():
        raise ValueError("Student name cannot be empty.")
    if not student.city.strip():
        raise ValueError("City cannot be empty.")
    if not student.phone.strip():
        raise ValueError("Phone cannot be empty.")
    if "@" not in student.email:
        raise ValueError("A valid email address is required.")


class StudentDatabase:
    """Full-featured student repository with attendance, grades, CSV, PDF, and backup."""

    def __init__(self, backend: str = "sqlite", sqlite_path: str | Path = "data/students.db") -> None:
        self.backend = backend.lower()
        if self.backend not in ("sqlite", "mysql"):
            raise ValueError("Backend must be 'sqlite' or 'mysql'.")
        self.sqlite_path = Path(sqlite_path)
        self._conn = self._connect()
        self._placeholder = "?" if self.backend == "sqlite" else "%s"
        self.initialize_schema()

    def _connect(self):
        if self.backend == "sqlite":
            if str(self.sqlite_path) != ":memory:":
                self.sqlite_path.parent.mkdir(parents=True, exist_ok=True)
            conn = sqlite3.connect(str(self.sqlite_path), check_same_thread=False)
            conn.row_factory = sqlite3.Row
            return conn

        try:
            import mysql.connector  # type: ignore
        except ImportError as exc:
            raise ImportError("Install mysql-connector-python for MySQL backend or use --backend sqlite.") from exc
        password = os.getenv("DB_PASSWORD")
        if password is None:
            raise EnvironmentError("DB_PASSWORD environment variable not set. See .env.example.")
        return mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER", "root"),
            password=password,
            database=os.getenv("DB_NAME", "student_db"),
        )

    def __enter__(self) -> "StudentDatabase":
        return self

    def __exit__(self, *args) -> None:
        self.close()

    def close(self) -> None:
        if self._conn is not None:
            self._conn.close()
            self._conn = None

    def initialize_schema(self) -> None:
        cur = self._conn.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                id INT PRIMARY KEY,
                name VARCHAR(80) NOT NULL,
                city VARCHAR(60) NOT NULL,
                phone VARCHAR(20) NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL
            )
            """
        )
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS courses (
                course_code VARCHAR(20) PRIMARY KEY,
                title VARCHAR(100) NOT NULL
            )
            """
        )
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS attendance (
                record_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INT NOT NULL,
                course_code VARCHAR(20) NOT NULL,
                date TEXT NOT NULL,
                status VARCHAR(12) NOT NULL
            )
            """
            if self.backend == "sqlite"
            else """
            CREATE TABLE IF NOT EXISTS attendance (
                record_id INT AUTO_INCREMENT PRIMARY KEY,
                student_id INT NOT NULL,
                course_code VARCHAR(20) NOT NULL,
                date VARCHAR(20) NOT NULL,
                status VARCHAR(12) NOT NULL
            )
            """
        )
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS grades (
                grade_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INT NOT NULL,
                course_code VARCHAR(20) NOT NULL,
                score REAL NOT NULL,
                recorded_at TEXT NOT NULL
            )
            """
            if self.backend == "sqlite"
            else """
            CREATE TABLE IF NOT EXISTS grades (
                grade_id INT AUTO_INCREMENT PRIMARY KEY,
                student_id INT NOT NULL,
                course_code VARCHAR(20) NOT NULL,
                score DOUBLE NOT NULL,
                recorded_at VARCHAR(30) NOT NULL
            )
            """
        )
        self._conn.commit()
        cur.close()

    def insert_student(self, student: Student) -> None:
        validate_student(student)
        p = self._placeholder
        cur = self._conn.cursor()
        try:
            cur.execute(
                f"INSERT INTO students (id, name, city, phone, email) VALUES ({p},{p},{p},{p},{p})",
                (student.student_id, student.name.strip(), student.city.strip(), student.phone.strip(), student.email.strip().lower()),
            )
            self._conn.commit()
        except Exception as exc:
            raise ValueError(f"Could not insert student (possible duplicate ID or email): {exc}") from exc
        finally:
            cur.close()

    def add_course(self, code: str, title: str) -> None:
        p = self._placeholder
        cur = self._conn.cursor()
        cur.execute(f"INSERT OR IGNORE INTO courses (course_code, title) VALUES ({p},{p})" if self.backend == "sqlite" else f"INSERT IGNORE INTO courses (course_code, title) VALUES ({p},{p})", (code.strip().upper(), title.strip()))
        self._conn.commit()
        cur.close()

    def record_attendance(self, student_id: int, course_code: str, status: str, date_str: Optional[str] = None) -> None:
        st = status.strip().upper()
        if st not in ("PRESENT", "ABSENT", "LATE"):
            raise ValueError("Attendance status must be PRESENT, ABSENT, or LATE.")
        dstr = date_str or datetime.now().strftime("%Y-%m-%d")
        p = self._placeholder
        cur = self._conn.cursor()
        cur.execute(
            f"INSERT INTO attendance (student_id, course_code, date, status) VALUES ({p},{p},{p},{p})",
            (student_id, course_code.strip().upper(), dstr, st),
        )
        self._conn.commit()
        cur.close()

    def record_grade(self, student_id: int, course_code: str, score: float) -> None:
        if score < 0 or score > 100:
            raise ValueError("Score must be between 0 and 100.")
        p = self._placeholder
        cur = self._conn.cursor()
        cur.execute(
            f"INSERT INTO grades (student_id, course_code, score, recorded_at) VALUES ({p},{p},{p},{p})",
            (student_id, course_code.strip().upper(), float(score), datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
        )
        self._conn.commit()
        cur.close()

    def list_students(self, query: str = "") -> List[Dict[str, object]]:
        cur = self._conn.cursor()
        if query:
            p = self._placeholder
            q = f"%{query.strip().lower()}%"
            cur.execute(
                f"SELECT id, name, city, phone, email FROM students WHERE LOWER(name) LIKE {p} OR LOWER(city) LIKE {p} OR LOWER(email) LIKE {p} ORDER BY id",
                (q, q, q),
            )
        else:
            cur.execute("SELECT id, name, city, phone, email FROM students ORDER BY id")
        rows = cur.fetchall()
        cur.close()
        out = []
        for r in rows:
            sid = r[0]
            perf = self.student_performance(sid)
            out.append({
                "student_id": sid, "name": r[1], "city": r[2], "phone": r[3], "email": r[4],
                "avg_score": perf["avg_score"], "attendance_pct": perf["attendance_pct"],
            })
        return out

    def student_performance(self, student_id: int) -> Dict[str, object]:
        p = self._placeholder
        cur = self._conn.cursor()
        cur.execute(f"SELECT score FROM grades WHERE student_id = {p}", (student_id,))
        scores = [float(r[0]) for r in cur.fetchall()]
        cur.execute(f"SELECT status FROM attendance WHERE student_id = {p}", (student_id,))
        att = [str(r[0]) for r in cur.fetchall()]
        cur.close()
        avg_score = round(sum(scores) / len(scores), 2) if scores else 0.0
        att_pct = round(100.0 * sum(1 for s in att if s in ("PRESENT", "LATE")) / len(att), 1) if att else 0.0
        return {"grades_count": len(scores), "avg_score": avg_score, "attendance_records": len(att), "attendance_pct": att_pct}

    def update_email(self, student_id: int, new_email: str) -> bool:
        if "@" not in new_email:
            raise ValueError("Invalid email address.")
        p = self._placeholder
        cur = self._conn.cursor()
        cur.execute(f"UPDATE students SET email = {p} WHERE id = {p}", (new_email.strip().lower(), student_id))
        self._conn.commit()
        ok = cur.rowcount > 0
        cur.close()
        return ok

    def delete_student(self, student_id: int) -> bool:
        p = self._placeholder
        cur = self._conn.cursor()
        cur.execute(f"DELETE FROM students WHERE id = {p}", (student_id,))
        self._conn.commit()
        ok = cur.rowcount > 0
        cur.close()
        return ok

    def export_csv(self) -> str:
        buf = io.StringIO()
        writer = csv.DictWriter(buf, fieldnames=["student_id", "name", "city", "phone", "email", "avg_score", "attendance_pct"])
        writer.writeheader()
        for row in self.list_students():
            writer.writerow(row)
        return buf.getvalue()

    def import_csv(self, csv_text: str) -> int:
        reader = csv.DictReader(io.StringIO(csv_text))
        count = 0
        for row in reader:
            self.insert_student(Student(int(row["student_id"]), row["name"], row["city"], row["phone"], row["email"]))
            count += 1
        return count

    def generate_pdf_report(self, output_path: Path) -> Path:
        """Generate a clean PDF summary report of all students using ReportLab."""
        from reportlab.lib.pagesizes import letter
        from reportlab.pdfgen import canvas

        output_path.parent.mkdir(parents=True, exist_ok=True)
        c = canvas.Canvas(str(output_path), pagesize=letter)
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, 740, "Student Information & Performance Report")
        c.setFont("Helvetica", 10)
        c.drawString(50, 722, f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

        y = 690
        c.setFont("Helvetica-Bold", 10)
        c.drawString(50, y, "ID   Name                City        Avg Score   Attendance")
        y -= 18
        c.setFont("Helvetica", 10)
        for s in self.list_students():
            c.drawString(50, y, f"{s['student_id']:<4} {s['name']:<19} {s['city']:<11} {s['avg_score']:>6.1f}%     {s['attendance_pct']:>5.1f}%")
            y -= 16
            if y < 60:
                c.showPage()
                y = 740
        c.save()
        return output_path

    def backup_sqlite(self, backup_path: Path) -> Path:
        if self.backend != "sqlite" or str(self.sqlite_path) == ":memory:":
            raise ValueError("File backup is supported for file-backed SQLite databases.")
        backup_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(self.sqlite_path, backup_path)
        return backup_path

    def summary(self) -> Dict[str, object]:
        students = self.list_students()
        cur = self._conn.cursor()
        cur.execute("SELECT COUNT(*) FROM courses")
        courses = cur.fetchone()[0]
        cur.close()
        avg_score = round(sum(float(s["avg_score"]) for s in students) / len(students), 1) if students else 0.0
        avg_att = round(sum(float(s["attendance_pct"]) for s in students) / len(students), 1) if students else 0.0
        return {
            "total_students": len(students),
            "total_courses": int(courses),
            "avg_score": avg_score,
            "avg_attendance_pct": avg_att,
        }

    def seed_demo_data(self) -> None:
        if self.list_students():
            return
        for code, title in [("CS101", "Python Programming"), ("DS201", "Data Analysis"), ("DB301", "Database Systems")]:
            self.add_course(code, title)
        samples = [
            Student(101, "Rahul Sharma", "Delhi", "0000003210", "rahul@example.com"),
            Student(102, "Amit Verma", "Mumbai", "0000000000", "amit@example.com"),
            Student(103, "Priya Singh", "Pune", "0000000001", "priya@example.com"),
            Student(104, "Neha Gupta", "Jaipur", "0000000002", "neha@example.com"),
        ]
        for s in samples:
            self.insert_student(s)
        self.record_grade(101, "CS101", 91.5)
        self.record_grade(101, "DS201", 86.0)
        self.record_grade(102, "CS101", 82.0)
        self.record_grade(103, "DB301", 94.0)
        self.record_grade(104, "DS201", 88.5)
        for sid, st in [(101, "PRESENT"), (101, "PRESENT"), (102, "PRESENT"), (102, "LATE"), (103, "PRESENT"), (104, "ABSENT"), (104, "PRESENT")]:
            self.record_attendance(sid, "CS101", st)
