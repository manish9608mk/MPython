"""Run: python3 -m unittest discover -s projects -v (from phase folder)."""

import unittest
from student_record_manager import (
    add_student, set_mark, average, leaderboard, subjects, remove_student
)


class StudentRecordTests(unittest.TestCase):
    def setUp(self):
        self.records = {}
        add_student(self.records, "1", "Asha")

    def test_add_and_trim(self):
        add_student(self.records, " 2 ", " Ravi ")
        self.assertEqual(self.records["2"]["name"], "Ravi")

    def test_duplicate_and_empty(self):
        for student_id, name in [("1", "Other"), ("", "Asha"), ("2", " ")]:
            with self.assertRaises(ValueError):
                add_student(self.records, student_id, name)

    def test_marks_and_average(self):
        self.assertIsNone(average(self.records["1"]))
        set_mark(self.records, "1", "Math", 0)
        set_mark(self.records, "1", "Python", 100)
        self.assertEqual(average(self.records["1"]), 50)
        set_mark(self.records, "1", " math ", 80)
        self.assertEqual(average(self.records["1"]), 90)

    def test_invalid_mark(self):
        for mark in (-1, 101, True, 1.5, "90"):
            with self.assertRaises(ValueError):
                set_mark(self.records, "1", "Math", mark)
        self.assertEqual(self.records["1"]["marks"], {})

    def test_unknown_student_and_subject(self):
        with self.assertRaises(ValueError):
            set_mark(self.records, "2", "Math", 80)
        with self.assertRaises(ValueError):
            set_mark(self.records, "1", " ", 80)

    def test_leaderboard_and_ties(self):
        add_student(self.records, "2", "Ravi")
        add_student(self.records, "3", "Meera")
        set_mark(self.records, "2", "Math", 90)
        set_mark(self.records, "1", "Math", 90)
        self.assertEqual(leaderboard(self.records), [
            ("1", "Asha", 90.0), ("2", "Ravi", 90.0)
        ])
        self.assertEqual(subjects(self.records), {"math"})

    def test_remove(self):
        self.assertTrue(remove_student(self.records, "1"))
        self.assertFalse(remove_student(self.records, "1"))
        self.assertEqual(self.records, {})


if __name__ == "__main__":
    unittest.main()
