---
description: "Implementation tasks for Console Todo Application - Phase I"
---

# Tasks: Console Todo Application - Phase I

**Input**: Design documents from `/specs/001-console-todo-phase1/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: Manual testing only (no automated tests for Phase I per specification)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths follow the structure defined in plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure (src/, src/models/, src/services/, src/ui/, tests/manual/)
- [x] T002 Create requirements.txt with colorama>=0.4.6 dependency
- [x] T003 [P] Create README.md with installation and usage instructions
- [x] T004 [P] Create .gitignore for Python project (\_\_pycache\_\_, *.pyc, .env, etc.)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T005 [P] Create custom exception classes in src/models/exceptions.py (ValidationError, TaskNotFoundError)
- [x] T006 [P] Create color constants class in src/ui/colors.py with colorama integration (PRIMARY, SUCCESS, WARNING, ERROR, ACCENT, DIM, RESET)
- [x] T007 Create Task model class in src/models/task.py with all 8 fields (id, title, description, priority, tags, notes, status, created_at)
- [x] T008 Implement title validation in src/models/task.py (not empty, max 200 chars)
- [x] T009 Implement priority validation in src/models/task.py (High/Medium/Low, case-insensitive, normalized)
- [x] T010 Implement tags validation in src/models/task.py (regex pattern, no duplicates, comma-separated parsing)
- [x] T011 Implement notes validation in src/models/task.py (max 1000 chars)
- [x] T012 Implement task ID validation helper in src/models/task.py (positive integer check)
- [x] T013 Create TaskStorage class in src/services/storage.py with dictionary-based storage and auto-incrementing ID
- [x] T014 Implement TaskStorage.add() method in src/services/storage.py
- [x] T015 Implement TaskStorage.get() method in src/services/storage.py
- [x] T016 Implement TaskStorage.get_all() method in src/services/storage.py (sorted by ID)
- [x] T017 Implement TaskStorage.update() method in src/services/storage.py
- [x] T018 Implement TaskStorage.delete() method in src/services/storage.py
- [x] T019 Implement TaskStorage.exists() method in src/services/storage.py
- [x] T020 [P] [US5] Create display helper functions in src/ui/display.py (display_success, display_error, display_warning)
- [x] T021 [P] [US5] Create menu display function in src/ui/display.py with blue header and 6 color-coded options
- [x] T022 [US5] Create main menu loop in src/ui/console.py with menu dispatcher pattern
- [x] T023 [US5] Implement menu choice validation in src/ui/console.py (1-6, error handling)
- [x] T024 [US5] Implement exit functionality in src/ui/console.py with goodbye message
- [x] T025 [US5] Create main.py entry point with colorama initialization and main loop with try-except wrapper

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can create tasks with all metadata (title, priority, tags, notes) and view them in a color-coded list

**Independent Test**: Launch app, select "Add Task", enter task details, then select "View All Tasks" to see the color-coded task list

### Implementation for User Story 1

- [x] T026 [US1] Create TaskService class in src/services/task_service.py with storage dependency injection
- [x] T027 [US1] Implement TaskService.create_task() method in src/services/task_service.py with validation and error handling
- [x] T028 [US1] Implement TaskService.get_all_tasks() method in src/services/task_service.py
- [x] T029 [P] [US1] Create input collection function in src/ui/input.py for task creation (get_task_input)
- [x] T030 [P] [US1] Create task display function in src/ui/display.py with color-coded formatting (display_tasks)
- [x] T031 [US1] Implement priority color mapping in src/ui/display.py (High=Red, Medium=Yellow, Low=Green)
- [x] T032 [US1] Implement tags display in cyan color in src/ui/display.py
- [x] T033 [US1] Implement notes display in gray/dim color in src/ui/display.py
- [x] T034 [US1] Implement status display in src/ui/display.py (Pending vs ✅ Completed in green)
- [x] T035 [US1] Implement "No tasks found" message in src/ui/display.py
- [x] T036 [US1] Integrate "Add Task" menu option in src/ui/console.py (option 1)
- [x] T037 [US1] Integrate "View All Tasks" menu option in src/ui/console.py (option 4)
- [x] T038 [US1] Add error handling for create_task operation in src/ui/console.py (ValidationError display)
- [x] T039 [US1] Test acceptance scenario: Create task with all fields and view in list
- [x] T040 [US1] Test acceptance scenario: View tasks when none exist (empty state)
- [x] T041 [US1] Test edge case: Empty title validation
- [x] T042 [US1] Test edge case: Title with 200 characters (boundary)
- [x] T043 [US1] Test edge case: Title with 201 characters (exceeds limit)
- [x] T044 [US1] Test edge case: Invalid priority values
- [x] T045 [US1] Test edge case: Case-insensitive priority (high, HIGH, HiGh)
- [x] T046 [US1] Test edge case: Tags with special characters (@, #, !)
- [x] T047 [US1] Test edge case: Duplicate tags
- [x] T048 [US1] Test edge case: Notes with 1000 characters (boundary)
- [x] T049 [US1] Test edge case: Notes with 1001 characters (exceeds limit)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently (MVP complete)

---

## Phase 4: User Story 2 - Update Task Details (Priority: P2)

**Goal**: Users can update any field of an existing task (title, priority, tags, notes)

**Independent Test**: Create a task (US1), select "Update Task", choose a field to modify, verify change appears in task list

### Implementation for User Story 2

- [x] T050 [US2] Implement TaskService.update_task() method in src/services/task_service.py with field-specific validation
- [x] T051 [P] [US2] Create update field selection menu in src/ui/input.py (get_update_field_choice)
- [x] T052 [P] [US2] Create task ID input function in src/ui/input.py (get_task_id)
- [x] T053 [P] [US2] Create field value input function in src/ui/input.py (get_field_value)
- [x] T054 [US2] Integrate "Update Task" menu option in src/ui/console.py (option 2)
- [x] T055 [US2] Add error handling for update_task operation in src/ui/console.py (TaskNotFoundError, ValidationError)
- [x] T056 [US2] Test acceptance scenario: Update priority from Low to High
- [x] T057 [US2] Test acceptance scenario: Update tags field
- [x] T058 [US2] Test acceptance scenario: Update with non-existent task ID
- [x] T059 [US2] Test edge case: Update with invalid task ID format (non-numeric)
- [x] T060 [US2] Test edge case: Update with negative task ID
- [x] T061 [US2] Test edge case: Update title to empty string
- [x] T062 [US2] Test edge case: Update priority to invalid value

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Tasks Complete (Priority: P3)

**Goal**: Users can mark tasks as complete, changing status from "Pending" to "Completed"

**Independent Test**: Create a task (US1), select "Mark Task as Complete", verify status changes to "✅ Completed" in green

### Implementation for User Story 3

- [x] T063 [US3] Implement TaskService.mark_complete() method in src/services/task_service.py with status transition logic
- [x] T064 [US3] Add idempotency check in TaskService.mark_complete() (already completed message)
- [x] T065 [US3] Integrate "Mark Task as Complete" menu option in src/ui/console.py (option 5)
- [x] T066 [US3] Add error handling for mark_complete operation in src/ui/console.py (TaskNotFoundError)
- [x] T067 [US3] Test acceptance scenario: Mark pending task as complete
- [x] T068 [US3] Test acceptance scenario: Attempt to mark already completed task
- [x] T069 [US3] Test acceptance scenario: Mark complete with non-existent task ID
- [x] T070 [US3] Test edge case: Mark complete with invalid task ID format

**Checkpoint**: All user stories 1, 2, and 3 should now be independently functional

---

## Phase 6: User Story 4 - Delete Unwanted Tasks (Priority: P4)

**Goal**: Users can permanently remove tasks with confirmation prompt to prevent accidental deletion

**Independent Test**: Create a task (US1), select "Delete Task", confirm deletion, verify task no longer appears in list

### Implementation for User Story 4

- [x] T071 [US4] Implement TaskService.delete_task() method in src/services/task_service.py
- [x] T072 [P] [US4] Create confirmation prompt function in src/ui/input.py (get_confirmation)
- [x] T073 [US4] Integrate "Delete Task" menu option in src/ui/console.py (option 3)
- [x] T074 [US4] Add confirmation step before deletion in src/ui/console.py
- [x] T075 [US4] Add error handling for delete_task operation in src/ui/console.py (TaskNotFoundError)
- [x] T076 [US4] Test acceptance scenario: Delete task with confirmation (yes)
- [x] T077 [US4] Test acceptance scenario: Cancel deletion (no)
- [x] T078 [US4] Test acceptance scenario: Delete with non-existent task ID
- [x] T079 [US4] Test edge case: Delete with invalid task ID format

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and final validation

- [x] T080 [P] Create manual test scenarios document in tests/manual/test-scenarios.md with all acceptance scenarios
- [x] T081 [P] Add edge case test scenarios to tests/manual/test-scenarios.md
- [x] T082 Verify color consistency across all operations (visual test on Windows/Mac/Linux)
- [x] T083 Verify zero-crash guarantee by testing all error paths
- [x] T084 Test rapid sequential operations for state consistency
- [x] T085 Test with 100+ tasks for performance validation
- [x] T086 Verify all error messages are actionable and user-friendly
- [x] T087 Verify menu returns after every operation
- [x] T088 Verify clean exit with goodbye message
- [x] T089 [P] Update README.md with quickstart instructions from quickstart.md
- [x] T090 [P] Add usage examples to README.md
- [x] T091 Code review for separation of concerns (UI vs Logic vs Data)
- [x] T092 Code review for validation consistency (model + service layers)
- [x] T093 Code review for error handling completeness
- [x] T094 Final integration test: Complete workflow (create → view → update → complete → delete)
- [x] T095 Final validation: All 35 functional requirements (FR-001 through FR-035) verified

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Depends on US1 for task creation but independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Depends on US1 for task creation but independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Depends on US1 for task creation but independently testable
- **User Story 5 (P1)**: Implemented in Foundational phase - Required by all other stories

### Within Each User Story

- Data layer (Task model, Storage) before service layer
- Service layer (TaskService) before UI layer
- UI components (display, input) before console integration
- Core implementation before edge case testing
- Story complete before moving to next priority

### Parallel Opportunities

- **Phase 1**: T003 (README) and T004 (.gitignore) can run in parallel
- **Phase 2**: T005 (exceptions) and T006 (colors) can run in parallel
- **Phase 2**: T020 (display helpers) and T021 (menu display) can run in parallel
- **Phase 3**: T029 (input) and T030 (display) can run in parallel
- **Phase 4**: T051, T052, T053 (all input functions) can run in parallel
- **Phase 6**: T072 (confirmation) can run in parallel with service implementation
- **Phase 7**: T080 (test scenarios) and T089 (README) can run in parallel

---

## Parallel Example: User Story 1

```bash
# Launch parallel tasks for User Story 1:
Task T029: "Create input collection function in src/ui/input.py"
Task T030: "Create task display function in src/ui/display.py"

