# Task Operations Contract

**Date**: 2026-01-13
**Feature**: Console Todo Application - Phase I
**Branch**: 001-console-todo-phase1
**Purpose**: Define operation contracts for future API layer (Phase II)

## Overview

This document defines the input/output contracts for all task operations. These contracts serve as the specification for Phase I implementation and will become REST API endpoints in Phase II. Each operation includes preconditions, postconditions, inputs, outputs, and error conditions.

---

## Operation 1: Add Task

### Contract Specification

```yaml
operation: add_task
description: Create a new task with title, priority, tags, and notes
http_method: POST (Phase II)
endpoint: /api/tasks (Phase II)
```

### Inputs

| Parameter | Type | Required | Constraints | Default |
|-----------|------|----------|-------------|---------|
| title | string | Yes | 1-200 characters, not empty | N/A |
| priority | string | Yes | One of: "High", "Medium", "Low" (case-insensitive) | N/A |
| tags | string | No | Comma-separated, alphanumeric + hyphen/underscore | "" |
| notes | string | No | Max 1000 characters | "" |

### Preconditions

- Title is not null or empty after trimming whitespace
- Title length is between 1 and 200 characters
- Priority is one of the valid enum values (case-insensitive)
- Each tag matches pattern `^[a-zA-Z0-9_-]+$`
- Notes length does not exceed 1000 characters
- Storage is initialized and accessible

### Processing Steps

1. Validate title (not empty, length <= 200)
2. Normalize priority to capitalized form (e.g., "high" → "High")
3. Parse tags from comma-separated string to list
4. Validate each tag against pattern
5. Remove duplicate tags
6. Validate notes length
7. Create Task object with validated inputs
8. Set status to "Pending"
9. Set created_at to current timestamp
10. Assign auto-incremented ID
11. Store task in storage
12. Return success response with task ID

### Postconditions

- New task exists in storage with unique ID
- Task status is "Pending"
- Task created_at is set to current timestamp
- Task ID is greater than all previous task IDs
- Storage state is consistent
- No partial task creation (atomic operation)

### Success Response

```json
{
  "success": true,
  "task_id": 1,
  "message": "Task #1 created successfully"
}
```

### Error Responses

| Error Condition | Error Code | HTTP Status (Phase II) | Message |
|----------------|------------|------------------------|---------|
| Empty title | EMPTY_TITLE | 400 | "Task title is required and cannot be empty" |
| Title too long | TITLE_TOO_LONG | 400 | "Task title must not exceed 200 characters" |
| Invalid priority | INVALID_PRIORITY | 400 | "Priority must be one of: High, Medium, Low" |
| Invalid tag format | INVALID_TAG | 400 | "Invalid tag '{tag}': must contain only letters, numbers, hyphens, and underscores" |
| Notes too long | NOTES_TOO_LONG | 400 | "Notes must not exceed 1000 characters" |

---

## Operation 2: Update Task

### Contract Specification

```yaml
operation: update_task
description: Update a specific field of an existing task
http_method: PATCH (Phase II)
endpoint: /api/tasks/{task_id} (Phase II)
```

### Inputs

| Parameter | Type | Required | Constraints | Default |
|-----------|------|----------|-------------|---------|
| task_id | integer | Yes | Positive integer, must exist | N/A |
| field | string | Yes | One of: "title", "priority", "tags", "notes" | N/A |
| value | string | Yes | Depends on field being updated | N/A |

### Preconditions

- Task ID is a valid positive integer
- Task with given ID exists in storage
- Field name is one of the allowed fields
- New value meets validation rules for the field
- Storage is accessible

### Processing Steps

1. Validate task_id is positive integer
2. Verify task exists in storage
3. Validate field name is allowed
4. Validate new value based on field type:
   - title: not empty, length <= 200
   - priority: one of High/Medium/Low
   - tags: comma-separated, valid pattern
   - notes: length <= 1000
5. Update the specific field
6. Preserve all other fields unchanged
7. Return success response

### Postconditions

- Task exists with updated field value
- All other fields remain unchanged
- Task ID and created_at are immutable
- Storage state is consistent
- No partial updates (atomic operation)

### Success Response

