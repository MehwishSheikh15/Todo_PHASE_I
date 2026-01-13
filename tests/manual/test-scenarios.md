# Manual Test Scenarios: Console Todo Application - Phase I

**Date**: 2026-01-13
**Feature**: Console Todo Application
**Branch**: 001-console-todo-phase1
**Purpose**: Comprehensive manual testing checklist for Phase I

## Test Environment

- **Python Version**: 3.9 or higher
- **Dependencies**: colorama>=0.4.6
- **Platform**: Windows/macOS/Linux

## Pre-Test Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Navigate to project root: `cd Todo_App`
3. Run application: `python src/main.py`

---

## User Story 1: Create and View Tasks (Priority: P1) - MVP

### Test Scenario 1.1: Create Task with All Fields

**Steps**:
1. Launch application
2. Select option 1 (Add Task)
3. Enter title: "Complete hackathon project"
4. Enter priority: "High"
5. Enter tags: "work, urgent"
6. Enter notes: "Focus on Phase I implementation"

**Expected Result**:
- ✅ Success message displayed in green: "Task #1 created successfully"
- ✅ Application returns to main menu

**Status**: [ ] PASS [ ] FAIL

---

### Test Scenario 1.2: View Task with Color Coding

**Steps**:
1. After creating task from 1.1
2. Select option 4 (View All Tasks)

**Expected Result**:
- ✅ Task #1 displayed with:
  - Title: "Complete hackathon project"
  - Priority: "High" in RED color
  - Status: "Pending"
  - Tags: "work, urgent" in CYAN color
  - Notes: "Focus on Phase I implementation" in GRAY/DIM color
  - Created timestamp displayed

**Status**: [ ] PASS [ ] FAIL

---

### Test Scenario 1.3: View Tasks When None Exist

**Steps**:
1. Launch fresh application (no tasks created)
2. Select option 4 (View All Tasks)

**Expected Result**:
- ✅ Message displayed: "No tasks found."
- ✅ Helpful prompt: "Create your first task by selecting option 1 (Add Task)."

**Status**: [ ] PASS [ ] FAIL

---

## Edge Cases: User Story 1

### Test 1.4: Empty Title Validation

**Steps**:
1. Select option 1 (Add Task)
2. Press Enter without typing title (empty string)
3. Enter priority: "High"

**Expected Result**:
- ✅ Error message in RED: "Task title is required and cannot be empty"
- ✅ Application returns to main menu (no crash)

**Status**: [ ] PASS [ ] FAIL

---

### Test 1.5: Title with 200 Characters (Boundary)

**Steps**:
1. Select option 1 (Add Task)
2. Enter title with exactly 200 characters
3. Enter priority: "Medium"

**Expected Result**:
- ✅ Task created successfully
- ✅ Full title displayed when viewing

**Status**: [ ] PASS [ ] FAIL

---

### Test 1.6: Title with 201 Characters (Exceeds Limit)

**Steps**:
1. Select option 1 (Add Task)
2. Enter title with 201 characters
3. Enter priority: "Low"

**Expected Result**:
- ✅ Error message in RED: "Task title must not exceed 200 characters"
- ✅ Application returns to main menu (no crash)

**Status**: [ ] PASS [ ] FAIL

---

### Test 1.7: Invalid Priority Values

**Steps**:
1. Select option 1 (Add Task)
2. Enter title: "Test task"
3. Enter priority: "Urgent" (invalid)

**Expected Result**:
- ✅ Error message in RED: "Priority must be one of: High, Medium, Low"
- ✅ Application returns to main menu (no crash)

**Status**: [ ] PASS [ ] FAIL

---

### Test 1.8: Case-Insensitive Priority

**Steps**:
1. Create task with priority: "high" (lowercase)
2. Create task with priority: "HIGH" (uppercase)
3. Create task with priority: "HiGh" (mixed case)
4. View all tasks

**Expected Result**:
- ✅ All tasks created successfully
- ✅ All priorities displayed as "High" (normalized to capitalized)

**Status**: [ ] PASS [ ] FAIL

---

### Test 1.9: Tags with Special Characters

**Steps**:
1. Select option 1 (Add Task)
2. Enter title: "Test task"
3. Enter priority: "Medium"
4. Enter tags: "@work, #urgent, task!" (invalid characters)

**Expected Result**:
- ✅ Error message in RED: "Invalid tag '@work': must contain only letters, numbers, hyphens, and underscores"
- ✅ Application returns to main menu (no crash)

**Status**: [ ] PASS [ ] FAIL

---

### Test 1.10: Duplicate Tags

**Steps**:
1. Select option 1 (Add Task)
2. Enter title: "Test task"
3. Enter priority: "Low"
4. Enter tags: "work, work, urgent" (duplicate "work")
5. View task

**Expected Result**:
- ✅ Task created successfully
- ✅ Tags displayed as "work, urgent" (duplicate removed)

**Status**: [ ] PASS [ ] FAIL

---

### Test 1.11: Notes with 1000 Characters (Boundary)

