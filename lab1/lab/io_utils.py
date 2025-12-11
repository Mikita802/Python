import csv
from typing import List, Optional
from pathlib import Path
from .models import Student
from .errors import InvalidDataError, FileOperationError

def read_csv(file_path: str, has_header: bool = True) -> List[Student]:
    students = []
    try:
        with open(file_path, mode='r', encoding='utf-8', newline='') as f:
            reader = csv.reader(f)
            rows = list(reader)
            if not rows:
                return []
            start_row = 1 if has_header else 0
            for i, row in enumerate(rows[start_row:], start=start_row):
                if not row or not row[0].strip():
                    continue
                try:
                    student_id = int(row[0])
                    name = row[1]
                    grades = []
                    for cell in row[2:]:
                        cell = cell.strip()
                        if cell == '':
                            continue
                        grade = int(cell)
                        if not (0 <= grade <= 100):
                            raise InvalidDataError(f"Неверная оценка: {grade}")
                        grades.append(grade)
                    students.append(Student(student_id, name, grades))
                except (ValueError, IndexError) as e:
                    raise InvalidDataError(f"Ошибка в строке {i+1}: {e}")
    except FileNotFoundError:
        raise FileOperationError(f"Файл не найден: {file_path}")
    except PermissionError:
        raise FileOperationError(f"Нет прав на чтение файла: {file_path}")
    return students

def write_csv(file_path: str, students: List[Student], has_header: bool = True):
    if not students:
        max_grades = 0
    else:
        max_grades = max(len(s.grades) for s in students)
    try:
        with open(file_path, mode='w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            if has_header:
                header = ['id', 'name'] + [f'grade{i+1}' for i in range(max_grades)]
                writer.writerow(header)
            for s in students:
                row = [s.id, s.name] + s.grades + [''] * (max_grades - len(s.grades))
                writer.writerow(row)
    except (OSError, PermissionError) as e:
        raise FileOperationError(f"Ошибка записи файла: {e}")

def export_top_n_csv(file_path: str, students: List[Student], n: int):
    top_students = sorted(students, key=lambda s: (-s.average, s.name))[:n]
    try:
        with open(file_path, mode='w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['id', 'name', 'average', 'grades'])
            for s in top_students:
                grades_str = ' '.join(map(str, s.grades))
                writer.writerow([s.id, s.name, round(s.average, 2), grades_str])
    except (OSError, PermissionError) as e:
        raise FileOperationError(f"Ошибка экспорта ТОП-N: {e}")