```json
{
  "success": true,
  "message": "Task #5 updated successfully"
}
```

### Error Responses

| Error Condition | Error Code | HTTP Status (Phase II) | Message |
|----------------|------------|------------------------|---------|
| Invalid task ID format | INVALID_TASK_ID | 400 | "Task ID must be a valid positive number" |
| Task not found | TASK_NOT_FOUND | 404 | "Task #{task_id} not found" |
| Invalid field name | INVALID_FIELD | 400 | "Field must be one of: title, priority, tags, notes" |
| Empty title | EMPTY_TITLE | 400 | "Task title is required and cannot be empty" |
| Title too long | TITLE_TOO_LONG | 400 | "Task title must not exceed 200 characters" |
| Invalid priority | INVALID_PRIORITY | 400 | "Priority must be one of: High, Medium, Low" |
| Invalid tag format | INVALID_TAG | 400 | "Invalid tag '{tag}': must contain only letters, numbers, hyphens, and underscores" |
| Notes too long | NOTES_TOO_LONG | 400 | "Notes must not exceed 1000 characters" |

---

## Operation 3: Delete Task

### Contract Specification

```yaml
operation: delete_task
description: Permanently remove a task from storage
http_method: DELETE (Phase II)
endpoint: /api/tasks/{task_id} (Phase II)
```

### Inputs

| Parameter | Type | Required | Constraints | Default |
|-----------|------|----------|-------------|---------|
| task_id | integer | Yes | Positive integer, must exist | N/A |
| confirm | boolean | Yes (UI) | User confirmation required | N/A |

### Preconditions

- Task ID is a valid positive integer
- Task with given ID exists in storage
- User has confirmed deletion (UI layer)
- Storage is accessible

### Processing Steps

1. Validate task_id is positive integer
2. Verify task exists in storage
3. Request user confirmation (UI layer)
4. If confirmed, remove task from storage
5. If not confirmed, cancel operation
6. Return appropriate response

### Postconditions

- Task no longer exists in storage (if confirmed)
- Task ID is not reused for future tasks
- Storage state is consistent
- No partial deletion (atomic operation)

### Success Response

```json
{
  "success": true,
  "message": "Task #7 deleted successfully"
}
```

### Cancellation Response

```json
{
  "success": false,
  "message": "Deletion cancelled"
}
```

### Error Responses

| Error Condition | Error Code | HTTP Status (Phase II) | Message |
|----------------|------------|------------------------|---------|
| Invalid task ID format | INVALID_TASK_ID | 400 | "Task ID must be a valid positive number" |
| Task not found | TASK_NOT_FOUND | 404 | "Task #{task_id} not found" |

---

## Operation 4: View All Tasks

### Contract Specification

```yaml
operation: view_all_tasks
description: Retrieve all tasks for display
http_method: GET (Phase II)
endpoint: /api/tasks (Phase II)
```

### Inputs

| Parameter | Type | Required | Constraints | Default |
|-----------|------|----------|-------------|---------|
| None | N/A | N/A | N/A | N/A |

### Preconditions

- Storage is initialized and accessible

### Processing Steps

1. Retrieve all tasks from storage
2. Sort tasks by ID (ascending)
3. Return list of tasks

### Postconditions

- No state changes (read-only operation)
- Tasks returned in consistent order (by ID)

### Success Response

```json
{
  "success": true,
  "tasks": [
    {
      "id": 1,
      "title": "Complete hackathon",
      "description": "",
      "priority": "High",
      "tags": ["work", "urgent"],
      "notes": "Focus on Phase I",
      "status": "Pending",
      "created_at": "2026-01-13 14:30:00"
    },
    {
      "id": 2,
      "title": "Review documentation",
      "description": "",
      "priority": "Medium",
      "tags": ["docs"],
      "notes": "",
      "status": "Completed",
      "created_at": "2026-01-13 15:00:00"
    }
  ],
  "count": 2
}
```

### Empty Response

```json
{
  "success": true,
  "tasks": [],
  "count": 0,
  "message": "No tasks found"
}
```

### Error Responses

| Error Condition | Error Code | HTTP Status (Phase II) | Message |
|----------------|------------|------------------------|---------|
| Storage unavailable | STORAGE_ERROR | 500 | "Unable to retrieve tasks" |

