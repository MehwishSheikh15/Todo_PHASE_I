# Quickstart Guide: Console Todo Application - Phase I

**Date**: 2026-01-13
**Feature**: Console Todo Application
**Branch**: 001-console-todo-phase1
**Target Audience**: End users and developers

## Overview

This guide provides step-by-step instructions for installing, running, and using the Phase I Console Todo Application. The application is a Python-based, in-memory task management system with color-coded console interface.

---

## Prerequisites

### System Requirements

- **Operating System**: Windows, macOS, or Linux
- **Python Version**: Python 3.9 or higher
- **Terminal**: Any terminal with ANSI color support (most modern terminals)
- **Memory**: Minimal (< 50MB)
- **Storage**: < 10MB for application code

### Check Python Version

```bash
python --version
# or
python3 --version
```

Expected output: `Python 3.9.x` or higher

---

## Installation

### Step 1: Clone or Download the Repository

```bash
# If using git
git clone <repository-url>
cd Todo_App

# Or download and extract the ZIP file
```

### Step 2: Install Dependencies

```bash
# Install colorama for cross-platform color support
pip install colorama

# Or use requirements.txt (when available)
pip install -r requirements.txt
```

### Step 3: Verify Installation

```bash
# Check that colorama is installed
python -c "import colorama; print('Colorama installed successfully')"
```

---

## Running the Application

### Start the Application

```bash
# From the repository root directory
python src/main.py
```

### Expected Output

You should see a color-coded main menu:

```
╔════════════════════════════════════════╗
║     Console Todo Application - v1.0    ║
╚════════════════════════════════════════╝

Main Menu:
  1. Add Task
  2. Update Task
  3. Delete Task
  4. View All Tasks
  5. Mark Task as Complete
  6. Exit

Enter your choice (1-6):
```

---

## Basic Usage

### Creating Your First Task

1. **Select "Add Task"** from the main menu (enter `1`)

2. **Enter task details** when prompted:
   ```
   Enter task title: Complete hackathon project
   Enter priority (High/Medium/Low): High
   Enter tags (comma-separated, optional): work, urgent
   Enter notes (optional): Focus on Phase I implementation
   ```

3. **Confirmation**: You'll see a success message:
   ```
   ✅ Task #1 created successfully
   ```

4. **Return to menu**: The application automatically returns to the main menu

### Viewing All Tasks

1. **Select "View All Tasks"** from the main menu (enter `4`)

2. **Task List Display**:
   ```
   ════════════════════════════════════════
   All Tasks (1 total)
   ════════════════════════════════════════

   Task #1
   Title: Complete hackathon project
   Priority: High (displayed in RED)
   Status: Pending
   Tags: work, urgent (displayed in CYAN)
   Notes: Focus on Phase I implementation (displayed in GRAY)
   Created: 2026-01-13 14:30:00
   ────────────────────────────────────────
   ```

### Updating a Task

1. **Select "Update Task"** from the main menu (enter `2`)

2. **Enter task ID**: `1`

3. **Select field to update**:
   ```
   Which field do you want to update?
     1. Title
     2. Priority
     3. Tags
     4. Notes
   Enter choice (1-4): 2
   ```

4. **Enter new value**: `Medium`

5. **Confirmation**:
   ```
   ✅ Task #1 updated successfully
   ```

### Marking a Task Complete

1. **Select "Mark Task as Complete"** from the main menu (enter `5`)

2. **Enter task ID**: `1`

3. **Confirmation**:
   ```
   ✅ Task #1 marked as completed
   ```

4. **View updated status**: The task now shows "✅ Completed" in green

### Deleting a Task

1. **Select "Delete Task"** from the main menu (enter `3`)

2. **Enter task ID**: `1`

3. **Confirm deletion**:
   ```
   Are you sure you want to delete Task #1? (yes/no): yes
   ```

4. **Confirmation**:
   ```
   ✅ Task #1 deleted successfully
   ```

### Exiting the Application

1. **Select "Exit"** from the main menu (enter `6`)

2. **Goodbye message**:
   ```
   Thank you for using Console Todo Application!
   ```

---

## Feature Guide

### Priority Levels

The application supports three priority levels with color coding:

| Priority | Color | Use Case |
|----------|-------|----------|
| **High** | 🔴 Red | Urgent tasks requiring immediate attention |
| **Medium** | 🟡 Yellow | Important tasks with moderate urgency |
| **Low** | 🟢 Green | Tasks that can be done when time permits |

**Input**: Case-insensitive (accepts "high", "High", "HIGH")

### Tags

Tags help organize and categorize tasks:

