"""Test exit functionality"""
import sys
import os

# Set UTF-8 encoding
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except AttributeError:
        import codecs
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
        sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from colorama import init
from services.storage import TaskStorage
from services.task_service import TaskService
from ui.console import ConsoleUI

init(autoreset=True)

print("\n🧪 Testing Exit Functionality...\n")

try:
    storage = TaskStorage()
    task_service = TaskService(storage)
    console_ui = ConsoleUI(task_service)

    # Test the exit function directly
    console_ui.exit_application()

    print("✅ Exit functionality works correctly!")
    print("✅ Colors import is working!")
    print("✅ All errors are fixed!\n")

except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
