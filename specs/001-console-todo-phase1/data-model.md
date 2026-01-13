# Data Model: Console Todo Application - Phase I

**Date**: 2026-01-13
**Feature**: Console Todo Application
**Branch**: 001-console-todo-phase1

## Overview

This document defines the data model, validation rules, state transitions, and component interfaces for the Phase I console todo application. This model is designed to support future evolution into API-based (Phase II) and AI-agent-controlled (Phase III) architectures.

---

## Task Entity

### Conceptual Model

```python
Task {
    id: int                    # Auto-generated, starts at 1, unique identifier
    title: str                 # Required, 1-200 characters, task name
    description: str           # Optional, defaults to "", detailed description
    priority: str              # Required, one of ["High", "Medium", "Low"]
    tags: List[str]           # Optional, defaults to [], categorical labels
    notes: str                # Optional, 0-1000 characters, additional info
    status: str               # Auto-set to "Pending", can be "Completed"
    created_at: datetime      # Auto-generated timestamp, ISO 8601 format
}
```

### Field Specifications

#### id (Integer)
- **Type**: Positive integer
- **Generation**: Auto-incremented starting from 1
- **Uniqueness**: Guaranteed unique within session
- **Immutable**: Cannot be changed after creation
- **Usage**: Primary identifier for all operations (update, delete, complete)

#### title (String)
- **Type**: String
- **Required**: Yes
- **Constraints**:
  - NOT NULL
  - NOT EMPTY (after stripping whitespace)
  - LENGTH: 1-200 characters
- **Validation**: Performed at model initialization
- **Error Message**: "Task title is required and must be 1-200 characters"

#### description (String)
- **Type**: String
- **Required**: No
- **Default**: Empty string ("")
- **Constraints**: No length limit in Phase I
- **Usage**: Reserved for future use, not displayed in Phase I
- **Note**: Included for forward compatibility with Phase II API

#### priority (String)
- **Type**: String (enum-like)
- **Required**: Yes
- **Valid Values**: "High", "Medium", "Low" (case-insensitive input, stored capitalized)
- **Validation**: Case-insensitive matching, normalized to capitalized form
- **Color Mapping**:
  - "High" → Red (Fore.RED)
  - "Medium" → Yellow (Fore.YELLOW)
  - "Low" → Green (Fore.GREEN)
- **Error Message**: "Priority must be one of: High, Medium, Low"

#### tags (List[String])
- **Type**: List of strings
- **Required**: No
- **Default**: Empty list ([])
- **Constraints**:
  - Each tag matches pattern: `^[a-zA-Z0-9_-]+$`
  - No duplicate tags allowed
  - Tags are case-sensitive
- **Input Format**: Comma-separated string (e.g., "work, urgent, backend")
- **Storage Format**: List of strings (e.g., ["work", "urgent", "backend"])
- **Display**: Cyan color (Fore.CYAN), comma-separated
- **Error Message**: "Tags must contain only letters, numbers, hyphens, and underscores"

#### notes (String)
- **Type**: String
- **Required**: No
- **Default**: Empty string ("")
- **Constraints**: LENGTH <= 1000 characters
- **Display**: Gray/dim color (Style.DIM)
- **Error Message**: "Notes must not exceed 1000 characters"

#### status (String)
- **Type**: String (enum-like)
- **Required**: Yes (auto-set)
- **Valid Values**: "Pending", "Completed"
- **Default**: "Pending" (set at creation)
- **Transitions**: Can only change from "Pending" to "Completed" via mark_complete operation
- **Display**:
  - "Pending" → Standard text
  - "Completed" → Green with checkmark "✅ Completed"
- **Immutable**: Cannot change from "Completed" back to "Pending" in Phase I

#### created_at (Datetime)
- **Type**: datetime object
- **Required**: Yes (auto-set)
- **Generation**: Set to current timestamp at task creation
- **Format**: ISO 8601 (YYYY-MM-DD HH:MM:SS)
- **Immutable**: Cannot be changed after creation
- **Display**: Human-readable format (e.g., "2026-01-13 14:30:00")

---

## Validation Rules

### Title Validation
```python
def validate_title(title: str) -> None:
    if not title or not title.strip():
        raise ValidationError("Task title is required and cannot be empty")
    if len(title) > 200:
        raise ValidationError("Task title must not exceed 200 characters")
```

### Priority Validation
```python
def validate_priority(priority: str) -> str:
    valid_priorities = ["High", "Medium", "Low"]
    normalized = priority.strip().capitalize()
    if normalized not in valid_priorities:
        raise ValidationError(f"Priority must be one of: {', '.join(valid_priorities)}")
    return normalized
```

