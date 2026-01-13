# Research Findings: Console Todo Application - Phase I

**Date**: 2026-01-13
**Feature**: Console Todo Application
**Branch**: 001-console-todo-phase1

## Overview

This document captures research findings and technical decisions for implementing the Phase I console todo application. Since all primary technical choices were specified in the constitution (Python 3.9+, colorama, in-memory storage), this research focuses on implementation patterns and best practices.

---

## 1. Python Console Application Architecture

### Decision: Main Loop with Menu Dispatcher Pattern

**Selected Pattern**:
```python
def main():
    initialize_app()
    while True:
        display_menu()
        choice = get_user_choice()
        if choice == EXIT:
            break
        dispatch_action(choice)
    cleanup_and_exit()
```

**Rationale**:
- Simple, predictable control flow
- Easy to test individual menu actions
- Clear separation between menu display and action execution
- Natural exit point for clean shutdown
- Supports the zero-crash guarantee through centralized exception handling

**Alternatives Considered**:
- **Command Pattern with Registry**: More complex, better for extensibility but overkill for 6 menu options
- **State Machine Pattern**: Unnecessary complexity for linear menu navigation
- **Event-Driven Architecture**: Requires additional libraries, not suitable for simple console app

**Implementation Notes**:
- Wrap main loop in try-except to catch unexpected errors
- Each action handler returns to menu automatically
- Use colorama.init() before loop, colorama.deinit() after

---

## 2. Colorama Library Integration

### Decision: Auto-init with Centralized Color Constants

**Selected Approach**:
```python
from colorama import init, Fore, Back, Style

# Initialize once at application start
init(autoreset=True)

# Define color constants in display module
class Colors:
    PRIMARY = Fore.BLUE
    SUCCESS = Fore.GREEN
    WARNING = Fore.YELLOW
    ERROR = Fore.RED
    ACCENT = Fore.CYAN
    DIM = Style.DIM
    RESET = Style.RESET_ALL
```

**Rationale**:
- `autoreset=True` automatically resets colors after each print, preventing color bleed
- Centralized constants ensure consistency across all UI components
- Named constants (PRIMARY, SUCCESS) are more semantic than raw color codes
- Works cross-platform (Windows, macOS, Linux) without additional configuration

**Alternatives Considered**:
- **Manual color reset**: Error-prone, easy to forget, causes color bleed
- **Context managers**: More complex, unnecessary for simple print statements
- **Rich library**: More powerful but adds dependency and complexity beyond Phase I needs

**Implementation Notes**:
- Call `init()` in main.py before entering main loop
- Use f-strings with color constants: `f"{Colors.ERROR}Error: {message}{Colors.RESET}"`
- Test on Windows to verify ANSI support works correctly

---

## 3. In-Memory Data Structure Design

### Decision: Dictionary with Integer Keys for O(1) Lookup

**Selected Structure**:
```python
class TaskStorage:
    def __init__(self):
        self._tasks = {}  # {task_id: Task}
        self._next_id = 1

    def add(self, task):
        task.id = self._next_id
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task.id
```

**Rationale**:
- Dictionary provides O(1) lookup by task ID (most common operation)
- Auto-incrementing ID generation is simple and predictable
- Easy to check existence with `id in self._tasks`
- Memory efficient for up to 100 tasks (< 1MB)
- Natural fit for future database migration (ID-based primary key)

**Alternatives Considered**:
- **List with linear search**: O(n) lookup, inefficient for updates/deletes
- **List with ID as index**: Wastes memory with deleted tasks, complex ID management
- **OrderedDict**: Unnecessary ordering overhead, dict maintains insertion order in Python 3.7+

**Implementation Notes**:
- Use `get()` method with default None for safe lookups
- Return list of tasks sorted by ID for consistent display order
- No need for thread safety (single-user, single-session)

---

## 4. Input Validation Strategy

### Decision: Two-Layer Validation (Model + Service)

**Selected Pattern**:
```python
# Layer 1: Model validation (data integrity)
class Task:
    def __init__(self, title, priority, ...):
        self._validate_title(title)
        self._validate_priority(priority)
        # ... set attributes

# Layer 2: Service validation (business rules)
class TaskService:
    def create_task(self, title, priority, tags, notes):
        # Validate business rules (e.g., duplicate detection)
        # Delegate to model for data validation
        task = Task(title, priority, tags, notes)
        return self.storage.add(task)
```

**Rationale**:
- Model validation ensures data integrity at the lowest level
- Service validation enforces business rules and cross-cutting concerns
- Clear separation of concerns (data vs. business logic)
- Model validation is reusable across different service methods
- Validation errors caught early before state changes

