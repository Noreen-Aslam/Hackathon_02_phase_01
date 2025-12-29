# Feature Specification: Delete Todo

**Feature ID**: F-P1-004
**Phase**: I - In-Memory Python CLI
**Feature**: Delete Todo by ID
**Priority**: Critical (Core CRUD operation)

---

## 1. Feature Overview

### Purpose
Enable users to permanently remove todo items from the list by ID.

### User Value
- Remove completed tasks to declutter list
- Delete cancelled or irrelevant todos
- Fix mistakes (accidentally created todos)
- Maintain clean, current todo list

### Success Criteria
- User can delete any todo by its ID
- Deleted todos are permanently removed
- ID is never reused after deletion
- Clear confirmation message after deletion
- Non-existent IDs produce helpful error messages

---

## 2. Functional Requirements

### FR-001: Command Structure

**Requirement**: Users shall delete todos using a clear command-line interface.

**Command Format**:
```bash
python todo_cli.py delete <id>
```

**Examples**:
```bash
python todo_cli.py delete 1
python todo_cli.py delete 5
python todo_cli.py delete 42
```

**Acceptance Criteria**:
- [ ] Command follows format: `delete <id>`
- [ ] ID is required positional argument
- [ ] ID must be a positive integer
- [ ] Command parsing uses argparse

---

### FR-002: ID Validation and Lookup

**Requirement**: System shall validate ID and locate todo before deleting.

**Validation**:
- ID must be positive integer (same as read/update operations)
- Todo with ID must exist

**Lookup Logic**:
```python
def find_todo_by_id(todo_id: int) -> dict[str, Any] | None:
    for todo in todos:
        if todo['id'] == todo_id:
            return todo
    return None
```

**Acceptance Criteria**:
- [ ] ID validated before lookup (positive integer)
- [ ] Non-existent ID produces helpful error
- [ ] Error shows available IDs (consistent with read/update)

---

### FR-003: Deletion Operation

**Requirement**: System shall permanently remove todo from the in-memory list.

**Deletion Logic**:
```python
def delete_todo(todo_id: int) -> dict[str, Any]:
    """Delete a todo by ID.

    Args:
        todo_id: The ID of the todo to delete

    Returns:
        The deleted todo dictionary

    Raises:
        ValueError: If todo_id invalid
        LookupError: If todo not found
    """
    # Find todo
    todo_to_delete = find_todo_by_id(todo_id)
    if not todo_to_delete:
        raise LookupError(f"Todo #{todo_id} not found")

    # Remove from list
    todos.remove(todo_to_delete)

    return todo_to_delete
```

**Behavior**:
- Todo removed from in-memory list
- Deletion is permanent (no undo in Phase I)
- Deleted todo returned for confirmation display

**Acceptance Criteria**:
- [ ] Todo removed from list
- [ ] Deleted todo not findable in subsequent operations
- [ ] List length decreases by 1
- [ ] Deletion is permanent

---

### FR-004: ID Reuse Prevention

**Requirement**: Deleted todo IDs shall never be reused.

**Behavior**:
- ID generation always uses max(existing_ids) + 1
- Even after deletion, new todos get next sequential ID
- Gaps in ID sequence are normal and expected

**Example Sequence**:
```bash
# Create todos 1, 2, 3
python todo_cli.py create "Todo 1"  # ID: 1
python todo_cli.py create "Todo 2"  # ID: 2
python todo_cli.py create "Todo 3"  # ID: 3

# Delete todo 2
python todo_cli.py delete 2

# Create new todo
python todo_cli.py create "Todo 4"  # ID: 4 (not 2!)

# List shows: 1, 3, 4
```

**Rationale**:
- Prevents confusion (ID 2 refers to different todos at different times)
- Maintains data integrity
- Simplifies ID generation logic
- Consistent with database auto-increment behavior

**Acceptance Criteria**:
- [ ] After deleting ID 2, next todo is ID 4 (or higher)
- [ ] IDs never reused
- [ ] Gaps in sequence allowed and expected

---

### FR-005: Success Feedback

**Requirement**: System shall provide clear confirmation after successful deletion.

**Output Format**:
```
✓ Todo deleted successfully!

Deleted Todo:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ID: {id}
Title: {title}
Description: {description or "(no description)"}
Status: {status}
Created: {created_at}
```

