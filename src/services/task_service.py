"""
Task service layer for the Console Todo Application.

This module implements business logic for task operations,
coordinating between the UI and storage layers.
"""

from typing import Dict, Any, List
from services.storage import TaskStorage
from models.task import Task
from models.exceptions import ValidationError, TaskNotFoundError


class TaskService:
    """
    Business logic layer for task operations.

    Provides high-level operations for task management with
    validation, error handling, and coordination between layers.
    """

    def __init__(self, storage: TaskStorage):
        """
        Initialize the task service with storage dependency.

        Args:
            storage: TaskStorage instance for data persistence
        """
        self.storage = storage

    def create_task(
        self,
        title: str,
        priority: str,
        tags: str = "",
        notes: str = ""
    ) -> Dict[str, Any]:
        """
        Create a new task with validation.

        Validates all inputs, creates a Task object, and stores it.
        Returns a result dictionary with success status and message.

        Args:
            title: Task title (required, 1-200 characters)
            priority: Priority level (High/Medium/Low, case-insensitive)
            tags: Comma-separated tags (optional)
            notes: Additional notes (optional, max 1000 characters)

        Returns:
            Dict with keys:
            - success (bool): True if task created successfully
            - task_id (int): ID of created task (if successful)
            - message (str): Success or error message

        Raises:
            ValidationError: If input validation fails
        """
        try:
            # Create task with validation (Task constructor validates all fields)
            task = Task(
                title=title,
                priority=priority,
                tags=tags,
                notes=notes
            )

            # Add to storage
            task_id = self.storage.add(task)

            return {
                "success": True,
                "task_id": task_id,
                "message": f"Task #{task_id} created successfully"
            }

        except ValidationError as e:
            # Re-raise validation errors to be handled by UI layer
            raise

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks for display.

        Returns tasks sorted by ID in ascending order.

        Returns:
            List[Task]: List of all tasks sorted by ID
        """
        return self.storage.get_all()

    def update_task(self, task_id: int, field: str, value: str) -> Dict[str, Any]:
        """
        Update a specific field of a task.

        Validates the task exists and the new value is valid for the field.

        Args:
            task_id: Task identifier
            field: Field name to update (title/priority/tags/notes)
            value: New value for the field

        Returns:
            Dict with keys:
            - success (bool): True if task updated successfully
            - message (str): Success or error message

        Raises:
            TaskNotFoundError: If task doesn't exist
            ValidationError: If new value is invalid
        """
        # Check if task exists
        task = self.storage.get(task_id)
        if not task:
            raise TaskNotFoundError(f"Task #{task_id} not found")

        # Validate and update based on field type
        if field == "title":
            # Create temporary task to validate title
            temp_task = Task(title=value, priority=task.priority)
            self.storage.update(task_id, {"title": value})

        elif field == "priority":
            # Create temporary task to validate priority
            temp_task = Task(title=task.title, priority=value)
            self.storage.update(task_id, {"priority": temp_task.priority})

        elif field == "tags":
            # Create temporary task to validate tags
            temp_task = Task(title=task.title, priority=task.priority, tags=value)
            self.storage.update(task_id, {"tags": temp_task.tags})

        elif field == "notes":
            # Create temporary task to validate notes
            temp_task = Task(title=task.title, priority=task.priority, notes=value)
            self.storage.update(task_id, {"notes": value})

        else:
            raise ValidationError(f"Invalid field: {field}")

        return {
            "success": True,
            "message": f"Task #{task_id} updated successfully"
        }

    def delete_task(self, task_id: int) -> Dict[str, Any]:
        """
        Delete a task.

        Args:
            task_id: Task identifier

        Returns:
            Dict with keys:
            - success (bool): True if task deleted successfully
            - message (str): Success or error message

        Raises:
            TaskNotFoundError: If task doesn't exist
        """
        if not self.storage.exists(task_id):
            raise TaskNotFoundError(f"Task #{task_id} not found")

        self.storage.delete(task_id)

        return {
            "success": True,
            "message": f"Task #{task_id} deleted successfully"
        }

    def mark_complete(self, task_id: int) -> Dict[str, Any]:
        """
        Mark a task as completed.

        Changes task status from "Pending" to "Completed".
        Idempotent - returns info message if already completed.

        Args:
            task_id: Task identifier

        Returns:
            Dict with keys:
            - success (bool): True if operation successful
            - message (str): Success or info message

        Raises:
            TaskNotFoundError: If task doesn't exist
        """
        task = self.storage.get(task_id)
        if not task:
            raise TaskNotFoundError(f"Task #{task_id} not found")

        # Check if already completed (idempotency)
        if task.status == "Completed":
            return {
                "success": True,
                "message": f"Task #{task_id} is already completed"
            }

        # Update status to Completed
        self.storage.update(task_id, {"status": "Completed"})

        return {
            "success": True,
            "message": f"Task #{task_id} marked as completed"
        }
