# Integrated Phase 01 project

## Student Record Manager

Run from the Phase 01 directory:

    python3 projects/student_record_manager.py
    python3 -m unittest discover -s projects -v

Try adding two students, assigning marks, updating a subject, listing the leaderboard, then removing one student.

The program uses in-memory nested dictionaries. It intentionally has no database, file persistence, authentication or network access.

Read the source in this order: data model, add_student, set_mark, average, leaderboard, subjects, remove_student, display, main. Each operation has a small responsibility.

## Build it yourself first

1. Design the dictionary structure.
2. Add and validate students.
3. Add subject marks.
4. Calculate averages without dividing by zero.
5. Sort by descending average and ascending ID for ties.
6. Add a menu and tests.

## Extensions for independent practice

- Add a subject-wise average report.
- Find students below a configurable threshold.
- Add search by name.
- Export and import records as JSON in Phase 02.
- Replace in-memory storage with SQLite in Phase 03.

The supplied solution is an educational reference. Reimplement and test it independently before marking the project as personally completed.
