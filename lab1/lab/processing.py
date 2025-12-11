from typing import List, Optional, Tuple
from .models import Student
from .errors import StudentNotFoundError, DuplicateStudentIDError

def add_student(students: List[Student], student: Student):
    if any(s.id == student.id for s in students):
        raise DuplicateStudentIDError(f"Студент с ID {student.id} уже существует")
    students.append(student)

def remove_student(students: List[Student], student_id: int):
    for i, s in enumerate(students):
        if s.id == student_id:
            students.pop(i)
            return
    raise StudentNotFoundError(f"Студент с ID {student_id} не найден")

def update_grades(students: List[Student], student_id: int, new_grades: List[int]):
    for s in students:
        if s.id == student_id:
            s.grades = new_grades
            return
    raise StudentNotFoundError(f"Студент с ID {student_id} не найден")

def sort_students(students: List[Student], by: str) -> List[Student]:
    if by == 'id':
        return sorted(students, key=lambda s: s.id)
    elif by == 'name':
        return sorted(students, key=lambda s: s.name)
    elif by == 'avg':
        return sorted(students, key=lambda s: (-s.average, s.name))
    else:
        raise ValueError("Недопустимый критерий сортировки")

def group_statistics(students: List[Student]) -> dict:
    if not students:
        return {
            'count': 0,
            'overall_avg': 0.0,
            'best_student': None,
            'worst_student': None
        }
    all_grades = [g for s in students for g in s.grades]
    overall_avg = sum(all_grades) / len(all_grades) if all_grades else 0.0
    best = max(students, key=lambda s: s.average)
    worst = min(students, key=lambda s: s.average)
    return {
        'count': len(students),
        'overall_avg': round(overall_avg, 2),
        'best_student': best,
        'worst_student': worst
    }