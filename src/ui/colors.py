"""
Color constants for the Console Todo Application.

This module defines color constants using colorama for cross-platform
color support in the console interface.
"""

from colorama import Fore, Style


class Colors:
    """
    Centralized color constants for consistent UI theming.

    Color Scheme:
    - PRIMARY (Blue): Menu headers, titles, system prompts
    - SUCCESS (Green): Successful operations, Low priority tasks
    - WARNING (Yellow): Validation messages, Medium priority tasks
    - ERROR (Red): Invalid input, failures, High priority tasks
    - ACCENT (Cyan): Tags display
    - DIM (Gray): Notes, secondary information
    - RESET: Reset to default terminal color
    """

    # Primary colors for UI elements
    PRIMARY = Fore.BLUE      # Headers, menus, titles
    SUCCESS = Fore.GREEN     # Success messages, Low priority
    WARNING = Fore.YELLOW    # Warnings, Medium priority
    ERROR = Fore.RED         # Errors, High priority
    ACCENT = Fore.CYAN       # Tags
    DIM = Style.DIM          # Notes, secondary text
    RESET = Style.RESET_ALL  # Reset to default

    # Priority-specific colors (for easy reference)
    PRIORITY_HIGH = ERROR      # Red for High priority
    PRIORITY_MEDIUM = WARNING  # Yellow for Medium priority
    PRIORITY_LOW = SUCCESS     # Green for Low priority
