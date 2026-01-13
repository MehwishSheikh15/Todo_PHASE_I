"""
Quick Test Script for Todo CLI Application

This script tests all core operations to ensure they work correctly.
Run this to verify the application is functioning properly.
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Set UTF-8 encoding for Windows
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except AttributeError:
        import codecs
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
        sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

from colorama import init
from services.storage import TaskStorage
from services.task_service import TaskService
from models.exceptions import ValidationError, TaskNotFoundError

# Initialize colorama
init(autoreset=True)

def test_all_operations():
    """Test all CRUD operations."""
    print("\n" + "="*60)
    print("🧪 TESTING TODO CLI APPLICATION")
    print("="*60 + "\n")

    # Initialize services
    storage = TaskStorage()
    service = TaskService(storage)

    # Test 1: Create Task
    print("✅ Test 1: Creating a task...")
    try:
        result = service.create_task(
            title="Test Task 1",
            priority="High",
            tags="test, demo",
            notes="This is a test task"
        )
        print(f"   ✓ Task created: {result['message']}")
        task_id = result['task_id']
    except Exception as e:
        print(f"   ✗ Failed: {e}")
        return False

    # Test 2: View All Tasks
    print("\n✅ Test 2: Viewing all tasks...")
    try:
        tasks = service.get_all_tasks()
        print(f"   ✓ Found {len(tasks)} task(s)")
        if len(tasks) > 0:
            print(f"   ✓ Task details: {tasks[0].title}, Priority: {tasks[0].priority}")
    except Exception as e:
        print(f"   ✗ Failed: {e}")
        return False

    # Test 3: Update Task
    print("\n✅ Test 3: Updating task priority...")
    try:
        result = service.update_task(task_id, "priority", "Low")
        print(f"   ✓ {result['message']}")
    except Exception as e:
        print(f"   ✗ Failed: {e}")
        return False

    # Test 4: Mark Complete
    print("\n✅ Test 4: Marking task as complete...")
    try:
        result = service.mark_complete(task_id)
        print(f"   ✓ {result['message']}")
    except Exception as e:
        print(f"   ✗ Failed: {e}")
        return False

    # Test 5: Create Another Task
    print("\n✅ Test 5: Creating another task...")
    try:
        result = service.create_task(
            title="Test Task 2",
            priority="Medium",
            tags="demo",
            notes="Second test task"
        )
        print(f"   ✓ Task created: {result['message']}")
        task_id_2 = result['task_id']
    except Exception as e:
        print(f"   ✗ Failed: {e}")
        return False

    # Test 6: Delete Task
    print("\n✅ Test 6: Deleting a task...")
    try:
        result = service.delete_task(task_id_2)
        print(f"   ✓ {result['message']}")
    except Exception as e:
        print(f"   ✗ Failed: {e}")
        return False

    # Test 7: Validation Error
    print("\n✅ Test 7: Testing validation (empty title)...")
    try:
        service.create_task(title="", priority="High")
        print("   ✗ Validation should have failed!")
        return False
    except ValidationError as e:
        print(f"   ✓ Validation working: {e}")

    # Test 8: Task Not Found Error
    print("\n✅ Test 8: Testing error handling (non-existent task)...")
    try:
        service.delete_task(999)
        print("   ✗ Should have raised TaskNotFoundError!")
        return False
    except TaskNotFoundError as e:
        print(f"   ✓ Error handling working: {e}")

    print("\n" + "="*60)
    print("🎉 ALL TESTS PASSED!")
    print("="*60 + "\n")

    print("✨ Your Todo CLI Application is working perfectly!")
    print("   Run: python src/main.py")
    print()

    return True

if __name__ == "__main__":
    success = test_all_operations()
    sys.exit(0 if success else 1)
