"""
Custom exception classes for the Console Todo Application.

This module defines application-specific exceptions used throughout
the system for validation errors and business logic failures.
"""


class ValidationError(Exception):
    """
    Raised when input validation fails.

    Used for:
    - Empty or invalid task titles
    - Invalid priority values
    - Invalid tag formats
    - Notes exceeding length limits
    - Invalid task IDs
    """
    pass


class TaskNotFoundError(Exception):
    """
    Raised when a task ID doesn't exist in storage.

    Used for:
    - Update operations on non-existent tasks
    - Delete operations on non-existent tasks
    - Mark complete operations on non-existent tasks
    """
    pass
