from lab.models import Student

def test_student_average():
    s = Student(1, "Иван", [80, 90, 100])
    assert s.average == 90.0

def test_empty_grades():
    s = Student(2, "Петр", [])
    assert s.average == 0.0

def test_invalid_grade():
    try:
        Student(3, "Анна", [101])
        assert False, "Должно было быть исключение"
    except ValueError:
        pass