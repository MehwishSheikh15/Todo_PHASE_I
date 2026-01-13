"""
Input collection functions for the Console Todo Application.

This module handles user input collection with prompts and
basic input validation at the UI level.
"""

from typing import Dict
from ui.colors import Colors


def get_task_input() -> Dict[str, str]:
    """
    Collect task input from user for task creation.

    Prompts user for:
    - Title (required)
    - Priority (required)
    - Tags (optional)
    - Notes (optional)

    Returns:
        Dict with keys: 'title', 'priority', 'tags', 'notes'
    """
    print(f"\n{Colors.SUCCESS}╔{'═' * 58}╗")
    print(f"║{' ' * 58}║")
    print(f"║{Colors.PRIMARY}          ➕ CREATE NEW TASK{Colors.SUCCESS}                        ║")
    print(f"║{' ' * 58}║")
    print(f"╚{'═' * 58}╝{Colors.RESET}\n")

    # Get title (required)
    print(f"{Colors.ACCENT}📌 Task Title:{Colors.RESET}")
    title = input(f"{Colors.DIM}   → {Colors.RESET}").strip()

    # Get priority (required)
    print(f"\n{Colors.ACCENT}🎯 Priority (High/Medium/Low):{Colors.RESET}")
    priority = input(f"{Colors.DIM}   → {Colors.RESET}").strip()

    # Get tags (optional)
    print(f"\n{Colors.ACCENT}🏷️  Tags (comma-separated, optional):{Colors.RESET}")
    tags = input(f"{Colors.DIM}   → {Colors.RESET}").strip()

    # Get notes (optional)
    print(f"\n{Colors.ACCENT}📝 Notes (optional):{Colors.RESET}")
    notes = input(f"{Colors.DIM}   → {Colors.RESET}").strip()

    return {
        "title": title,
        "priority": priority,
        "tags": tags,
        "notes": notes
    }


def get_task_id() -> str:
    """
    Prompt user for a task ID.

    Returns:
        str: Task ID as string (to be validated by service layer)
    """
    print(f"\n{Colors.ACCENT}🔢 Enter Task ID:{Colors.RESET}")
    return input(f"{Colors.DIM}   → {Colors.RESET}").strip()


def get_update_field_choice() -> str:
    """
    Display field selection menu for task updates.

    Returns:
        str: Field name to update (title/priority/tags/notes)
    """
    print(f"\n{Colors.WARNING}╔{'═' * 58}╗")
    print(f"║{' ' * 58}║")
    print(f"║{Colors.PRIMARY}          ✏️  UPDATE TASK FIELD{Colors.WARNING}                      ║")
    print(f"║{' ' * 58}║")
    print(f"╚{'═' * 58}╝{Colors.RESET}\n")

    print(f"{Colors.ACCENT}Select field to update:{Colors.RESET}")
    print(f"{Colors.SUCCESS}  1.{Colors.RESET} 📌 Title")
    print(f"{Colors.WARNING}  2.{Colors.RESET} 🎯 Priority")
    print(f"{Colors.ACCENT}  3.{Colors.RESET} 🏷️  Tags")
    print(f"{Colors.PRIMARY}  4.{Colors.RESET} 📝 Notes")

    choice = input(f"\n{Colors.DIM}Enter choice (1-4): {Colors.RESET}").strip()

    field_map = {
        "1": "title",
        "2": "priority",
        "3": "tags",
        "4": "notes"
    }

    return field_map.get(choice, "")


def get_field_value(field: str) -> str:
    """
    Prompt user for a new field value.

    Args:
        field: Field name being updated

    Returns:
        str: New value for the field
    """
    prompts = {
        "title": f"{Colors.ACCENT}📌 Enter new title:{Colors.RESET}\n{Colors.DIM}   → {Colors.RESET}",
        "priority": f"{Colors.ACCENT}🎯 Enter new priority (High/Medium/Low):{Colors.RESET}\n{Colors.DIM}   → {Colors.RESET}",
        "tags": f"{Colors.ACCENT}🏷️  Enter new tags (comma-separated):{Colors.RESET}\n{Colors.DIM}   → {Colors.RESET}",
        "notes": f"{Colors.ACCENT}📝 Enter new notes:{Colors.RESET}\n{Colors.DIM}   → {Colors.RESET}"
    }

    prompt = prompts.get(field, f"Enter new {field}: ")
    print()
    return input(prompt).strip()


def get_confirmation(prompt: str) -> bool:
    """
    Get yes/no confirmation from user.

    Args:
        prompt: Confirmation question to display

    Returns:
        bool: True if user confirms (yes), False otherwise (no)
    """
    print(f"\n{Colors.WARNING}⚠️  {prompt}{Colors.RESET}")
    response = input(f"{Colors.DIM}   Type 'yes' or 'no': {Colors.RESET}").strip().lower()
    return response in ["yes", "y"]
