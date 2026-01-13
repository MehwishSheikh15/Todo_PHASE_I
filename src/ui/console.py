"""
Console UI controller for the Console Todo Application.

This module handles the main menu loop, user input routing,
and coordination between UI and service layers.
"""

from ui.display import display_menu, display_error, display_success
from ui.colors import Colors
from models.exceptions import ValidationError, TaskNotFoundError


class ConsoleUI:
    """
    Console user interface controller.

    Manages the main menu loop and dispatches user actions
    to the appropriate service methods.
    """

    def __init__(self, task_service):
        """
        Initialize the console UI with a task service.

        Args:
            task_service: TaskService instance for business logic
        """
        self.task_service = task_service
        self.running = True

    def run(self) -> None:
        """
        Main menu loop with dispatcher pattern.

        Displays menu, gets user choice, and dispatches to
        the appropriate action handler. Continues until user exits.
        """
        while self.running:
            try:
                display_menu()
                choice = self.get_menu_choice()
                self.dispatch_action(choice)
            except KeyboardInterrupt:
                # Handle Ctrl+C gracefully
                print("\n")
                self.exit_application()
            except Exception as e:
                # Catch any unexpected errors to maintain zero-crash guarantee
                display_error(f"Unexpected error: {str(e)}")

    def get_menu_choice(self) -> int:
        """
        Get and validate user menu choice.

        Prompts user for input and validates it's a number between 1-6.

        Returns:
            int: Valid menu choice (1-6)

        Raises:
            ValueError: If choice is invalid (caught by caller)
        """
        try:
            choice_str = input("Enter your choice (1-6): ").strip()
            choice = int(choice_str)

            if choice < 1 or choice > 6:
                display_error("Invalid choice. Please select 1-6")
                return self.get_menu_choice()  # Retry

            return choice

        except ValueError:
            display_error("Invalid input. Please enter a number between 1-6")
            return self.get_menu_choice()  # Retry

    def dispatch_action(self, choice: int) -> None:
        """
        Dispatch user choice to the appropriate action handler.

        Args:
            choice: Menu choice (1-6)
        """
        actions = {
            1: self.add_task_action,
            2: self.update_task_action,
            3: self.delete_task_action,
            4: self.view_tasks_action,
            5: self.mark_complete_action,
            6: self.exit_application
        }

        action = actions.get(choice)
        if action:
            action()

    def add_task_action(self) -> None:
        """
        Handle Add Task action (User Story 1).

        Collects task input from user and creates a new task.
        Displays success message or error if validation fails.
        """
        from ui.input import get_task_input

        try:
            # Collect task input from user
            task_data = get_task_input()

            # Create task via service layer
            result = self.task_service.create_task(
                title=task_data["title"],
                priority=task_data["priority"],
                tags=task_data["tags"],
                notes=task_data["notes"]
            )

            # Display success message
            display_success(result["message"])

        except ValidationError as e:
            # Display validation error in red
            display_error(str(e))

        except Exception as e:
            # Catch any unexpected errors
            display_error(f"Failed to create task: {str(e)}")

    def update_task_action(self) -> None:
        """
        Handle Update Task action (User Story 2).

        Prompts for task ID, field to update, and new value.
        Updates the task and displays success or error message.
        """
        from ui.input import get_task_id, get_update_field_choice, get_field_value
        from models.task import Task

        try:
            # Get task ID
            task_id_str = get_task_id()
            task_id = Task.validate_task_id(task_id_str)

            # Get field to update
            field = get_update_field_choice()
            if not field:
                display_error("Invalid field choice")
                return

            # Get new value
            value = get_field_value(field)

            # Update task via service layer
            result = self.task_service.update_task(task_id, field, value)

            # Display success message
            display_success(result["message"])

        except (ValidationError, TaskNotFoundError) as e:
            display_error(str(e))

        except Exception as e:
            display_error(f"Failed to update task: {str(e)}")

    def delete_task_action(self) -> None:
        """
        Handle Delete Task action (User Story 4).

        Prompts for task ID and confirmation before deleting.
        Displays success or error message.
        """
        from ui.input import get_task_id, get_confirmation
        from models.task import Task

        try:
            # Get task ID
            task_id_str = get_task_id()
            task_id = Task.validate_task_id(task_id_str)

            # Get confirmation
            if not get_confirmation(f"Are you sure you want to delete Task #{task_id}?"):
                display_success("Deletion cancelled")
                return

            # Delete task via service layer
            result = self.task_service.delete_task(task_id)

            # Display success message
            display_success(result["message"])

        except (ValidationError, TaskNotFoundError) as e:
            display_error(str(e))

        except Exception as e:
            display_error(f"Failed to delete task: {str(e)}")

    def view_tasks_action(self) -> None:
        """
        Handle View All Tasks action (User Story 1).

        Retrieves all tasks and displays them with color coding.
        """
        from ui.display import display_tasks

        try:
            # Get all tasks from service layer
            tasks = self.task_service.get_all_tasks()

            # Display tasks with color coding
            display_tasks(tasks)

        except Exception as e:
            display_error(f"Failed to retrieve tasks: {str(e)}")

    def mark_complete_action(self) -> None:
        """
        Handle Mark Complete action (User Story 3).

        Prompts for task ID and marks it as completed.
        Displays success or info message.
        """
        from ui.input import get_task_id
        from models.task import Task

        try:
            # Get task ID
            task_id_str = get_task_id()
            task_id = Task.validate_task_id(task_id_str)

            # Mark task as complete via service layer
            result = self.task_service.mark_complete(task_id)

            # Display success message
            display_success(result["message"])

        except (ValidationError, TaskNotFoundError) as e:
            display_error(str(e))

        except Exception as e:
            display_error(f"Failed to mark task as complete: {str(e)}")

    def exit_application(self) -> None:
        """
        Exit the application with an attractive goodbye message.

        Sets running flag to False to terminate the main loop.
        """
        print(f"\n{Colors.SUCCESS}╔{'═' * 58}╗")
        print(f"║{' ' * 58}║")
        print(f"║{Colors.PRIMARY}     ✨ Thank you for using Todo CLI! ✨{Colors.SUCCESS}             ║")
        print(f"║{' ' * 58}║")
        print(f"║{Colors.ACCENT}          Created by: Mehwish Sheikh{Colors.SUCCESS}                ║")
        print(f"║{' ' * 58}║")
        print(f"║{Colors.DIM}        Have a productive day! 🚀{Colors.SUCCESS}                     ║")
        print(f"║{' ' * 58}║")
        print(f"╚{'═' * 58}╝{Colors.RESET}\n")
        self.running = False
