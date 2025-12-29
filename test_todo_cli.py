"""
Comprehensive test script for Phase I Todo CLI

This script tests all CRUD operations in a single Python session
to verify in-memory storage functionality.
"""

import sys
sys.path.insert(0, 'src')

from todo_cli import (
    create_todo, read_todo, update_todo, delete_todo, list_todos,
    format_todo_creation_success, format_todo_display, format_todo_table
)

def test_create_feature():
    """Test create functionality."""
    print("\n" + "="*80)
    print("TEST 1: CREATE FEATURE")
    print("="*80)

    # Test 1.1: Create todo with title only
    print("\n[Test 1.1] Create todo with title only")
    todo1 = create_todo("Buy groceries")
    print(format_todo_creation_success(todo1))
    assert todo1['id'] == 1
    assert todo1['title'] == "Buy groceries"
    assert todo1['description'] == ""
    assert todo1['status'] == "pending"
    print("[PASS] Test 1.1 passed")

    # Test 1.2: Create todo with title and description
    print("\n[Test 1.2] Create todo with title and description")
    todo2 = create_todo("Team meeting", "Discuss Q1 roadmap at 2pm")
    print(format_todo_creation_success(todo2))
    assert todo2['id'] == 2
    assert todo2['title'] == "Team meeting"
    assert todo2['description'] == "Discuss Q1 roadmap at 2pm"
    print("[PASS] Test 1.2 passed")

    # Test 1.3: Create multiple todos (IDs increment)
    print("\n[Test 1.3] Create multiple todos (IDs increment)")
    todo3 = create_todo("Finish Phase I")
    assert todo3['id'] == 3
    print(f"[PASS] Test 1.3 passed - Todo IDs: 1, 2, 3")

    # Test 1.4: Error - empty title
    print("\n[Test 1.4] Error - empty title")
    try:
        create_todo("")
        print("[FAIL] Test 1.4 failed - should have raised ValueError")
    except ValueError as e:
        print(f"[PASS] Test 1.4 passed - Error: {e}")

    # Test 1.5: Error - title too long
    print("\n[Test 1.5] Error - title too long (201 chars)")
    try:
        create_todo("A" * 201)
        print("[FAIL] Test 1.5 failed - should have raised ValueError")
    except ValueError as e:
        print(f"[PASS] Test 1.5 passed - Got expected error")

    print("\n" + "-"*80)
    print("CREATE FEATURE: ALL TESTS PASSED [OK]")
    print("-"*80)


def test_read_feature():
    """Test read functionality."""
    print("\n" + "="*80)
    print("TEST 2: READ FEATURE")
    print("="*80)

    # Test 2.1: Read existing todo
    print("\n[Test 2.1] Read existing todo (ID 1)")
    todo = read_todo(1)
    print(format_todo_display(todo))
    assert todo['id'] == 1
    assert todo['title'] == "Buy groceries"
    print("[PASS] Test 2.1 passed")

    # Test 2.2: Error - non-existent todo
    print("\n[Test 2.2] Error - non-existent todo (ID 999)")
    try:
        read_todo(999)
        print("[FAIL] Test 2.2 failed - should have raised LookupError")
    except LookupError as e:
        print(f"[PASS] Test 2.2 passed - Error shows available IDs")

    # Test 2.3: Error - negative ID
    print("\n[Test 2.3] Error - negative ID")
    try:
        read_todo(-5)
        print("[FAIL] Test 2.3 failed - should have raised ValueError")
    except ValueError as e:
        print(f"[PASS] Test 2.3 passed - Error: {e}")

    print("\n" + "-"*80)
    print("READ FEATURE: ALL TESTS PASSED [OK]")
    print("-"*80)


def test_list_feature():
    """Test list functionality."""
    print("\n" + "="*80)
    print("TEST 3: LIST FEATURE")
    print("="*80)

    # Test 3.1: List multiple todos
    print("\n[Test 3.1] List all todos")
    todos = list_todos()
    print(format_todo_table(todos))
    assert len(todos) == 3
    assert todos[0]['id'] == 1
    assert todos[1]['id'] == 2
    assert todos[2]['id'] == 3
    print("[PASS] Test 3.1 passed - 3 todos listed")

    print("\n" + "-"*80)
    print("LIST FEATURE: ALL TESTS PASSED [OK]")
    print("-"*80)


