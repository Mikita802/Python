from typing import List, Optional

class Student:
    def __init__(self, student_id: int, name: str, grades: List[int]):
        if not isinstance(student_id, int) or student_id <= 0:
            raise ValueError("ID должен быть положительным целым числом")
        if not name or not isinstance(name, str):
            raise ValueError("Имя не может быть пустым")
        for g in grades:
            if not (0 <= g <= 100):
                raise ValueError("Оценки должны быть от 0 до 100")
        self.id = student_id
        self.name = name
        self.grades = grades

    @property
    def average(self) -> float:
        return sum(self.grades) / len(self.grades) if self.grades else 0.0

    def __repr__(self):
        return f"Student(id={self.id}, name='{self.name}', grades={self.grades})"