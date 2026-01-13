"""
Console Todo Application - Phase I
Main entry point for the application.

This module initializes the application, sets up colorama for
cross-platform color support, and starts the main menu loop.
"""

import sys
import os

# Set UTF-8 encoding for Windows console to support emojis
if sys.platform == 'win32':
    try:
        # Try to set UTF-8 encoding for stdout and stderr
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except AttributeError:
        # Fallback for older Python versions
        import codecs
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
        sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

# Add the src directory to Python path to enable relative imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from colorama import init
from services.storage import TaskStorage
from services.task_service import TaskService
from ui.console import ConsoleUI


def main():
    """
    Application entry point.

    Initializes:
    1. Colorama for cross-platform color support
    2. Storage layer (in-memory)
    3. Service layer (business logic)
    4. UI layer (console interface)

    Runs the main menu loop with comprehensive error handling
    to ensure zero-crash guarantee.
    """
    # Initialize colorama with auto-reset for cross-platform color support
    init(autoreset=True)

    try:
        # Initialize application layers
        storage = TaskStorage()
        task_service = TaskService(storage)
        console_ui = ConsoleUI(task_service)

        # Start the main menu loop
        console_ui.run()

    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully
        print("\n\nApplication interrupted by user. Goodbye!\n")

    except Exception as e:
        # Catch any unexpected errors to maintain zero-crash guarantee
        print(f"\n\nUnexpected error occurred: {str(e)}")
        print("The application will now exit.\n")


if __name__ == "__main__":
    main()