**Example Output**:
```
✓ Todo deleted successfully!

Deleted Todo:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ID: 1
Title: Buy groceries
Description: Milk, eggs, bread from Whole Foods
Status: completed
Created: 2025-12-29T10:30:45
```

**Rationale**:
- Shows what was deleted (allows user to verify)
- Provides "last chance" review before permanent deletion
- Helps catch accidental deletions
- Professional UX pattern

**Acceptance Criteria**:
- [ ] Success message includes checkmark symbol
- [ ] Deleted todo details displayed
- [ ] Format matches read operation
- [ ] User sees what was removed

---

## 3. Error Handling

### Error Scenarios

**E-001: Missing ID Argument**

**Scenario**: User runs delete without ID
```bash
python todo_cli.py delete
```

**Expected Behavior**:
- argparse shows usage help
- Error message: "the following arguments are required: id"
- Exit code: 2

---

**E-002: Invalid ID Type**

**Scenario**: User provides non-numeric ID
```bash
python todo_cli.py delete abc
python todo_cli.py delete "hello"
```

**Expected Behavior**:
- Error message: "Error: ID must be a positive integer (got: abc)"
- No lookup or deletion attempted
- Exit code: 1

---

**E-003: Invalid ID Value**

**Scenario**: User provides negative or zero ID
```bash
python todo_cli.py delete -5
python todo_cli.py delete 0
```

**Expected Behavior**:
- Error message: "Error: ID must be a positive integer (got: {value})"
- No lookup or deletion attempted
- Exit code: 1

---

**E-004: Todo Not Found**

**Scenario**: User provides valid ID that doesn't exist
```bash
python todo_cli.py delete 999
# When only todos 1-5 exist
```

**Expected Behavior**:
```
Error: Todo #999 not found

Available todos: 1, 2, 3, 4, 5

Use 'python todo_cli.py list' to see all todos.
```

**Empty List Scenario**:
```bash
python todo_cli.py delete 1
# When no todos exist
```

**Expected Behavior**:
```
Error: Todo #1 not found

No todos exist yet.

Use 'python todo_cli.py create <title>' to create your first todo.
```

**Acceptance Criteria**:
- [ ] "Not found" error shows requested ID
- [ ] Available IDs listed (if any exist)
- [ ] Helpful suggestion provided
- [ ] Empty list case handled gracefully
- [ ] Consistent with read/update error handling

---

## 4. Non-Functional Requirements

### NFR-001: Performance

**Requirement**: Deletion operation shall complete in < 50ms.

**Rationale**: Delete operations must be instant.

**Acceptance Criteria**:
- [ ] Deletion completes in < 50ms
- [ ] No noticeable delay

---

### NFR-002: Safety

**Requirement**: Deletion shall be intentional and confirmed.

**Safety Measures**:
- ID is required (prevents accidental batch deletion)
- Deleted todo details shown (user can verify)
- Clear success message confirms deletion

**Out of Scope for Phase I**:
- Confirmation prompt ("Are you sure?")
- Soft delete (mark as deleted but keep in list)
- Undo/trash functionality

**Rationale for No Confirmation Prompt**:
- In-memory data (session-scoped, low risk)
- CLI tool (users are deliberate)
- Deleted todo shown (provides verification)
- Can be added in Phase II if needed

**Acceptance Criteria**:
- [ ] ID must be explicitly provided
- [ ] Deleted todo details shown
- [ ] Clear confirmation message

---

### NFR-003: Code Quality

**Requirement**: Implementation shall follow Python best practices.

**Example Function**:
```python
def delete_todo(todo_id: int) -> dict[str, Any]:
    """Delete a todo by ID.

    Args:
        todo_id: The ID of the todo to delete

    Returns:
        The deleted todo dictionary (for confirmation display)

    Raises:
        ValueError: If todo_id is not a positive integer
        LookupError: If todo with given ID doesn't exist
    """
```

**Acceptance Criteria**:
- [ ] Type hints on all functions
- [ ] Google-style docstrings
- [ ] PEP 8 compliance
- [ ] Proper exception handling

---

## 5. Dependencies

### Internal Dependencies
- **Depends on**: F-P1-001 (Create Todo)
  - Uses same data structure
  - Requires todos to exist before deleting
- **Depends on**: F-P1-002 (Read Todo)
  - Uses same ID lookup logic
  - Uses same error handling for not found

