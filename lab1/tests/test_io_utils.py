from lab.io_utils import read_csv, write_csv, export_top_n_csv
from lab.models import Student
import csv

def test_read_csv_with_header(temp_csv, sample_students):
    # Запишем вручную
    with open(temp_csv, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['id', 'name', 'grade1', 'grade2', 'grade3'])
        writer.writerow([1, 'Иванов Иван', 78, 85, 90])
        writer.writerow([2, 'Петров Петр', 65, 70, 0])

    students = read_csv(str(temp_csv), has_header=True)
    assert len(students) == 2
    assert students[0].name == "Иванов Иван"
    assert students[0].grades == [78, 85, 90]

def test_read_csv_without_header(temp_csv):
    with open(temp_csv, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([3, 'Сидорова Анна', 92, 88, 95])

    students = read_csv(str(temp_csv), has_header=False)
    assert len(students) == 1
    assert students[0].id == 3

def test_write_csv_roundtrip(temp_csv, sample_students):
    write_csv(str(temp_csv), sample_students, has_header=True)
    reloaded = read_csv(str(temp_csv), has_header=True)
    assert len(reloaded) == len(sample_students)
    for orig, new in zip(sample_students, reloaded):
        assert orig.id == new.id
        assert orig.name == new.name
        assert orig.grades == new.grades

def test_export_top_n(temp_csv, sample_students):
    export_top_n_csv(str(temp_csv), sample_students, n=2)
    with open(temp_csv, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    assert len(lines) == 3  # header + 2 студента
    assert 'Олег Иванов' in lines[1] or 'Олег Иванов' in lines[2]