---

## Operation 5: Mark Task Complete

### Contract Specification

```yaml
operation: mark_complete
description: Change task status from Pending to Completed
http_method: PATCH (Phase II)
endpoint: /api/tasks/{task_id}/complete (Phase II)
```

### Inputs

| Parameter | Type | Required | Constraints | Default |
|-----------|------|----------|-------------|---------|
| task_id | integer | Yes | Positive integer, must exist | N/A |

### Preconditions

- Task ID is a valid positive integer
- Task with given ID exists in storage
- Storage is accessible

### Processing Steps

1. Validate task_id is positive integer
2. Verify task exists in storage
3. Check current status
4. If already completed, return info message
5. If pending, update status to "Completed"
6. Return success response

### Postconditions

- Task status is "Completed"
- All other fields remain unchanged
- Storage state is consistent
- Status transition is irreversible (Phase I)

### Success Response

```json
{
  "success": true,
  "message": "Task #3 marked as completed"
}
```

### Already Completed Response

```json
{
  "success": true,
  "message": "Task #3 is already completed"
}
```

### Error Responses

| Error Condition | Error Code | HTTP Status (Phase II) | Message |
|----------------|------------|------------------------|---------|
| Invalid task ID format | INVALID_TASK_ID | 400 | "Task ID must be a valid positive number" |
| Task not found | TASK_NOT_FOUND | 404 | "Task #{task_id} not found" |

---

## Cross-Cutting Concerns

### Idempotency

- **add_task**: Not idempotent (creates new task each time)
- **update_task**: Idempotent (same update produces same result)
- **delete_task**: Idempotent (deleting non-existent task returns error consistently)
- **view_all_tasks**: Idempotent (read-only, no state changes)
- **mark_complete**: Idempotent (marking completed task returns info message)

### Atomicity

All operations are atomic:
- Either complete fully or fail completely
- No partial state changes
- Validation failures prevent any modifications
- Storage consistency maintained

### Error Handling

All operations follow consistent error handling:
1. Validate inputs before any state changes
2. Return structured error responses
3. Include actionable error messages
4. Never crash or throw unhandled exceptions
5. Maintain storage consistency on errors

### Response Format

All operations return consistent response structure:
```json
{
  "success": boolean,
  "message": string,
  "data": object (optional)
}
```

---

## Phase II API Mapping

### REST Endpoints

| Operation | HTTP Method | Endpoint | Request Body |
|-----------|-------------|----------|--------------|
| add_task | POST | /api/tasks | {title, priority, tags, notes} |
| update_task | PATCH | /api/tasks/{id} | {field, value} |
| delete_task | DELETE | /api/tasks/{id} | None |
| view_all_tasks | GET | /api/tasks | None |
| mark_complete | PATCH | /api/tasks/{id}/complete | None |

### Authentication (Phase II)

- All endpoints require authentication
- Use JWT tokens or session-based auth
- Rate limiting: 100 requests per minute per user

### Versioning (Phase II)

- API version in URL: /api/v1/tasks
- Support backward compatibility for one major version

---

## Phase III Agent Skill Mapping

### Agent Skills

| Operation | Agent Skill | Invocation Pattern |
|-----------|-------------|-------------------|
| add_task | add_task_skill | skill.invoke({title, priority, tags, notes}) |
| update_task | update_task_skill | skill.invoke({task_id, field, value}) |
| delete_task | delete_task_skill | skill.invoke({task_id}) |
| view_all_tasks | view_tasks_skill | skill.invoke({}) |
| mark_complete | complete_task_skill | skill.invoke({task_id}) |

### Agent Decision-Making

Agents can use these contracts to:
- Understand operation requirements
- Validate inputs before invocation
- Handle errors gracefully
- Chain operations for complex workflows

---

## Summary

This contract specification provides:
- ✅ Clear input/output definitions for all operations
- ✅ Comprehensive preconditions and postconditions
- ✅ Structured error taxonomy
- ✅ Consistent response formats
- ✅ Idempotency and atomicity guarantees
- ✅ Forward compatibility with Phase II API
- ✅ Agent skill mapping for Phase III

**Status**: Ready for implementation and future API development
