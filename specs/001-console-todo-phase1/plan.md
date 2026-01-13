# Implementation Plan: Console Todo Application - Phase I

**Branch**: `001-console-todo-phase1` | **Date**: 2026-01-13 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-console-todo-phase1/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Build a Python-based console todo application with in-memory storage, supporting five core operations (Add, Update, Delete, View, Mark Complete) with enhanced metadata (priority, tags, notes) and color-coded visual feedback. This Phase I implementation establishes the foundation for future API integration (Phase II), AI agent control (Phase III), and cloud-native deployment (Phase IV).

## Technical Context

**Language/Version**: Python 3.9+
**Primary Dependencies**: colorama (cross-platform ANSI color support)
**Storage**: In-memory only (Python list/dict structures)
**Testing**: Manual testing with comprehensive test scenarios
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single project (console application)
**Performance Goals**: <1 second response time for viewing up to 100 tasks, <30 seconds for task creation
**Constraints**: In-memory only (no persistence), single-user session, deterministic behavior required
**Scale/Scope**: Up to 100 tasks per session, 5 core features, zero-crash guarantee

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Principle Compliance

| Principle | Status | Verification |
|-----------|--------|--------------|
| **Spec-Driven Development** | ✅ PASS | Constitution ratified, technical spec approved, implementation plan follows spec |
| **Reusable Intelligence Architecture** | ✅ PASS | Features map to future agent skills (add_task_skill, update_task_skill, delete_task_skill, priority_tag_skill, notes_management_skill) |
| **Deterministic Behavior** | ✅ PASS | In-memory storage, no external APIs, no randomness, predictable state transitions |
| **Safety & Reliability** | ✅ PASS | Comprehensive input validation, zero-crash guarantee, error handling for all operations |
| **Human-AI Collaboration** | ✅ PASS | User provides requirements, Claude generates all code from approved specs |
| **Future AI-Agent Governance** | ✅ PASS | Clear preconditions/postconditions, atomic operations, structured error taxonomy |
| **Visual Identity & UX** | ✅ PASS | Consistent color coding defined, immediate feedback, actionable error messages |
| **Phase Scope Enforcement** | ✅ PASS | Console-only, in-memory, no persistence, no networking, no AI features in Phase I |

### Gates

**GATE 1 - Specification Completeness**: ✅ PASS
- Technical specification exists and is approved
- All functional requirements defined with acceptance criteria
- Success criteria are measurable and technology-agnostic
- Edge cases identified and documented

**GATE 2 - Architecture Alignment**: ✅ PASS
- Three-layer architecture (Console UI, Core Logic, Data Layer)
- Clear separation of concerns
- No business logic in UI layer
- No UI formatting in business logic

**GATE 3 - Phase Boundary Compliance**: ✅ PASS
- No file persistence or database
- No network communication
- No AI/ML capabilities
- No multi-user support
- Console interface only

**GATE 4 - Extensibility Readiness**: ✅ PASS
- Features designed as future agent skills
- Clear input/output contracts
- Business logic separated from presentation
- Ready for Phase II API wrapping

## Project Structure

### Documentation (this feature)

```text
specs/001-console-todo-phase1/
├── spec.md              # Feature specification (completed)
├── plan.md              # This file - implementation plan
├── research.md          # Phase 0 output (to be created)
├── data-model.md        # Phase 1 output (to be created)
├── quickstart.md        # Phase 1 output (to be created)
└── contracts/           # Phase 1 output (to be created)
    └── task-operations.md  # Operation contracts for future API layer
```

### Source Code (repository root)

```text
src/
├── models/
│   └── task.py          # Task data model with validation
├── services/
│   ├── task_service.py  # Core business logic (add, update, delete, complete)
│   └── storage.py       # In-memory storage manager
├── ui/
│   ├── console.py       # Console UI controller and menu system
│   ├── display.py       # Output formatting and color rendering
│   └── input.py         # Input collection and validation
└── main.py              # Application entry point

tests/
└── manual/
    └── test-scenarios.md  # Manual testing checklist

requirements.txt         # Python dependencies (colorama)
README.md               # Setup and usage instructions
```