# These can run simultaneously because they work on different files
# and have no dependencies on each other
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T004)
2. Complete Phase 2: Foundational (T005-T025) - CRITICAL - blocks all stories
3. Complete Phase 3: User Story 1 (T026-T049)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Demo MVP: Users can create and view tasks with color-coded display

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready (T001-T025)
2. Add User Story 1 → Test independently → Demo MVP (T026-T049)
3. Add User Story 2 → Test independently → Demo update functionality (T050-T062)
4. Add User Story 3 → Test independently → Demo completion tracking (T063-T070)
5. Add User Story 4 → Test independently → Demo deletion with confirmation (T071-T079)
6. Polish and final validation → Production ready (T080-T095)

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together (T001-T025)
2. Once Foundational is done:
   - Developer A: User Story 1 (T026-T049)
   - Developer B: User Story 2 (T050-T062) - starts after US1 T026-T028 complete
   - Developer C: User Story 3 (T063-T070) - starts after US1 T026-T028 complete
3. Stories complete and integrate independently
4. Team completes Polish together (T080-T095)

---

## Build Order Rationale

### Stage 1: Foundation (Data Layer) - Phase 2, T007-T019

**Why First**: Task model and storage are the foundation. No business logic or UI can function without the ability to create, store, and retrieve Task objects.

