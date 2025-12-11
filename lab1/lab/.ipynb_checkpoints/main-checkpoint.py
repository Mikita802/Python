from typing import List
import sys
from .models import Student
from .io_utils import read_csv, write_csv, export_top_n_csv
from .processing import (
    add_student, remove_student, update_grades,
    sort_students, group_statistics
)
from .errors import StudentManagementError

def input_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Введите целое число.")

def input_grades(prompt: str) -> List[int]:
    while True:
        try:
            raw = input(prompt).strip()
            if not raw:
                return []
            grades = [int(x.strip()) for x in raw.split(',')]
            for g in grades:
                if not (0 <= g <= 100):
                    raise ValueError
            return grades
        except ValueError:
            print("Оценки должны быть целыми числами от 0 до 100, разделёнными запятыми.")

def show_menu():
    print("\n=== Меню ===")
    print("1. Загрузить из CSV")
    print("2. Сохранить в CSV")
    print("3. Показать всех студентов")
    print("4. Добавить студента")
    print("5. Удалить студента по ID")
    print("6. Обновить оценки по ID")
    print("7. Показать статистику по группе")
    print("8. Экспорт ТОП-N студентов в CSV")
    print("9. Сортировка (avg/name/id)")
    print("0. Выход")

def main():
    students: List[Student] = []
    while True:
        show_menu()
        choice = input("Выберите пункт: ").strip()
        try:
            if choice == '1':
                path = input("Путь к CSV-файлу: ").strip()
                has_header = input("Есть заголовок? (y/n): ").strip().lower() == 'y'
                students = read_csv(path, has_header)
                print(f"Загружено {len(students)} студентов.")
            elif choice == '2':
                path = input("Путь для сохранения CSV: ").strip()
                has_header = input("Сохранить с заголовком? (y/n): ").strip().lower() == 'y'
                write_csv(path, students, has_header)
                print("Сохранено.")
            elif choice == '3':
                if not students:
                    print("Список студентов пуст.")
                else:
                    for s in students:
                        print(f"ID: {s.id}, Имя: {s.name}, Оценки: {s.grades}, Среднее: {s.average:.2f}")
            elif choice == '4':
                sid = input_int("ID студента: ")
                name = input("ФИО: ").strip()
                grades = input_grades("Оценки (через запятую): ")
                add_student(students, Student(sid, name, grades))
                print("Студент добавлен.")
            elif choice == '5':
                sid = input_int("ID для удаления: ")
                remove_student(students, sid)
                print("Студент удалён.")
            elif choice == '6':
                sid = input_int("ID студента: ")
                grades = input_grades("Новые оценки (через запятую): ")
                update_grades(students, sid, grades)
                print("Оценки обновлены.")
            elif choice == '7':
                stats = group_statistics(students)
                print(f"Всего студентов: {stats['count']}")
                print(f"Общий средний балл: {stats['overall_avg']}")
                if stats['best_student']:
                    print(f"Лучший: {stats['best_student'].name} ({stats['best_student'].average:.2f})")
                    print(f"Худший: {stats['worst_student'].name} ({stats['worst_student'].average:.2f})")
            elif choice == '8':
                n = input_int("ТОП-N: ")
                path = input("Путь для экспорта CSV: ").strip()
                export_top_n_csv(path, students, n)
                print(f"ТОП-{n} экспортирован.")
            elif choice == '9':
                by = input("Сортировка по (avg/name/id): ").strip().lower()
                sorted_students = sort_students(students, by)
                for s in sorted_students:
                    print(f"ID: {s.id}, Имя: {s.name}, Среднее: {s.average:.2f}")
            elif choice == '0':
                print("Выход.")
                break
            else:
                print("Неверный выбор.")
        except StudentManagementError as e:
            print(f"Ошибка: {e}")
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")

if __name__ == "__main__":
    main()