**Structure Decision**: Single project structure selected because this is a standalone console application with no frontend/backend separation. The three-layer architecture (UI, Services, Models) maps cleanly to Python modules with clear separation of concerns. This structure supports future evolution: Phase II will add an API layer above the services, Phase III will wrap services as agent skills, and Phase IV will distribute services across containers.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

No violations detected. All constitution principles are satisfied by the current design.

---

## Phase 0: Research & Technical Decisions

**Objective**: Resolve technical unknowns and establish implementation patterns.

### Research Areas

Since all Technical Context items are specified (Python 3.9+, colorama, in-memory storage), research focuses on best practices and implementation patterns:

#### 1. Python Console Application Patterns

**Research Question**: What are the best practices for structuring a Python console application with menu-driven navigation?

**Key Topics**:
- Main loop patterns for menu systems
- Input handling and validation strategies
- Exception handling at application boundaries
- Clean exit and cleanup patterns

#### 2. Colorama Library Usage

**Research Question**: How to effectively use colorama for cross-platform color support?

**Key Topics**:
- Initialization and auto-reset configuration
- Color constant definitions (Fore, Back, Style)
- Windows compatibility considerations
- Fallback strategies for unsupported terminals

#### 3. In-Memory Data Structure Design

**Research Question**: What Python data structures best support the task management operations?

**Key Topics**:
- List vs. dictionary for task storage (ID-based lookup)
- Auto-incrementing ID generation patterns
- Data consistency during updates
- Memory efficiency for up to 100 tasks

#### 4. Input Validation Patterns

**Research Question**: How to implement robust, user-friendly input validation?

**Key Topics**:
- Validation decorator patterns
- Error message formatting
- Retry mechanisms after validation failures
- Type conversion and sanitization

#### 5. Error Handling Strategy

**Research Question**: How to achieve zero-crash guarantee with comprehensive error handling?

**Key Topics**:
- Try-except placement (operation level vs. application level)
- Exception taxonomy and custom exceptions
- User-friendly error message generation
- Recovery and state rollback patterns

### Research Output: `research.md`

**Format**:
```markdown
# Research Findings: Console Todo Application

## 1. Console Application Architecture
**Decision**: [Selected pattern]
**Rationale**: [Why chosen]
**Alternatives Considered**: [Other options evaluated]

## 2. Colorama Integration
**Decision**: [Implementation approach]
**Rationale**: [Why chosen]
**Alternatives Considered**: [Other options]

[... continue for all research areas ...]
```

**Deliverable**: `specs/001-console-todo-phase1/research.md`

---

## Phase 1: Design & Contracts

**Prerequisites**: Phase 0 research complete

**Objective**: Define data models, operation contracts, and component interfaces.

### 1.1 Data Model Definition

**Output**: `specs/001-console-todo-phase1/data-model.md`

**Content**:

#### Task Entity

```python
# Conceptual model (not implementation code)
Task {
    id: int                    # Auto-generated, starts at 1
    title: str                 # Required, 1-200 characters
    description: str           # Optional, defaults to ""
    priority: str              # Required, one of ["High", "Medium", "Low"]
    tags: List[str]           # Optional, defaults to []
    notes: str                # Optional, 0-1000 characters
    status: str               # Auto-set to "Pending", can be "Completed"
    created_at: datetime      # Auto-generated timestamp
}
```

#### Validation Rules

- **Title**: NOT NULL, NOT EMPTY, LENGTH <= 200
- **Priority**: ENUM("High", "Medium", "Low"), case-insensitive input
- **Tags**: Each tag matches pattern `^[a-zA-Z0-9_-]+$`, no duplicates
- **Notes**: LENGTH <= 1000
- **Status**: ENUM("Pending", "Completed")
- **ID**: Positive integer, must exist for update/delete/complete operations

#### State Transitions

```
[New Task] --create--> [Pending] --mark_complete--> [Completed]
                          |
                          +--update--> [Pending]
                          |
                          +--delete--> [Removed]
```

### 1.2 Operation Contracts

**Output**: `specs/001-console-todo-phase1/contracts/task-operations.md`

**Content**: Define input/output contracts for each operation (future API endpoints)

#### Add Task Operation