- **Format**: Comma-separated list (e.g., "work, urgent, backend")
- **Rules**:
  - Alphanumeric characters only
  - Hyphens and underscores allowed
  - No special characters (@, #, !, etc.)
  - Duplicates automatically removed
- **Display**: Cyan color for easy identification
- **Optional**: Leave blank if not needed

**Examples**:
- Valid: `work, urgent, phase-1, backend_dev`
- Invalid: `@work, #urgent, task!`

### Notes

Additional information about tasks:

- **Length**: Up to 1000 characters
- **Display**: Gray/dim color to distinguish from main content
- **Optional**: Leave blank if not needed
- **Use Cases**:
  - Detailed descriptions
  - Context or background information
  - Links or references
  - Implementation notes

### Task Status

Tasks have two possible statuses:

1. **Pending**: Active tasks (default for new tasks)
2. **Completed**: Finished tasks (marked with ✅)

**Note**: In Phase I, completed tasks cannot be reverted to pending status.

---

## Common Workflows

### Daily Task Management

```
1. Start application
2. View all tasks (option 4) to see what's pending
3. Add new tasks as needed (option 1)
4. Mark completed tasks (option 5)
5. Update priorities as situations change (option 2)
6. Exit when done (option 6)
```

### Project Planning

```
1. Add all project tasks with High priority
2. Add tags for categorization (e.g., "frontend", "backend", "testing")
3. Add notes with implementation details
4. View all tasks to see the full project scope
5. Update priorities as you progress
6. Mark tasks complete as you finish them
```

### Quick Task Capture

```
1. Start application
2. Add task with minimal info (title + priority)
3. Exit immediately
4. Return later to add tags/notes via Update
```

---

## Troubleshooting

### Colors Not Displaying

**Problem**: Colors appear as strange characters or don't show at all

**Solution**:
1. Verify colorama is installed: `pip install colorama`
2. Try a different terminal (Windows: PowerShell, macOS/Linux: Terminal)
3. Update your terminal to support ANSI colors

### "Module not found" Error

**Problem**: `ModuleNotFoundError: No module named 'colorama'`

**Solution**:
```bash
pip install colorama
# or
pip3 install colorama
```

### Invalid Input Errors

**Problem**: Getting validation errors when entering data

**Common Issues**:
- **Empty title**: Title cannot be blank
- **Invalid priority**: Must be exactly "High", "Medium", or "Low"
- **Invalid tags**: Remove special characters (@, #, !, etc.)
- **Notes too long**: Reduce to under 1000 characters

### Task Not Found

**Problem**: "Task #X not found" error

**Solution**:
1. View all tasks (option 4) to see valid task IDs
2. Verify you're entering the correct ID number
3. Remember: Deleted tasks cannot be recovered

### Application Won't Start

**Problem**: Python errors when running `python src/main.py`

**Solution**:
1. Verify you're in the correct directory (repository root)
2. Check Python version: `python --version` (must be 3.9+)
3. Verify file structure exists: `ls src/main.py`
4. Check for syntax errors in the code

---

## Tips and Best Practices

### Effective Task Management

1. **Use descriptive titles**: "Complete user authentication" vs. "Do auth"
2. **Set realistic priorities**: Not everything can be High priority
3. **Use tags consistently**: Establish a tagging system and stick to it
4. **Add context in notes**: Future you will thank present you
5. **Review regularly**: Start each session by viewing all tasks

### Tag Organization

Suggested tag categories:
- **Type**: `feature`, `bug`, `refactor`, `docs`
- **Area**: `frontend`, `backend`, `database`, `api`
- **Status**: `blocked`, `in-progress`, `review`
- **Project**: `phase-1`, `phase-2`, `hackathon`

### Priority Guidelines

- **High**: Due today, blocking others, critical bugs
- **Medium**: Due this week, important features, non-critical bugs
- **Low**: Nice-to-have, future improvements, documentation

---

## Limitations (Phase I)

### Known Limitations

1. **No Persistence**: All data is lost when you exit the application
   - **Workaround**: Keep sessions short, complete tasks before exiting
   - **Future**: Phase II will add database persistence

2. **No Search/Filter**: Must view all tasks to find specific ones
   - **Workaround**: Use descriptive titles and consistent tags
   - **Future**: Phase II will add search functionality

3. **No Undo**: Deleted tasks cannot be recovered
   - **Workaround**: Confirm carefully before deleting
   - **Future**: Phase II may add operation history

4. **Single User**: No multi-user support or collaboration
   - **Workaround**: Use separate instances for different users
   - **Future**: Phase II will add user accounts

5. **No Status Reversion**: Completed tasks cannot be marked as pending
   - **Workaround**: Delete and recreate if needed
   - **Future**: Phase III may add flexible status transitions

---

## What's Next?

### Phase II (Future)

- RESTful API for programmatic access
- Database persistence (PostgreSQL)
- Multi-user support with authentication
- Search and filter capabilities
- Web interface

### Phase III (Future)

- AI agent control and automation
- Natural language task creation
- Smart task suggestions
- Multi-agent orchestration

### Phase IV (Future)

- Cloud-native deployment (Kubernetes)
- Distributed task processing
- Real-time collaboration
- Mobile applications

---

## Getting Help

### Documentation

- **Specification**: `specs/001-console-todo-phase1/spec.md`
- **Implementation Plan**: `specs/001-console-todo-phase1/plan.md`
- **Data Model**: `specs/001-console-todo-phase1/data-model.md`
- **API Contracts**: `specs/001-console-todo-phase1/contracts/task-operations.md`

### Support

- **Issues**: Report bugs or request features via GitHub issues
- **Questions**: Check the specification documents first
- **Contributing**: Follow the Spec-Driven Development process

---

## Quick Reference

### Menu Options

| Option | Action | Shortcut |
|--------|--------|----------|
| 1 | Add Task | Create new task |
| 2 | Update Task | Modify existing task |
| 3 | Delete Task | Remove task permanently |
| 4 | View All Tasks | Display all tasks |
| 5 | Mark Complete | Change status to completed |
| 6 | Exit | Close application |

### Color Legend

| Color | Meaning |
|-------|---------|
| 🔵 Blue | Menu headers, titles |
| 🟢 Green | Success messages, Low priority, Completed status |
| 🟡 Yellow | Warnings, Medium priority |
| 🔴 Red | Errors, High priority |
| 🔷 Cyan | Tags |
| ⚪ Gray | Notes, secondary info |

### Keyboard Shortcuts

- **Enter**: Confirm input
- **Ctrl+C**: Emergency exit (may lose data)

---

**Version**: 1.0.0 (Phase I)
**Last Updated**: 2026-01-13
**Status**: Ready for use after implementation
