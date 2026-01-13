"""
Task model for the Console Todo Application.

This module defines the Task entity with comprehensive validation
for all fields according to the specification.
"""

import re
from datetime import datetime
from typing import List, Optional
from .exceptions import ValidationError


class Task:
    """
    Represents a single todo task with metadata.

    Attributes:
        id (int): Unique identifier (auto-generated)
        title (str): Task name (1-200 characters, required)
        description (str): Detailed description (optional)
        priority (str): Importance level - "High", "Medium", or "Low"
        tags (List[str]): Categorical labels for organization
        notes (str): Additional free-text information (max 1000 chars)
        status (str): Completion state - "Pending" or "Completed"
        created_at (datetime): Timestamp when task was created
    """

    def __init__(
        self,
        title: str,
        priority: str,
        tags: str = "",
        notes: str = "",
        description: str = ""
    ):
        """
        Initialize a new Task with validation.

        Args:
            title: Task title (required, 1-200 characters)
            priority: Priority level (High/Medium/Low, case-insensitive)
            tags: Comma-separated tags (optional)
            notes: Additional notes (optional, max 1000 characters)
            description: Detailed description (optional, reserved for future use)

        Raises:
            ValidationError: If any field fails validation
        """
        # Validate and set fields
        self.id: Optional[int] = None  # Set by storage when added
        self.title = self._validate_title(title)
        self.description = description  # No validation in Phase I
        self.priority = self._validate_priority(priority)
        self.tags = self._validate_tags(tags)
        self.notes = self._validate_notes(notes)
        self.status = "Pending"  # Always starts as Pending
        self.created_at = datetime.now()

    def _validate_title(self, title: str) -> str:
        """
        Validate task title.

        Rules:
        - Must not be empty after stripping whitespace
        - Must not exceed 200 characters

        Args:
            title: The title to validate

        Returns:
            str: The validated title

        Raises:
            ValidationError: If title is empty or too long
        """
        if not title or not title.strip():
            raise ValidationError("Task title is required and cannot be empty")

        if len(title) > 200:
            raise ValidationError("Task title must not exceed 200 characters")

        return title

    def _validate_priority(self, priority: str) -> str:
        """
        Validate and normalize priority value.

        Rules:
        - Must be one of: High, Medium, Low (case-insensitive)
        - Normalized to capitalized form (e.g., "high" -> "High")

        Args:
            priority: The priority to validate

        Returns:
            str: The normalized priority ("High", "Medium", or "Low")

        Raises:
            ValidationError: If priority is not a valid value
        """
        valid_priorities = ["High", "Medium", "Low"]
        normalized = priority.strip().capitalize()

        if normalized not in valid_priorities:
            raise ValidationError(
                f"Priority must be one of: {', '.join(valid_priorities)}"
            )

        return normalized

    def _validate_tags(self, tags: str) -> List[str]:
        """
        Validate and parse tags from comma-separated string.

        Rules:
        - Each tag must match pattern: ^[a-zA-Z0-9_-]+$
        - Duplicate tags are silently removed
        - Empty tags are ignored
        - Tags are case-sensitive

        Args:
            tags: Comma-separated tag string

        Returns:
            List[str]: List of validated, unique tags

        Raises:
            ValidationError: If any tag contains invalid characters
        """
        if not tags or not tags.strip():
            return []

        pattern = re.compile(r'^[a-zA-Z0-9_-]+$')
        validated = []
        seen = set()

        # Split by comma and process each tag
        for tag in tags.split(','):
            tag = tag.strip()

            # Skip empty tags
            if not tag:
                continue

            # Validate tag format
            if not pattern.match(tag):
                raise ValidationError(
                    f"Invalid tag '{tag}': must contain only letters, "
                    f"numbers, hyphens, and underscores"
                )

            # Skip duplicates
            if tag in seen:
                continue

            seen.add(tag)
            validated.append(tag)

        return validated

    def _validate_notes(self, notes: str) -> str:
        """
        Validate notes field.

        Rules:
        - Must not exceed 1000 characters

        Args:
            notes: The notes to validate

        Returns:
            str: The validated notes

        Raises:
            ValidationError: If notes exceed length limit
        """
        if len(notes) > 1000:
            raise ValidationError("Notes must not exceed 1000 characters")

        return notes

    @staticmethod
    def validate_task_id(task_id_str: str) -> int:
        """
        Validate and convert task ID string to integer.

        Rules:
        - Must be a valid integer
        - Must be positive (> 0)

        Args:
            task_id_str: The task ID as a string

        Returns:
            int: The validated task ID

        Raises:
            ValidationError: If task ID is invalid or not positive
        """
        try:
            task_id = int(task_id_str)
            if task_id <= 0:
                raise ValidationError("Task ID must be a positive number")
            return task_id
        except ValueError:
            raise ValidationError("Task ID must be a valid number")

    def __repr__(self) -> str:
        """String representation for debugging."""
        return (
            f"Task(id={self.id}, title='{self.title}', "
            f"priority={self.priority}, status={self.status})"
        )