```yaml
operation: add_task
inputs:
  - title: string (required, 1-200 chars)
  - priority: string (required, "High"|"Medium"|"Low")
  - tags: list[string] (optional)
  - notes: string (optional, max 1000 chars)
preconditions:
  - title is not empty
  - priority is valid enum value
  - tags match validation pattern
  - notes within length limit
postconditions:
  - new task created with unique ID
  - status set to "Pending"
  - created_at set to current timestamp
  - task added to storage
outputs:
  success: {task_id: int, message: string}
  error: {error_code: string, message: string}
```

[Similar contracts for update_task, delete_task, view_tasks, mark_complete]

### 1.3 Component Interfaces

**Output**: Included in `data-model.md`

#### Storage Interface

```python
class TaskStorage:
    def add(task: Task) -> int
    def get(task_id: int) -> Optional[Task]
    def get_all() -> List[Task]
    def update(task_id: int, updates: dict) -> bool
    def delete(task_id: int) -> bool
    def exists(task_id: int) -> bool
```

#### Service Interface

```python
class TaskService:
    def create_task(title, priority, tags, notes) -> Result
    def update_task(task_id, field, value) -> Result
    def delete_task(task_id) -> Result
    def get_all_tasks() -> List[Task]
    def mark_complete(task_id) -> Result
```

#### UI Interface

```python
class ConsoleUI:
    def display_menu() -> None
    def get_menu_choice() -> int
    def display_tasks(tasks: List[Task]) -> None
    def display_success(message: str) -> None
    def display_error(message: str) -> None
    def get_task_input() -> dict
```

### 1.4 Quickstart Guide

**Output**: `specs/001-console-todo-phase1/quickstart.md`

**Content**:
- Installation instructions (Python 3.9+, pip install colorama)
- Running the application (python src/main.py)
- Basic usage walkthrough (create, view, update, complete, delete)
- Troubleshooting common issues

### 1.5 Agent Context Update

**Action**: Run agent context update script (if available)

```bash
# This would update Claude Code's context with Python/colorama technology
# Not critical for Phase I but prepares for future phases
```

**Deliverables**:
- `specs/001-console-todo-phase1/data-model.md`
- `specs/001-console-todo-phase1/contracts/task-operations.md`
- `specs/001-console-todo-phase1/quickstart.md`

---

## Phase 2: Implementation Planning (Detailed Build Order)

**Prerequisites**: Phase 1 design complete

**Objective**: Define the logical build order and component dependencies.

### Build Order Strategy

**Principle**: Build from bottom-up (data layer → business logic → UI layer)

#### Stage 1: Foundation (Data Layer)

**Components**:
1. Task model with validation (`src/models/task.py`)
2. In-memory storage manager (`src/services/storage.py`)

**Why First**: All other components depend on the data model and storage. No UI or business logic can function without these.

**Testing Checkpoint**: Can create Task objects, validate fields, store/retrieve from memory

#### Stage 2: Business Logic (Service Layer)

**Components**:
1. Task service with core operations (`src/services/task_service.py`)
   - create_task
   - update_task
   - delete_task
   - get_all_tasks
   - mark_complete

**Why Second**: Business logic depends on data layer but is independent of UI. This separation enables future API wrapping.

**Testing Checkpoint**: Can perform all CRUD operations programmatically, validation works, errors are caught

#### Stage 3: User Interface (UI Layer)

**Components**:
1. Display formatting and colors (`src/ui/display.py`)
2. Input collection and validation (`src/ui/input.py`)
3. Console controller and menu (`src/ui/console.py`)
4. Main application entry point (`src/main.py`)

**Why Third**: UI depends on both data and business logic layers. Building it last ensures clean separation.

**Testing Checkpoint**: Menu displays correctly, colors work, user can perform all operations, errors display properly

#### Stage 4: Integration & Polish

**Components**:
1. Error handling refinement
2. User experience improvements
3. Edge case handling
4. Manual testing execution

**Why Last**: Integration issues only appear when all components work together.

**Testing Checkpoint**: All acceptance scenarios pass, edge cases handled, zero crashes

### Component Responsibilities

#### Console UI Layer (`src/ui/`)

**Responsibilities**:
- Display menu and prompts
- Collect user input
- Format and colorize output
- Handle display-level errors (invalid menu choices)

