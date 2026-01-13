"""
Display and formatting functions for the Console Todo Application.

This module handles all output formatting, color coding, and visual
presentation of tasks and messages.
"""

from typing import List
from ui.colors import Colors
from models.task import Task


def display_success(message: str) -> None:
    """
    Display a success message in green with attractive formatting.

    Args:
        message: The success message to display
    """
    print(f"\n{Colors.SUCCESS}✅ {message}{Colors.RESET}\n")


def display_error(message: str) -> None:
    """
    Display an error message in red with attractive formatting.

    Args:
        message: The error message to display
    """
    print(f"\n{Colors.ERROR}❌ Error: {message}{Colors.RESET}\n")


def display_warning(message: str) -> None:
    """
    Display a warning message in yellow with attractive formatting.

    Args:
        message: The warning message to display
    """
    print(f"\n{Colors.WARNING}⚠️  {message}{Colors.RESET}\n")


def display_menu() -> None:
    """
    Display the main menu with attractive header and color-coded options.

    Menu includes:
    1. Add Task
    2. Update Task
    3. Delete Task
    4. View All Tasks
    5. Mark Task as Complete
    6. Exit
    """
    print(f"\n{Colors.PRIMARY}╔{'═' * 58}╗")
    print(f"║{' ' * 58}║")
    print(f"║{Colors.SUCCESS}     ✨ INTERACTIVE TODO CLI APPLICATION ✨{Colors.PRIMARY}          ║")
    print(f"║{' ' * 58}║")
    print(f"║{Colors.ACCENT}              Created by: Mehwish Sheikh{Colors.PRIMARY}              ║")
    print(f"║{' ' * 58}║")
    print(f"╚{'═' * 58}╝{Colors.RESET}\n")

    print(f"{Colors.PRIMARY}┌─ Main Menu ─────────────────────────────────────────┐{Colors.RESET}")
    print(f"{Colors.SUCCESS}  1.{Colors.RESET} ➕  Add Task")
    print(f"{Colors.WARNING}  2.{Colors.RESET} ✏️  Update Task")
    print(f"{Colors.ERROR}  3.{Colors.RESET} 🗑️  Delete Task")
    print(f"{Colors.ACCENT}  4.{Colors.RESET} 👁️  View All Tasks")
    print(f"{Colors.SUCCESS}  5.{Colors.RESET} ✅  Mark Task as Complete")
    print(f"{Colors.DIM}  6.{Colors.RESET} 🚪  Exit")
    print(f"{Colors.PRIMARY}└─────────────────────────────────────────────────────┘{Colors.RESET}\n")


def display_tasks(tasks: List[Task]) -> None:
    """
    Display all tasks with attractive color-coded formatting.

    Color coding:
    - Priority: High=Red, Medium=Yellow, Low=Green
    - Tags: Cyan
    - Notes: Gray/Dim
    - Status: Completed=Green with checkmark

    Args:
        tasks: List of tasks to display
    """
    if not tasks:
        display_no_tasks()
        return

    print(f"\n{Colors.ACCENT}╔{'═' * 68}╗")
    print(f"║{' ' * 20}📋 ALL TASKS ({len(tasks)} total){' ' * (68 - 32 - len(str(len(tasks))))}║")
    print(f"╚{'═' * 68}╝{Colors.RESET}\n")

    for i, task in enumerate(tasks, 1):
        # Task header with ID
        print(f"{Colors.PRIMARY}┌─ Task #{task.id} {'─' * (63 - len(str(task.id)))}┐{Colors.RESET}")

        # Title with emoji
        print(f"{Colors.PRIMARY}│{Colors.RESET} 📌 {Colors.SUCCESS}{task.title}{Colors.RESET}")

        # Priority with color coding and emoji
        priority_color = _get_priority_color(task.priority)
        priority_emoji = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}.get(task.priority, "⚪")
        print(f"{Colors.PRIMARY}│{Colors.RESET} {priority_emoji} Priority: {priority_color}{task.priority}{Colors.RESET}")

        # Status with color coding
        if task.status == "Completed":
            print(f"{Colors.PRIMARY}│{Colors.RESET} ✅ Status: {Colors.SUCCESS}Completed{Colors.RESET}")
        else:
            print(f"{Colors.PRIMARY}│{Colors.RESET} ⏳ Status: {Colors.WARNING}{task.status}{Colors.RESET}")

        # Tags in cyan if present
        if task.tags:
            tags_str = ", ".join(task.tags)
            print(f"{Colors.PRIMARY}│{Colors.RESET} 🏷️  Tags: {Colors.ACCENT}{tags_str}{Colors.RESET}")

        # Notes in gray/dim if present
        if task.notes:
            # Wrap long notes
            notes_display = task.notes if len(task.notes) <= 60 else task.notes[:57] + "..."
            print(f"{Colors.PRIMARY}│{Colors.RESET} 📝 Notes: {Colors.DIM}{notes_display}{Colors.RESET}")

        # Creation timestamp
        created_str = task.created_at.strftime("%Y-%m-%d %H:%M:%S")
        print(f"{Colors.PRIMARY}│{Colors.RESET} 🕐 Created: {Colors.DIM}{created_str}{Colors.RESET}")

        # Task footer
        print(f"{Colors.PRIMARY}└{'─' * 68}┘{Colors.RESET}\n")


def display_no_tasks() -> None:
    """
    Display an attractive message when no tasks exist.
    """
    print(f"\n{Colors.ACCENT}╔{'═' * 58}╗")
    print(f"║{' ' * 58}║")
    print(f"║{Colors.WARNING}     📭 No tasks found in your list!{Colors.ACCENT}                ║")
    print(f"║{' ' * 58}║")
    print(f"║{Colors.SUCCESS}  💡 Tip: Create your first task by selecting{Colors.ACCENT}       ║")
    print(f"║{Colors.SUCCESS}      option 1 (Add Task){Colors.ACCENT}                           ║")
    print(f"║{' ' * 58}║")
    print(f"╚{'═' * 58}╝{Colors.RESET}\n")


def _get_priority_color(priority: str) -> str:
    """
    Get the color code for a priority level.

    Args:
        priority: Priority level (High/Medium/Low)

    Returns:
        str: Color code for the priority
    """
    priority_colors = {
        "High": Colors.PRIORITY_HIGH,      # Red
        "Medium": Colors.PRIORITY_MEDIUM,  # Yellow
        "Low": Colors.PRIORITY_LOW         # Green
    }
    return priority_colors.get(priority, Colors.RESET)