### Tags Validation
```python
import re

def validate_tags(tags: List[str]) -> List[str]:
    pattern = re.compile(r'^[a-zA-Z0-9_-]+$')
    validated = []
    seen = set()

    for tag in tags:
        tag = tag.strip()
        if not tag:
            continue
        if not pattern.match(tag):
            raise ValidationError(f"Invalid tag '{tag}': must contain only letters, numbers, hyphens, and underscores")
        if tag in seen:
            continue  # Skip duplicates silently
        seen.add(tag)
        validated.append(tag)

    return validated
```

### Notes Validation
```python
def validate_notes(notes: str) -> None:
    if len(notes) > 1000:
        raise ValidationError("Notes must not exceed 1000 characters")
```

### ID Validation
```python
def validate_task_id(task_id: str) -> int:
    try:
        id_int = int(task_id)
        if id_int <= 0:
            raise ValidationError("Task ID must be a positive number")
        return id_int
    except ValueError:
        raise ValidationError("Task ID must be a valid number")
```

---

## State Transitions

### Task Lifecycle

```
┌─────────────┐
│  New Task   │
│  (User      │
│   Input)    │
└──────┬──────┘
       │
       │ create_task()
       ▼
┌─────────────┐
│   Pending   │◄─────────┐
│  (Active)   │          │
└──────┬──────┘          │
       │                 │
       │ mark_complete() │ update_task()
       ▼                 │
┌─────────────┐          │
│  Completed  │──────────┘
│  (Done)     │
└──────┬──────┘
       │
       │ delete_task()
       ▼
┌─────────────┐
│   Removed   │
│ (Deleted)   │
└─────────────┘
```

### State Transition Rules

1. **Creation**: New tasks always start in "Pending" status
2. **Completion**: Tasks can transition from "Pending" to "Completed"
3. **Update**: Completed tasks can be updated (fields change, status remains "Completed")
4. **No Reversion**: Tasks cannot transition from "Completed" back to "Pending" in Phase I
5. **Deletion**: Tasks can be deleted from any state (Pending or Completed)

---

## Component Interfaces

### TaskStorage Interface

**Purpose**: Manage in-memory storage of tasks with CRUD operations

```python
class TaskStorage:
    """In-memory storage for tasks using dictionary with integer keys."""

    def __init__(self):
        """Initialize empty storage with ID counter."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, task: Task) -> int:
        """
        Add a new task to storage.

        Args:
            task: Task object (id will be assigned)

        Returns:
            int: Assigned task ID
        """
        pass

    def get(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by ID.

        Args:
            task_id: Task identifier

        Returns:
            Task object if found, None otherwise
        """
        pass

    def get_all(self) -> List[Task]:
        """
        Retrieve all tasks sorted by ID.

        Returns:
            List of all tasks in storage
        """
        pass

    def update(self, task_id: int, updates: Dict[str, Any]) -> bool:
        """
        Update specific fields of a task.

        Args:
            task_id: Task identifier
            updates: Dictionary of field names and new values

        Returns:
            True if updated, False if task not found
        """
        pass

    def delete(self, task_id: int) -> bool:
        """
        Remove a task from storage.

        Args:
            task_id: Task identifier

        Returns:
            True if deleted, False if task not found
        """
        pass

    def exists(self, task_id: int) -> bool:
        """
        Check if a task exists.

        Args:
            task_id: Task identifier

        Returns:
            True if task exists, False otherwise
        """
        pass
```

### TaskService Interface

**Purpose**: Implement business logic and coordinate between UI and storage

```python
class TaskService:
    """Business logic layer for task operations."""

    def __init__(self, storage: TaskStorage):
        """Initialize service with storage dependency."""
        self.storage = storage

    def create_task(self, title: str, priority: str,
                   tags: str = "", notes: str = "") -> Dict[str, Any]:
        """
        Create a new task with validation.

        Args:
            title: Task title (required)
            priority: Priority level (High/Medium/Low)
            tags: Comma-separated tags (optional)
            notes: Additional notes (optional)

        Returns:
            Dict with 'success' (bool), 'task_id' (int), 'message' (str)

        Raises:
            ValidationError: If input validation fails
        """
        pass

    def update_task(self, task_id: int, field: str, value: str) -> Dict[str, Any]:
        """
        Update a specific field of a task.

        Args:
            task_id: Task identifier
            field: Field name to update (title/priority/tags/notes)
            value: New value for the field

        Returns:
            Dict with 'success' (bool), 'message' (str)

        Raises:
            TaskNotFoundError: If task doesn't exist
            ValidationError: If new value is invalid
        """
        pass

    def delete_task(self, task_id: int) -> Dict[str, Any]:
        """
        Delete a task after confirmation.

        Args:
            task_id: Task identifier

        Returns:
            Dict with 'success' (bool), 'message' (str)

        Raises:
            TaskNotFoundError: If task doesn't exist
        """
        pass

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks for display.

        Returns:
            List of all tasks sorted by ID
        """
        pass

    def mark_complete(self, task_id: int) -> Dict[str, Any]:
        """
        Mark a task as completed.

        Args:
            task_id: Task identifier

        Returns:
            Dict with 'success' (bool), 'message' (str)

        Raises:
            TaskNotFoundError: If task doesn't exist
        """
        pass
```

