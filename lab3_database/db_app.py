"""
Лабораторная работа 3.
Тема: разработка приложения для работы с базой данных.

Улучшенная версия: приложение работает с SQLite через подкоманды CLI,
поддерживает CRUD-операции, поиск студентов и проверку входных данных.
"""

from __future__ import annotations

import argparse
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("students.db")


def connect(db_path: Path = DB_PATH) -> sqlite3.Connection:
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    return connection


def init_db(connection: sqlite3.Connection) -> None:
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            group_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            average_grade REAL NOT NULL CHECK(average_grade >= 0 AND average_grade <= 5),
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    connection.commit()


def validate_student(full_name: str, group_name: str, email: str, average_grade: float) -> None:
    if len(full_name.strip()) < 2:
        raise ValueError("ФИО должно содержать минимум 2 символа")
    if not group_name.strip():
        raise ValueError("Группа не должна быть пустой")
    if "@" not in email or "." not in email:
        raise ValueError("Email указан некорректно")
    if not 0 <= average_grade <= 5:
        raise ValueError("Средний балл должен быть от 0 до 5")


def add_student(connection: sqlite3.Connection, full_name: str, group_name: str, email: str, average_grade: float) -> int:
    validate_student(full_name, group_name, email, average_grade)
    cursor = connection.execute(
        "INSERT INTO students(full_name, group_name, email, average_grade) VALUES (?, ?, ?, ?)",
        (full_name.strip(), group_name.strip(), email.strip().lower(), average_grade),
    )
    connection.commit()
    return int(cursor.lastrowid)


def list_students(connection: sqlite3.Connection) -> list[sqlite3.Row]:
    return list(connection.execute("SELECT * FROM students ORDER BY id"))


def search_students(connection: sqlite3.Connection, query: str) -> list[sqlite3.Row]:
    like_query = f"%{query.strip()}%"
    return list(
        connection.execute(
            """
            SELECT * FROM students
            WHERE full_name LIKE ? OR group_name LIKE ? OR email LIKE ?
            ORDER BY id
            """,
            (like_query, like_query, like_query),
        )
    )


def update_grade(connection: sqlite3.Connection, student_id: int, average_grade: float) -> bool:
    if not 0 <= average_grade <= 5:
        raise ValueError("Средний балл должен быть от 0 до 5")
    cursor = connection.execute(
        "UPDATE students SET average_grade = ? WHERE id = ?",
        (average_grade, student_id),
    )
    connection.commit()
    return cursor.rowcount > 0


def delete_student(connection: sqlite3.Connection, student_id: int) -> bool:
    cursor = connection.execute("DELETE FROM students WHERE id = ?", (student_id,))
    connection.commit()
    return cursor.rowcount > 0


def print_students(students: list[sqlite3.Row]) -> None:
    if not students:
        print("Записи не найдены.")
        return
    print("ID | ФИО                 | Группа | Email                 | Балл")
    print("-" * 68)
    for student in students:
        print(
            f"{student['id']:>2} | {student['full_name']:<19} | {student['group_name']:<6} | "
            f"{student['email']:<21} | {student['average_grade']:.1f}"
        )


def run_demo(db_path: Path) -> None:
    if db_path.exists():
        db_path.unlink()
    with connect(db_path) as connection:
        init_db(connection)
        print(f"Создана база данных: {db_path.name}")
        ids = [
            add_student(connection, "Иван Петров", "ИС-21", "ivan.petrov@example.ru", 4.6),
            add_student(connection, "Анна Смирнова", "ИС-21", "anna.smirnova@example.ru", 4.9),
            add_student(connection, "Олег Кузнецов", "ПИ-22", "oleg.kuznetsov@example.ru", 4.2),
        ]
        print(f"Добавлены записи с ID: {ids}")
        print("\nВсе студенты:")
        print_students(list_students(connection))
        print("\nПоиск по группе ИС-21:")
        print_students(search_students(connection, "ИС-21"))
        update_grade(connection, ids[0], 4.8)
        print("\nПосле обновления оценки Ивана:")
        print_students(list_students(connection))
        delete_student(connection, ids[2])
        print("\nПосле удаления Олега:")
        print_students(list_students(connection))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="SQLite-приложение для учета студентов")
    parser.add_argument("--db", type=Path, default=DB_PATH, help="путь к файлу базы данных")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("demo", help="запустить демонстрационный сценарий")
    subparsers.add_parser("list", help="показать всех студентов")

    add = subparsers.add_parser("add", help="добавить студента")
    add.add_argument("full_name")
    add.add_argument("group_name")
    add.add_argument("email")
    add.add_argument("average_grade", type=float)

    search = subparsers.add_parser("search", help="найти студентов")
    search.add_argument("query")

    update = subparsers.add_parser("update-grade", help="изменить средний балл")
    update.add_argument("student_id", type=int)
    update.add_argument("average_grade", type=float)

    delete = subparsers.add_parser("delete", help="удалить студента")
    delete.add_argument("student_id", type=int)
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "demo":
        run_demo(args.db)
        return

    with connect(args.db) as connection:
        init_db(connection)
        if args.command == "add":
            student_id = add_student(connection, args.full_name, args.group_name, args.email, args.average_grade)
            print(f"Студент добавлен, ID = {student_id}")
        elif args.command == "list" or args.command is None:
            print_students(list_students(connection))
        elif args.command == "search":
            print_students(search_students(connection, args.query))
        elif args.command == "update-grade":
            print("Оценка обновлена" if update_grade(connection, args.student_id, args.average_grade) else "Студент не найден")
        elif args.command == "delete":
            print("Студент удален" if delete_student(connection, args.student_id) else "Студент не найден")


if __name__ == "__main__":
    main()