**Alternatives Considered**:
- **UI-only validation**: Fragile, easy to bypass, not reusable for future API
- **Single-layer service validation**: Mixes data integrity with business rules
- **Decorator-based validation**: More elegant but adds complexity for simple rules

**Implementation Notes**:
- Raise custom exceptions (ValidationError) with descriptive messages
- Use regex for tag validation: `^[a-zA-Z0-9_-]+$`
- Case-insensitive priority matching: `priority.strip().capitalize()`
- Validate string lengths before creating objects

---

## 5. Error Handling Architecture

### Decision: Three-Tier Exception Handling

**Selected Architecture**:
```python
# Tier 1: Model exceptions (data validation)
class ValidationError(Exception):
    pass

# Tier 2: Service exceptions (business logic)
class TaskNotFoundError(Exception):
    pass

# Tier 3: Application-level handler (UI boundary)
def main():
    while True:
        try:
            # ... menu and action dispatch
        except ValidationError as e:
            display_error(f"Invalid input: {e}")
        except TaskNotFoundError as e:
            display_error(f"Task not found: {e}")
        except Exception as e:
            display_error(f"Unexpected error: {e}")
            # Log for debugging but don't crash
```

**Rationale**:
- Custom exceptions provide semantic error types
- Application-level handler ensures zero-crash guarantee
- Each layer handles its own concerns, bubbles up to UI
- User-friendly error messages at UI boundary
- Unexpected errors caught and logged without crashing

**Alternatives Considered**:
- **Return codes (success/failure)**: Less Pythonic, requires checking every call
- **Result objects**: More complex, overkill for simple operations
- **Try-except at every level**: Verbose, hides error propagation

**Implementation Notes**:
- Define custom exceptions in models/exceptions.py
- Service layer catches model exceptions and adds context
- UI layer converts all exceptions to colored error messages
- Never let exceptions propagate to Python interpreter (zero-crash)

---

## 6. Testing Strategy

### Decision: Manual Testing with Comprehensive Scenarios

**Selected Approach**:
- Create detailed manual test checklist in `tests/manual/test-scenarios.md`
- Test all acceptance scenarios from specification
- Test all edge cases (boundary conditions, invalid inputs)
- Visual verification of color coding on multiple platforms

**Rationale**:
- Phase I scope is small enough for effective manual testing
- Visual elements (colors, formatting) require human verification
- Automated testing infrastructure would add complexity beyond Phase I needs
- Manual testing establishes baseline for Phase II automated tests

**Future Evolution**:
- Phase II: Add pytest unit tests for business logic
- Phase II: Add integration tests with database
- Phase III: Add contract tests for agent skills
- Phase IV: Add end-to-end tests for distributed services

---

## 7. Project Structure Decisions

### Decision: Flat Module Structure with Clear Layer Separation

**Selected Structure**:
```
src/
├── models/task.py       # Data layer
├── services/            # Business logic layer
│   ├── storage.py
│   └── task_service.py
├── ui/                  # Presentation layer
│   ├── console.py
│   ├── display.py
│   └── input.py
└── main.py              # Entry point
```

**Rationale**:
- Flat structure is simple and easy to navigate
- Clear layer boundaries (models, services, ui)
- Each module has single responsibility
- Easy to locate code by layer
- Supports future refactoring to packages

**Implementation Notes**:
- Use relative imports within layers
- Avoid circular dependencies (ui → services → models, never reverse)
- Keep main.py minimal (initialization and main loop only)

---

## 8. Dependency Management

### Decision: Minimal Dependencies with requirements.txt

**Selected Approach**:
```
# requirements.txt
colorama>=0.4.6
```

**Rationale**:
- Single external dependency (colorama) for cross-platform color support
- No need for virtual environment management tools in Phase I
- Simple pip install workflow
- Easy to upgrade to pipenv/poetry in Phase II

---

## Summary of Key Decisions

| Area | Decision | Primary Benefit |
|------|----------|-----------------|
| Architecture | Main loop with menu dispatcher | Simplicity and clarity |
| Colors | Colorama with auto-reset | Cross-platform consistency |
| Storage | Dictionary with integer keys | O(1) lookup performance |
| Validation | Two-layer (model + service) | Separation of concerns |
| Error Handling | Three-tier exception handling | Zero-crash guarantee |
| Testing | Manual with comprehensive scenarios | Appropriate for Phase I scope |
| Structure | Flat modules with layer separation | Easy navigation and maintenance |

---

## Implementation Readiness

All research questions resolved. Ready to proceed with Phase 1 design artifacts:
- ✅ Architecture patterns selected
- ✅ Library integration approach defined
- ✅ Data structures chosen
- ✅ Validation strategy established
- ✅ Error handling architecture designed
- ✅ Testing approach confirmed
- ✅ Project structure finalized

**Next Step**: Create data-model.md, contracts/, and quickstart.md