**Components**:
- Task model with all 8 fields and validation
- TaskStorage with dictionary-based O(1) lookup
- Custom exceptions for error handling

**Testing Checkpoint**: Can create Task objects, validate fields, store/retrieve from memory

### Stage 2: Business Logic (Service Layer) - Per User Story

**Why Second**: Business logic depends on data layer but is independent of UI. This separation enables future API wrapping (Phase II).

**Components**:
- TaskService.create_task() - US1
- TaskService.get_all_tasks() - US1
- TaskService.update_task() - US2
- TaskService.mark_complete() - US3
- TaskService.delete_task() - US4

**Testing Checkpoint**: Can perform all CRUD operations programmatically, validation works, errors are caught

### Stage 3: User Interface (UI Layer) - Per User Story

**Why Third**: UI depends on both data and business logic layers. Building it last ensures clean separation.

**Components**:
- Display formatting and colors (display.py)
- Input collection (input.py)
- Console controller and menu (console.py)
- Main application entry point (main.py)

**Testing Checkpoint**: Menu displays correctly, colors work, user can perform all operations, errors display properly

### Stage 4: Integration & Polish - Phase 7

**Why Last**: Integration issues only appear when all components work together.

**Components**:
- Error handling refinement
- User experience improvements
- Edge case handling
- Manual testing execution
- Documentation updates

**Testing Checkpoint**: All acceptance scenarios pass, edge cases handled, zero crashes

---

## Notes

- [P] tasks = different files, no dependencies, can run in parallel
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- No automated tests in Phase I - manual testing only per specification
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Follow bottom-up build order: Data → Service → UI
- US5 (Menu/Navigation) is foundational and implemented in Phase 2
- US1 is the MVP - complete and validate before proceeding to US2-US4

---

**Total Tasks**: 95
**MVP Tasks (Setup + Foundational + US1)**: 49 tasks
**Parallel Opportunities**: 12 tasks marked [P] across all phases
**Manual Test Scenarios**: 24 test tasks (T039-T049, T056-T062, T067-T070, T076-T079)