### ConsoleUI Interface

**Purpose**: Handle user interaction, display, and input collection

```python
class ConsoleUI:
    """Console user interface layer."""

    def __init__(self, service: TaskService):
        """Initialize UI with service dependency."""
        self.service = service

    def display_menu(self) -> None:
        """Display main menu with color-coded options."""
        pass

    def get_menu_choice(self) -> int:
        """
        Get and validate user menu choice.

        Returns:
            int: Menu choice (1-6)

        Raises:
            ValueError: If choice is invalid
        """
        pass

    def display_tasks(self, tasks: List[Task]) -> None:
        """
        Display all tasks with color-coded formatting.

        Args:
            tasks: List of tasks to display
        """
        pass

    def display_success(self, message: str) -> None:
        """Display success message in green."""
        pass

    def display_error(self, message: str) -> None:
        """Display error message in red."""
        pass

    def display_warning(self, message: str) -> None:
        """Display warning message in yellow."""
        pass

    def get_task_input(self) -> Dict[str, str]:
        """
        Collect task input from user.

        Returns:
            Dict with 'title', 'priority', 'tags', 'notes'
        """
        pass

    def get_confirmation(self, prompt: str) -> bool:
        """
        Get yes/no confirmation from user.

        Args:
            prompt: Confirmation question

        Returns:
            True if confirmed, False otherwise
        """
        pass
```

---

## Error Taxonomy

### Custom Exceptions

```python
class ValidationError(Exception):
    """Raised when input validation fails."""
    pass

class TaskNotFoundError(Exception):
    """Raised when task ID doesn't exist."""
    pass
```

### Error Codes and Messages

| Error Code | Exception | User Message Template |
|------------|-----------|----------------------|
| EMPTY_TITLE | ValidationError | "Task title is required and cannot be empty" |
| TITLE_TOO_LONG | ValidationError | "Task title must not exceed 200 characters" |
| INVALID_PRIORITY | ValidationError | "Priority must be one of: High, Medium, Low" |
| INVALID_TAG | ValidationError | "Invalid tag '{tag}': must contain only letters, numbers, hyphens, and underscores" |
| NOTES_TOO_LONG | ValidationError | "Notes must not exceed 1000 characters" |
| INVALID_TASK_ID | ValidationError | "Task ID must be a valid positive number" |
| TASK_NOT_FOUND | TaskNotFoundError | "Task #{task_id} not found" |
| ALREADY_COMPLETED | ValidationError | "Task #{task_id} is already completed" |

---

## Data Consistency Rules

### Atomicity
- All operations are atomic (complete fully or not at all)
- No partial updates allowed
- Validation failures prevent any state changes

### Referential Integrity
- Task IDs are unique and never reused within a session
- Deleted task IDs are not recycled
- All operations verify task existence before modification

### Immutability Constraints
- Task ID cannot be changed after creation
- Created timestamp cannot be modified
- Status can only transition from Pending → Completed (not reversible)

---

## Future Evolution Notes

### Phase II Compatibility
- Data model maps directly to database schema (PostgreSQL)
- All fields have clear SQL types (INT, VARCHAR, TEXT, TIMESTAMP)
- Validation rules can be enforced at database level
- Component interfaces become API endpoints

### Phase III Agent Skills
- Each service method becomes an agent skill
- Operation contracts support structured agent invocations
- Validation rules enable agent decision-making
- Error taxonomy supports agent error handling

---

## Summary

This data model provides:
- ✅ Clear entity definition with all required fields
- ✅ Comprehensive validation rules
- ✅ Well-defined state transitions
- ✅ Clean component interfaces with separation of concerns
- ✅ Structured error taxonomy
- ✅ Data consistency guarantees
- ✅ Forward compatibility with Phase II and Phase III

**Status**: Ready for implementation
