from lab.models import Student
from lab.processing import (
    add_student, remove_student, update_grades,
    sort_students, group_statistics
)
from lab.errors import DuplicateStudentIDError, StudentNotFoundError

def test_add_student(sample_students):
    new = Student(6, "Новый", [100])
    add_student(sample_students, new)
    assert len(sample_students) == 6
    assert sample_students[-1].id == 6

def test_add_duplicate(sample_students):
    dup = Student(1, "Дубль", [50])
    try:
        add_student(sample_students, dup)
        assert False
    except DuplicateStudentIDError:
        pass

def test_remove_student(sample_students):
    remove_student(sample_students, 2)
    ids = [s.id for s in sample_students]
    assert 2 not in ids
    assert len(sample_students) == 4

def test_remove_not_found():
    try:
        remove_student([], 999)
        assert False
    except StudentNotFoundError:
        pass

def test_update_grades(sample_students):
    update_grades(sample_students, 1, [100, 100])
    s = next(s for s in sample_students if s.id == 1)
    assert s.grades == [100, 100]
    assert s.average == 100.0

def test_sort_by_avg(sample_students):
    sorted_list = sort_students(sample_students, 'avg')
    avgs = [s.average for s in sorted_list]
    assert avgs == sorted(avgs, reverse=True)

def test_sort_by_name(sample_students):
    sorted_list = sort_students(sample_students, 'name')
    names = [s.name for s in sorted_list]
    assert names == sorted(names)

def test_sort_by_id(sample_students):
    sorted_list = sort_students(sample_students, 'id')
    ids = [s.id for s in sorted_list]
    assert ids == sorted(ids)

def test_group_statistics(sample_students):
    stats = group_statistics(sample_students)
    assert stats['count'] == 5
    assert stats['overall_avg'] == 76.38  # (78+85+90+65+70+0+92+88+95+100+90+80)/12
    assert stats['best_student'].name == "Олег Иванов"  # avg=95
    assert stats['worst_student'].name == "Петров Петр"  # avg=45