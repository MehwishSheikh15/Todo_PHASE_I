# Console Todo Application - Phase I

A Python-based console todo application with in-memory storage, featuring color-coded task management with priorities, tags, and notes.

## Features

- **Add Tasks**: Create tasks with title, priority (High/Medium/Low), tags, and notes
- **View Tasks**: Display all tasks with color-coded priorities and formatted metadata
- **Update Tasks**: Modify any field of existing tasks
- **Mark Complete**: Track task completion with status indicators
- **Delete Tasks**: Remove tasks with confirmation prompt
- **Color-Coded UI**: Visual feedback with consistent color theme

## Requirements

- Python 3.9 or higher
- colorama library (for cross-platform color support)

## Installation

1. Clone or download this repository
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python src/main.py
```

### Main Menu Options

1. **Add Task** - Create a new task with all metadata
2. **Update Task** - Modify an existing task's fields
3. **Delete Task** - Remove a task (with confirmation)
4. **View All Tasks** - Display all tasks with color coding
5. **Mark Task as Complete** - Change task status to completed
6. **Exit** - Close the application

### Color Coding

- **Blue**: Menu headers and titles
- **Green**: Success messages and Low priority tasks
- **Yellow**: Warnings and Medium priority tasks
- **Red**: Error messages and High priority tasks
- **Cyan**: Tags
- **Gray**: Notes and secondary information

## Task Fields

- **Title**: Required, 1-200 characters
- **Priority**: Required, one of High/Medium/Low (case-insensitive)
- **Tags**: Optional, comma-separated alphanumeric labels (e.g., "work, urgent")
- **Notes**: Optional, up to 1000 characters
- **Status**: Automatically set to "Pending", can be marked "Completed"
- **Created**: Automatically recorded timestamp

## Examples

### Creating a Task

```
Enter task title: Complete hackathon project
Enter priority (High/Medium/Low): High
Enter tags (comma-separated, optional): work, urgent
Enter notes (optional): Focus on Phase I implementation
```

### Viewing Tasks

```
Task #1
Title: Complete hackathon project
Priority: High (displayed in RED)
Status: Pending
Tags: work, urgent (displayed in CYAN)
Notes: Focus on Phase I implementation (displayed in GRAY)
Created: 2026-01-13 14:30:00
```

## Important Notes

- **In-Memory Storage**: All data is stored in memory only. Tasks are lost when the application exits.
- **Single Session**: Designed for single-user, single-session usage.
- **No Persistence**: Phase I does not include file or database storage.

## Phase Roadmap

- **Phase I** (Current): Console application with in-memory storage
- **Phase II** (Future): REST API and database persistence
- **Phase III** (Future): AI agent control and automation
- **Phase IV** (Future): Cloud-native Kubernetes deployment

## Troubleshooting

### Colors Not Displaying

If colors appear as strange characters:
1. Verify colorama is installed: `pip install colorama`
2. Try a different terminal (Windows: PowerShell, macOS/Linux: Terminal)

### Module Not Found Error

```bash
pip install colorama
```

## Project Structure

```
src/
├── models/
│   ├── task.py          # Task data model with validation
│   └── exceptions.py    # Custom exception classes
├── services/
│   ├── storage.py       # In-memory storage manager
│   └── task_service.py  # Business logic layer
├── ui/
│   ├── colors.py        # Color constants
│   ├── display.py       # Output formatting
│   ├── input.py         # Input collection
│   └── console.py       # Menu and navigation
└── main.py              # Application entry point

tests/
└── manual/
    └── test-scenarios.md  # Manual testing checklist
```

## License

This project is part of the "Evolution of Todo" hackathon demonstrating Spec-Driven Development principles.

## Version

Phase I - v1.0.0