**NOT Responsible For**:
- Business logic or validation rules
- Data storage or retrieval
- Task state management

#### Core Logic Layer (`src/services/`)

**Responsibilities**:
- Implement business rules
- Validate task data
- Coordinate between UI and data layer
- Handle operation-level errors

**NOT Responsible For**:
- UI formatting or colors
- Direct user interaction
- Storage implementation details

#### Data Layer (`src/models/`, `src/services/storage.py`)

**Responsibilities**:
- Define task structure
- Manage in-memory storage
- Provide CRUD operations
- Ensure data consistency

**NOT Responsible For**:
- Business logic or validation
- User interaction
- Error message formatting

### Risk Areas & Mitigations

#### Risk 1: Input Validation Complexity

**Risk**: Complex validation logic scattered across layers
**Mitigation**: Centralize validation in Task model, use validation decorators in service layer
**Testing Focus**: Test all validation rules with boundary conditions

#### Risk 2: Error Handling Consistency

**Risk**: Inconsistent error messages or missed exception handling
**Mitigation**: Define error taxonomy early, use try-except at service boundaries, standardize error message format
**Testing Focus**: Test all error paths, verify no crashes

#### Risk 3: Color Output Consistency

**Risk**: Colors may not work on all platforms or may be inconsistent
**Mitigation**: Use colorama with auto-init, define color constants centrally, test on Windows/Mac/Linux
**Testing Focus**: Visual verification on multiple platforms

#### Risk 4: State Management

**Risk**: In-memory state could become inconsistent during operations
**Mitigation**: Use atomic operations, validate state before/after changes, implement rollback for failures
**Testing Focus**: Test rapid sequential operations, verify data consistency

### Testing Checkpoints

#### Checkpoint 1: Data Layer Complete
- [ ] Task model validates all fields correctly
- [ ] Storage can add, retrieve, update, delete tasks
- [ ] Auto-incrementing IDs work correctly
- [ ] Edge cases handled (empty storage, non-existent IDs)

#### Checkpoint 2: Business Logic Complete
- [ ] All five operations work programmatically
- [ ] Validation catches all invalid inputs
- [ ] Error messages are clear and actionable
- [ ] State remains consistent after operations

#### Checkpoint 3: UI Layer Complete
- [ ] Menu displays with correct colors
- [ ] User can navigate all menu options
- [ ] Task list displays with proper formatting
- [ ] Colors match specification (red=High, yellow=Medium, green=Low, etc.)

#### Checkpoint 4: Integration Complete
- [ ] All acceptance scenarios pass
- [ ] All edge cases handled
- [ ] Zero crashes during testing
- [ ] Application exits cleanly

### Readiness for Phase II

**Phase II Prerequisites**:
- Clean separation between business logic and UI
- Well-defined operation contracts
- Validation logic in service layer (not UI)
- Stateless operations (no hidden dependencies)

**Phase II Integration Points**:
- Wrap `TaskService` methods as REST API endpoints
- Replace in-memory storage with database persistence
- Add authentication layer above service layer
- Maintain existing business logic unchanged

### Readiness for Phase III

**Phase III Prerequisites**:
- Each operation maps to a future agent skill
- Clear input/output contracts
- Deterministic behavior (no side effects)
- Comprehensive error taxonomy

**Phase III Integration Points**:
- `add_task_skill` wraps `TaskService.create_task`
- `update_task_skill` wraps `TaskService.update_task`
- `delete_task_skill` wraps `TaskService.delete_task`
- `priority_tag_skill` wraps priority/tag operations
- `notes_management_skill` wraps notes operations

---

## Next Steps

**After This Plan**:
1. Execute Phase 0 research (create `research.md`)
2. Execute Phase 1 design (create `data-model.md`, `contracts/`, `quickstart.md`)
3. Run `/sp.tasks` command to generate detailed task list from this plan
4. Begin implementation following the build order

**Command Sequence**:
```bash
# This plan is complete - ready for task generation
/sp.tasks
```

---

**Plan Status**: ✅ COMPLETE
**Constitution Compliance**: ✅ VERIFIED
**Ready for Task Generation**: ✅ YES
