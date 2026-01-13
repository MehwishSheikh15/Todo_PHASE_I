"""
In-memory storage for the Console Todo Application.

This module provides the data layer with dictionary-based storage
for O(1) lookup performance and auto-incrementing ID generation.
"""

from typing import Dict, List, Optional, Any
from models.task import Task


class TaskStorage:
    """
    In-memory storage manager for tasks using dictionary with integer keys.

    Provides CRUD operations with O(1) lookup performance.
    Task IDs are auto-incremented starting from 1.
    """

    def __init__(self):
        """Initialize empty storage with ID counter."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, task: Task) -> int:
        """
        Add a new task to storage.

        The task's ID is automatically assigned using auto-increment.
        Task IDs are never reused, even after deletion.

        Args:
            task: Task object to add (id will be assigned)

        Returns:
            int: The assigned task ID
        """
        task.id = self._next_id
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task.id

    def get(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by ID.

        Args:
            task_id: Task identifier

        Returns:
            Task object if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all(self) -> List[Task]:
        """
        Retrieve all tasks sorted by ID.

        Returns tasks in ascending ID order for consistent display.

        Returns:
            List[Task]: List of all tasks sorted by ID
        """
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def update(self, task_id: int, updates: Dict[str, Any]) -> bool:
        """
        Update specific fields of a task.

        Only the fields specified in the updates dictionary are modified.
        All other fields remain unchanged.

        Args:
            task_id: Task identifier
            updates: Dictionary of field names and new values
                    (e.g., {"title": "New Title", "priority": "High"})

        Returns:
            bool: True if task was updated, False if task not found
        """
        task = self._tasks.get(task_id)
        if not task:
            return False

        # Update only the specified fields
        for field, value in updates.items():
            if hasattr(task, field):
                setattr(task, field, value)

        return True

    def delete(self, task_id: int) -> bool:
        """
        Remove a task from storage.

        The task ID is not reused after deletion.

        Args:
            task_id: Task identifier

        Returns:
            bool: True if task was deleted, False if task not found
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def exists(self, task_id: int) -> bool:
        """
        Check if a task exists in storage.

        Args:
            task_id: Task identifier

        Returns:
            bool: True if task exists, False otherwise
        """
        return task_id in self._tasks

    def count(self) -> int:
        """
        Get the total number of tasks in storage.

        Returns:
            int: Number of tasks currently stored
        """
        return len(self._tasks)