**Steps**:
1. Select option 1 (Add Task)
2. Enter title: "Test task"
3. Enter priority: "Medium"
4. Enter notes with exactly 1000 characters

**Expected Result**:
- ✅ Task created successfully
- ✅ Full notes displayed when viewing

**Status**: [ ] PASS [ ] FAIL

---

### Test 1.12: Notes with 1001 Characters (Exceeds Limit)

**Steps**:
1. Select option 1 (Add Task)
2. Enter title: "Test task"
3. Enter priority: "High"
4. Enter notes with 1001 characters

**Expected Result**:
- ✅ Error message in RED: "Notes must not exceed 1000 characters"
- ✅ Application returns to main menu (no crash)

**Status**: [ ] PASS [ ] FAIL

---

## User Story 2: Update Task Details (Priority: P2)

### Test Scenario 2.1: Update Priority

**Steps**:
1. Create task with priority "Low"
2. Select option 2 (Update Task)
3. Enter task ID: 1
4. Select field: 1 (Title) or 2 (Priority)
5. Enter new priority: "High"

**Expected Result**:
- ✅ Success message: "Task #1 updated successfully"
- ✅ View task shows priority as "High" in RED

**Status**: [ ] PASS [ ] FAIL

---

### Test Scenario 2.2: Update Tags

**Steps**:
1. Create task with tags "work, home"
2. Select option 2 (Update Task)
3. Enter task ID
4. Select field: 3 (Tags)
5. Enter new tags: "work, urgent"

**Expected Result**:
- ✅ Success message displayed
- ✅ View task shows updated tags in CYAN

**Status**: [ ] PASS [ ] FAIL

---

### Test Scenario 2.3: Update Non-Existent Task

