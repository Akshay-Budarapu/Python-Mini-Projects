"""Automated tests for StudentDatabase (CRUD, attendance, grades, CSV, PDF, backup)."""

from pathlib import Path
import tempfile
import unittest

from src.database import Student, StudentDatabase


class TestStudentDatabase(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmp.name) / "test.db"
        self.db = StudentDatabase("sqlite", self.db_path)

    def tearDown(self) -> None:
        self.db.close()
        self.tmp.cleanup()

    def test_crud_duplicate_protection_and_performance(self) -> None:
        s1 = Student(1, "Rahul Sharma", "Delhi", "0000003210", "rahul@example.com")
        self.db.insert_student(s1)
        with self.assertRaises(ValueError):
            self.db.insert_student(s1)

        self.db.add_course("CS101", "Python")
        self.db.record_grade(1, "CS101", 92.0)
        self.db.record_attendance(1, "CS101", "PRESENT")
        self.db.record_attendance(1, "CS101", "ABSENT")
        perf = self.db.student_performance(1)
        self.assertEqual(perf["avg_score"], 92.0)
        self.assertEqual(perf["attendance_pct"], 50.0)

    def test_csv_export_import_pdf_and_backup(self) -> None:
        self.db.seed_demo_data()
        csv_text = self.db.export_csv()
        self.assertIn("Rahul Sharma", csv_text)

        pdf = self.db.generate_pdf_report(Path(self.tmp.name) / "report.pdf")
        self.assertTrue(pdf.exists())
        self.assertGreater(pdf.stat().st_size, 500)

        bkp = self.db.backup_sqlite(Path(self.tmp.name) / "backup.db")
        self.assertTrue(bkp.exists())



    def test_api_auth_guard_rejects_unauthenticated(self) -> None:
        import os
        os.environ["STUDENT_DB_PATH"] = ":memory:"
        from fastapi import HTTPException
        from web_app import API_TOKEN, require_api_key

        with self.assertRaises(HTTPException) as ctx:
            require_api_key(None)
        self.assertEqual(ctx.exception.status_code, 401)
        self.assertIsNone(require_api_key(API_TOKEN))


if __name__ == "__main__":
    unittest.main()
