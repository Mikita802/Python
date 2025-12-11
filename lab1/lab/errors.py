class StudentManagementError(Exception):
    """Базовое исключение для системы управления студентами."""
    pass

class StudentNotFoundError(StudentManagementError):
    pass

class DuplicateStudentIDError(StudentManagementError):
    pass

class InvalidDataError(StudentManagementError):
    pass

class FileOperationError(StudentManagementError):
    pass