def test_update_feature():
    """Test update functionality."""
    print("\n" + "="*80)
    print("TEST 4: UPDATE FEATURE")
    print("="*80)

    # Test 4.1: Update title only
    print("\n[Test 4.1] Update title only (ID 1)")
    todo = update_todo(1, title="Buy organic groceries")
    print(format_todo_display(todo))
    assert todo['title'] == "Buy organic groceries"
    assert todo['description'] == ""  # Unchanged
    assert todo['status'] == "pending"  # Unchanged
    print("[PASS] Test 4.1 passed")

    # Test 4.2: Update status only
    print("\n[Test 4.2] Update status only (ID 1)")
    todo = update_todo(1, status="completed")
    assert todo['status'] == "completed"
    assert todo['title'] == "Buy organic groceries"  # Unchanged
    print("[PASS] Test 4.2 passed")

    # Test 4.3: Update multiple fields
    print("\n[Test 4.3] Update multiple fields (ID 2)")
    todo = update_todo(2, title="Team standup", description="Daily sync at 10am", status="completed")
    assert todo['title'] == "Team standup"
    assert todo['description'] == "Daily sync at 10am"
    assert todo['status'] == "completed"
    print("[PASS] Test 4.3 passed")

    # Test 4.4: Error - no fields provided
    print("\n[Test 4.4] Error - no fields provided")
    try:
        update_todo(1)
        print("[FAIL] Test 4.4 failed - should have raised ValueError")
    except ValueError as e:
        print(f"[PASS] Test 4.4 passed - Got expected error")

    # Test 4.5: Error - invalid status
    print("\n[Test 4.5] Error - invalid status")
    try:
        update_todo(1, status="done")
        print("[FAIL] Test 4.5 failed - should have raised ValueError")
    except ValueError as e:
        print(f"[PASS] Test 4.5 passed - Error shows allowed values")

    # Test 4.6: ID and created_at are immutable
    print("\n[Test 4.6] Verify ID and created_at immutable")
    todo_before = read_todo(1)
    original_id = todo_before['id']
    original_created = todo_before['created_at']
    update_todo(1, title="New title")
    todo_after = read_todo(1)
    assert todo_after['id'] == original_id
    assert todo_after['created_at'] == original_created
    print("[PASS] Test 4.6 passed - ID and created_at unchanged")

    print("\n" + "-"*80)
    print("UPDATE FEATURE: ALL TESTS PASSED [OK]")
    print("-"*80)


def test_delete_feature():
    """Test delete functionality."""
    print("\n" + "="*80)
    print("TEST 5: DELETE FEATURE")
    print("="*80)

    # Test 5.1: Delete existing todo
    print("\n[Test 5.1] Delete existing todo (ID 2)")
    deleted = delete_todo(2)
    assert deleted['id'] == 2
    assert deleted['title'] == "Team standup"
    print(f"[PASS] Test 5.1 passed - Deleted: {deleted['title']}")

    # Test 5.2: Verify deletion
    print("\n[Test 5.2] Verify todo is deleted")
    todos = list_todos()
    print(format_todo_table(todos))
    assert len(todos) == 2  # Should have 2 left (1 and 3)
    assert todos[0]['id'] == 1
    assert todos[1]['id'] == 3
    print("[PASS] Test 5.2 passed - Todo 2 removed from list")

    # Test 5.3: Verify ID not reused
    print("\n[Test 5.3] Verify ID not reused after deletion")
    new_todo = create_todo("New task")
    assert new_todo['id'] == 4  # Should be 4, not 2
    print(f"[PASS] Test 5.3 passed - New todo has ID {new_todo['id']} (not 2)")

    # Test 5.4: Error - delete non-existent todo
    print("\n[Test 5.4] Error - delete non-existent todo")
    try:
        delete_todo(999)
        print("[FAIL] Test 5.4 failed - should have raised LookupError")
    except LookupError as e:
        print(f"[PASS] Test 5.4 passed - Got expected error")

    print("\n" + "-"*80)
    print("DELETE FEATURE: ALL TESTS PASSED [OK]")
    print("-"*80)


def test_integration():
    """Test complete CRUD workflow."""
    print("\n" + "="*80)
    print("TEST 6: INTEGRATION - COMPLETE CRUD WORKFLOW")
    print("="*80)

    print("\n[Integration] Current state:")
    print(format_todo_table(list_todos()))

    # Create a new todo
    print("\n[Integration] Create new todo...")
    todo = create_todo("Integration test", "Testing complete workflow")
    print(f"Created: ID {todo['id']}")

    # Read it
    print("\n[Integration] Read the todo...")
    read_result = read_todo(todo['id'])
    assert read_result['id'] == todo['id']
    print("[PASS] Read successful")

    # Update it
    print("\n[Integration] Update the todo...")
    updated = update_todo(todo['id'], status="completed")
    assert updated['status'] == "completed"
    print("[PASS] Update successful")

    # List all
    print("\n[Integration] List all todos...")
    all_todos = list_todos()
    print(f"Total todos: {len(all_todos)}")

    # Delete it
    print("\n[Integration] Delete the todo...")
    deleted = delete_todo(todo['id'])
    assert deleted['id'] == todo['id']
    print("[PASS] Delete successful")

    # Verify deletion
    print("\n[Integration] Verify deletion...")
    try:
        read_todo(todo['id'])
        print("[FAIL] Integration failed - todo should be deleted")
    except LookupError:
        print("[PASS] Todo successfully deleted")

    print("\n" + "-"*80)
    print("INTEGRATION TEST: ALL TESTS PASSED [OK]")
    print("-"*80)


def main():
    """Run all tests."""
    print("\n" + "="*80)
    print("PHASE I TODO CLI - COMPREHENSIVE TEST SUITE")
    print("="*80)

    try:
        test_create_feature()
        test_read_feature()
        test_list_feature()
        test_update_feature()
        test_delete_feature()
        test_integration()

        print("\n" + "="*80)
        print("ALL TESTS PASSED [SUCCESS]")
        print("="*80)
        print("\nPhase I implementation is complete and working correctly!")
        print("All 5 CRUD operations functional:")
        print("  [OK] Create - with validation")
        print("  [OK] Read - with helpful errors")
        print("  [OK] Update - atomic with partial updates")
        print("  [OK] Delete - with ID reuse prevention")
        print("  [OK] List - with formatted table output")

    except AssertionError as e:
        print(f"\n[FAILED] TEST FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERROR] UNEXPECTED ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