**Steps**:
1. Select option 2 (Update Task)
2. Enter task ID: 999 (doesn't exist)

**Expected Result**:
- ✅ Error message in RED: "Task #999 not found"
- ✅ Application returns to main menu (no crash)

**Status**: [ ] PASS [ ] FAIL

---

### Test 2.4: Update with Invalid Task ID Format

**Steps**:
1. Select option 2 (Update Task)
2. Enter task ID: "abc" (non-numeric)

**Expected Result**:
- ✅ Error message in RED: "Task ID must be a valid number"
- ✅ Application returns to main menu (no crash)

**Status**: [ ] PASS [ ] FAIL

---

### Test 2.5: Update with Negative Task ID

**Steps**:
1. Select option 2 (Update Task)
2. Enter task ID: "-5"

**Expected Result**:
- ✅ Error message in RED: "Task ID must be a positive number"
- ✅ Application returns to main menu (no crash)

**Status**: [ ] PASS [ ] FAIL

---

## User Story 3: Mark Tasks Complete (Priority: P3)

### Test Scenario 3.1: Mark Pending Task as Complete

**Steps**:
1. Create task with status "Pending"
2. Select option 5 (Mark Task as Complete)
3. Enter task ID

**Expected Result**:
- ✅ Success message: "Task #X marked as completed"
- ✅ View task shows status as "✅ Completed" in GREEN

**Status**: [ ] PASS [ ] FAIL

---

### Test Scenario 3.2: Mark Already Completed Task

**Steps**:
1. Mark task as complete (from 3.1)
2. Select option 5 again
3. Enter same task ID

**Expected Result**:
- ✅ Info message: "Task #X is already completed"
- ✅ No error, graceful handling (idempotent)

**Status**: [ ] PASS [ ] FAIL

---

### Test Scenario 3.3: Mark Complete with Non-Existent Task

**Steps**:
1. Select option 5 (Mark Task as Complete)
2. Enter task ID: 999 (doesn't exist)

**Expected Result**:
- ✅ Error message in RED: "Task #999 not found"
- ✅ Application returns to main menu (no crash)

**Status**: [ ] PASS [ ] FAIL

---

## User Story 4: Delete Unwanted Tasks (Priority: P4)

### Test Scenario 4.1: Delete Task with Confirmation

**Steps**:
1. Create a task
2. Select option 3 (Delete Task)
3. Enter task ID
4. Confirm with "yes"
5. View all tasks

**Expected Result**:
- ✅ Confirmation prompt displayed in YELLOW
- ✅ Success message: "Task #X deleted successfully"
- ✅ Task no longer appears in task list

**Status**: [ ] PASS [ ] FAIL

---

### Test Scenario 4.2: Cancel Deletion

**Steps**:
1. Create a task
2. Select option 3 (Delete Task)
3. Enter task ID
4. Respond "no" to confirmation
5. View all tasks

**Expected Result**:
- ✅ Message: "Deletion cancelled"
- ✅ Task still appears in task list (not deleted)

**Status**: [ ] PASS [ ] FAIL

---

### Test Scenario 4.3: Delete Non-Existent Task

**Steps**:
1. Select option 3 (Delete Task)
2. Enter task ID: 999 (doesn't exist)

**Expected Result**:
- ✅ Error message in RED: "Task #999 not found"
- ✅ Application returns to main menu (no crash)

**Status**: [ ] PASS [ ] FAIL

---

## User Story 5: Navigate Menu and Exit (Priority: P1)

### Test Scenario 5.1: Menu Display

**Steps**:
1. Launch application

**Expected Result**:
- ✅ Blue-colored header displayed
- ✅ 6 numbered options visible:
  1. Add Task
  2. Update Task
  3. Delete Task
  4. View All Tasks
  5. Mark Task as Complete
  6. Exit
- ✅ Clear prompt for input

**Status**: [ ] PASS [ ] FAIL

---

### Test Scenario 5.2: Invalid Menu Choice

**Steps**:
1. At main menu, enter "9" (invalid)
2. At main menu, enter "abc" (non-numeric)

**Expected Result**:
- ✅ Error message in RED: "Invalid choice. Please select 1-6"
- ✅ Menu re-displayed
- ✅ Application doesn't crash

**Status**: [ ] PASS [ ] FAIL

---

### Test Scenario 5.3: Return to Menu After Operation

**Steps**:
1. Perform any operation (add, view, update, etc.)
2. Observe behavior after operation completes

**Expected Result**:
- ✅ Main menu automatically re-displayed
- ✅ Ready for next operation

**Status**: [ ] PASS [ ] FAIL

---

### Test Scenario 5.4: Clean Exit

**Steps**:
1. At main menu, select option 6 (Exit)

**Expected Result**:
- ✅ Goodbye message displayed
- ✅ Application terminates cleanly
- ✅ No error messages or crashes

**Status**: [ ] PASS [ ] FAIL

---

## Integration Tests

### Test INT-1: Complete Workflow

**Steps**:
1. Launch application
2. Create task (Add Task)
3. View task (View All Tasks)
4. Update task priority (Update Task)
5. Mark task complete (Mark Task as Complete)
6. View updated task
7. Delete task (Delete Task)
8. View empty task list
9. Exit application

**Expected Result**:
- ✅ All operations complete successfully
- ✅ Data consistency maintained throughout
- ✅ No crashes or unexpected errors

**Status**: [ ] PASS [ ] FAIL

---

### Test INT-2: Rapid Sequential Operations

**Steps**:
1. Create 5 tasks rapidly
2. Update all 5 tasks
3. Mark 3 tasks complete
4. Delete 2 tasks
5. View remaining tasks

**Expected Result**:
- ✅ All operations complete successfully
- ✅ Correct number of tasks displayed (3 remaining)
- ✅ Task data accurate and consistent

**Status**: [ ] PASS [ ] FAIL

---

### Test INT-3: Performance with 100+ Tasks

**Steps**:
1. Create 100 tasks
2. View all tasks
3. Measure response time

**Expected Result**:
- ✅ View operation completes in under 1 second
- ✅ All tasks displayed correctly
- ✅ No performance degradation

**Status**: [ ] PASS [ ] FAIL

---

## Cross-Platform Tests

### Test CP-1: Windows Color Support

**Platform**: Windows (PowerShell/CMD)

**Steps**:
1. Run application on Windows
2. Verify all colors display correctly

**Expected Result**:
- ✅ Blue headers visible
- ✅ Red errors visible
- ✅ Green success messages visible
- ✅ Yellow warnings visible
- ✅ Cyan tags visible
- ✅ Gray notes visible

**Status**: [ ] PASS [ ] FAIL

---

### Test CP-2: macOS/Linux Color Support

**Platform**: macOS/Linux Terminal

**Steps**:
1. Run application on macOS or Linux
2. Verify all colors display correctly

**Expected Result**:
- ✅ All colors display as expected
- ✅ No ANSI escape codes visible as text

**Status**: [ ] PASS [ ] FAIL

---

## Error Handling Tests

### Test ERR-1: Zero-Crash Guarantee

**Steps**:
1. Attempt various invalid inputs
2. Try edge cases and boundary conditions
3. Perform unexpected operations

**Expected Result**:
- ✅ Application never crashes
- ✅ All errors handled gracefully
- ✅ Always returns to main menu

**Status**: [ ] PASS [ ] FAIL

---

### Test ERR-2: Actionable Error Messages

**Steps**:
1. Trigger various validation errors
2. Read error messages

**Expected Result**:
- ✅ All error messages clearly explain the problem
- ✅ Error messages suggest how to fix the issue
- ✅ No cryptic or technical error messages

**Status**: [ ] PASS [ ] FAIL

---

## Test Summary

**Total Test Scenarios**: 35+
**Tests Passed**: ___
**Tests Failed**: ___
**Pass Rate**: ___%

**Critical Issues Found**: ___
**Minor Issues Found**: ___

**Overall Status**: [ ] READY FOR PRODUCTION [ ] NEEDS FIXES

---

## Notes

- All tests should be performed on a fresh application instance
- Document any unexpected behavior in the notes section
- Verify color coding on multiple terminal types
- Test with various input lengths and edge cases
- Confirm zero-crash guarantee across all scenarios