### External Dependencies
- Python standard library: `argparse`

---

## 6. Acceptance Criteria

### Definition of Done

**Feature is complete when**:

- [ ] Command `delete <id>` works correctly
- [ ] Valid IDs delete corresponding todo
- [ ] Deleted todos removed from list
- [ ] Deleted todo details displayed in confirmation
- [ ] Invalid IDs show helpful error messages
- [ ] Non-existent IDs show available IDs
- [ ] Empty list case handled gracefully
- [ ] Deleted IDs never reused
- [ ] All error scenarios handled
- [ ] Code has type hints and docstrings
- [ ] Code follows PEP 8
- [ ] Manual testing demonstrates all scenarios
- [ ] Task IDs referenced in code comments

---

## 7. Testing Scenarios

### Test Case 1: Delete Existing Todo
**Setup**: Create todos 1, 2, 3
**Input**: `python todo_cli.py delete 2`
**Expected**:
- Todo #2 deleted from list
- Success message with deleted todo details
- List now contains only IDs 1, 3
- Subsequent `list` command shows 1, 3

---

### Test Case 2: Delete and Verify ID Not Reused
**Setup**: Create todos 1, 2, 3
**Input**:
1. `python todo_cli.py delete 2`
2. `python todo_cli.py create "New todo"`

**Expected**:
- Todo #2 deleted
- New todo has ID 4 (not 2)
- List shows IDs: 1, 3, 4

---

### Test Case 3: Delete Non-Existent Todo
**Setup**: Todos exist with IDs 1, 2, 3
**Input**: `python todo_cli.py delete 999`
**Expected**:
- Error: "Todo #999 not found"
- Available IDs: 1, 2, 3
- No deletion performed

---

### Test Case 4: Delete from Empty List
**Setup**: No todos exist
**Input**: `python todo_cli.py delete 1`
**Expected**:
- Error: "Todo #1 not found"
- Message: "No todos exist yet"
- Suggestion to create first todo

---

### Test Case 5: Invalid ID Type
**Input**: `python todo_cli.py delete abc`
**Expected**:
- Error: "ID must be a positive integer (got: abc)"
- No deletion attempted
- Exit code: 1

---

### Test Case 6: Negative ID
**Input**: `python todo_cli.py delete -5`
**Expected**:
- Error: "ID must be a positive integer (got: -5)"
- No deletion attempted

---

### Test Case 7: Delete All Todos
**Setup**: Todos exist with IDs 1, 2, 3
**Input**:
1. `python todo_cli.py delete 1`
2. `python todo_cli.py delete 2`
3. `python todo_cli.py delete 3`

**Expected**:
- All todos deleted successfully
- List is now empty
- Next created todo has ID 4

---

### Test Case 8: Delete Last Remaining Todo
**Setup**: Only todo #5 exists
**Input**: `python todo_cli.py delete 5`
**Expected**:
- Todo #5 deleted
- List is empty
- Next created todo has ID 6

---

### Test Case 9: Verify Deletion is Permanent
**Setup**: Delete todo #2
**Input**:
1. `python todo_cli.py delete 2`
2. `python todo_cli.py read 2`

**Expected**:
- Delete succeeds
- Read fails with "Todo #2 not found"

---

### Test Case 10: Delete Todo with Long Description
**Setup**: Todo with 500-character description
**Input**: `python todo_cli.py delete <id>`
**Expected**:
- Deletion succeeds
- Full description shown in confirmation
- Readable formatting maintained

---

## 8. Future Considerations (Out of Scope for Phase I)

- **Confirmation Prompt**: "Are you sure you want to delete this todo? (y/n)"
- **Soft Delete**: Mark as deleted but keep in database (Phase II)
- **Trash/Undo**: Move to trash, allow recovery within session
- **Bulk Delete**: Delete multiple IDs or by criteria (e.g., all completed)
- **Archive**: Move completed todos to archive instead of deleting
- **Cascade Delete**: Delete related entities (future: subtasks, attachments)

**Note**: These features may be considered in Phase II or later.

---

**Version**: 1.0
**Status**: Draft - Awaiting Approval
**Last Updated**: 2025-12-29
**Related Specs**: F-P1-001 (Create), F-P1-002 (Read), F-P1-003 (Update), F-P1-005 (List)
