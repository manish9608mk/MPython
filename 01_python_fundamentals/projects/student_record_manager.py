"""Integrated project: in-memory student record manager.

Practice dictionaries, sets, lists, strings, conditions, loops, sorting,
input validation, functions and simple reporting. No database or file
persistence yet: the next phase can extend this design.

Data model: records = {student_id: {"name": str, "marks": {subject: int}}}
Student IDs are nonempty strings. Marks are integers from 0 to 100.
A record may exist before marks are entered.
"""


def add_student(records, student_id, name):
    student_id, name = student_id.strip(), name.strip()
    if not student_id or not name:
        raise ValueError("ID and name are required")
    if student_id in records:
        raise ValueError("Student ID already exists")
    records[student_id] = {"name": name, "marks": {}}


def set_mark(records, student_id, subject, mark):
    subject = subject.strip().lower()
    if not subject:
        raise ValueError("Subject is required")
    if type(mark) is not int or not 0 <= mark <= 100:
        raise ValueError("Mark must be an integer from 0 to 100")
    if student_id not in records:
        raise ValueError("Student not found")
    records[student_id]["marks"][subject] = mark


def average(record):
    marks = record["marks"].values()
    return sum(marks) / len(marks) if marks else None


def leaderboard(records):
    rows = [(student_id, record["name"], average(record))
            for student_id, record in records.items() if record["marks"]]
    return sorted(rows, key=lambda row: (-row[2], row[0]))


def subjects(records):
    return {subject for record in records.values() for subject in record["marks"]}


def remove_student(records, student_id):
    return records.pop(student_id, None) is not None


def display(records):
    if not records:
        print("No students yet.")
    for student_id, record in records.items():
        score = average(record)
        formatted = "No marks" if score is None else f"{score:.2f}"
        print(f"{student_id} | {record['name']} | {formatted}")


def main():
    records = {}
    while True:
        print("\n1 Add student  2 Set mark  3 List  4 Leaderboard  5 Remove  6 Subjects  0 Exit")
        try:
            choice = input("Choice: ").strip()
            if choice == "0":
                break
            elif choice == "1":
                add_student(records, input("ID: "), input("Name: "))
            elif choice == "2":
                student_id = input("ID: ").strip()
                subject = input("Subject: ")
                set_mark(records, student_id, subject, int(input("Mark: ")))
            elif choice == "3":
                display(records)
            elif choice == "4":
                for student_id, name, score in leaderboard(records):
                    print(f"{student_id} | {name} | {score:.2f}")
            elif choice == "5":
                print("Removed" if remove_student(records, input("ID: ").strip()) else "Not found")
            elif choice == "6":
                print(", ".join(sorted(subjects(records))) or "No subjects")
            else:
                print("Invalid choice")
        except ValueError as error:
            print(error)
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break


if __name__ == "__main__":
    main()
