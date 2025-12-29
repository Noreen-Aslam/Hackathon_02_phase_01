# Feature Specification: Update Todo

**Feature ID**: F-P1-003
**Phase**: I - In-Memory Python CLI
**Feature**: Update Todo (Title, Description, Status)
**Priority**: Critical (Core CRUD operation)

---

## 1. Feature Overview

### Purpose
Enable users to modify existing todo items - updating title, description, or status.

### User Value
- Fix typos or refine task descriptions
- Change task titles as requirements evolve
- Mark tasks as completed or cancelled
- Keep todo list current and accurate

### Success Criteria
- User can update todo title by ID
- User can update todo description by ID
- User can update todo status by ID
- Multiple fields can be updated simultaneously
- Changes are immediately reflected
- Original todo fields remain if not updated

---

## 2. Functional Requirements

### FR-001: Command Structure

**Requirement**: Users shall update todos using a clear command-line interface.

**Command Format**:
```bash
python todo_cli.py update <id> [--title <new_title>] [--description <new_description>] [--status <new_status>]
```

**Examples**:
```bash
# Update title only
python todo_cli.py update 1 --title "Buy organic groceries"

# Update description only
python todo_cli.py update 1 --description "Milk, eggs, bread from Trader Joe's"

# Update status only
python todo_cli.py update 1 --status completed

# Update multiple fields
python todo_cli.py update 1 --title "Buy groceries" --status completed

# Update all fields
python todo_cli.py update 1 --title "Buy groceries" --description "All done!" --status completed
```

**Acceptance Criteria**:
- [ ] Command follows format: `update <id> [--title] [--description] [--status]`
- [ ] ID is required positional argument
- [ ] At least one update flag must be provided
- [ ] Multiple flags can be combined
- [ ] Command parsing uses argparse

---

### FR-002: ID Validation and Lookup

**Requirement**: System shall validate ID and locate todo before updating.

**Validation**:
- ID must be positive integer (same as read operation)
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
- [ ] Error shows available IDs (same as read operation)

---

### FR-003: Title Update

**Requirement**: Users shall be able to update the title of a todo.

**Update Behavior**:
- Replace existing title with new title
- Apply same validation as create (1-200 characters, non-empty)
- Trim leading/trailing whitespace

**Validation**:
- Title cannot be empty after trimming
- Title must be ≤ 200 characters
- Error messages same as create operation

**Example**:
```bash
# Before: title = "Buy milk"
python todo_cli.py update 1 --title "Buy organic milk"
# After: title = "Buy organic milk"
```

**Acceptance Criteria**:
- [ ] Title updated when --title flag provided
- [ ] Empty title rejected
- [ ] Title > 200 chars rejected
- [ ] Whitespace trimmed
- [ ] Title preserved if --title not provided

---

### FR-004: Description Update

**Requirement**: Users shall be able to update the description of a todo.

**Update Behavior**:
- Replace existing description with new description
- Apply same validation as create (max 1000 characters)
- Trim leading/trailing whitespace
- Allow empty string to clear description

**Validation**:
- Description must be ≤ 1000 characters
- Empty string is valid (clears description)

**Examples**:
```bash
# Add description
python todo_cli.py update 1 --description "From Whole Foods, before 5pm"

# Update description
python todo_cli.py update 1 --description "From Trader Joe's instead"

# Clear description
python todo_cli.py update 1 --description ""
```

**Acceptance Criteria**:
- [ ] Description updated when --description flag provided
- [ ] Description > 1000 chars rejected
- [ ] Empty string clears description
- [ ] Whitespace trimmed
- [ ] Description preserved if --description not provided

---

### FR-005: Status Update

**Requirement**: Users shall be able to update the status of a todo.

**Valid Status Values**:
- `pending` - Todo not yet started or in progress
- `completed` - Todo finished successfully
- `cancelled` - Todo abandoned or no longer relevant

**Update Behavior**:
- Replace existing status with new status
- Status must be one of the three valid values
- Case-sensitive validation

**Validation**:
- Status must be exactly: `pending`, `completed`, or `cancelled`
- Invalid status shows error with allowed values

**Error Message** (invalid status):
```
Error: Invalid status '{input}'

Allowed values: pending, completed, cancelled
```

**Examples**:
```bash
# Mark as completed
python todo_cli.py update 1 --status completed

# Mark as cancelled
python todo_cli.py update 1 --status cancelled

# Mark as pending (revert)
python todo_cli.py update 1 --status pending

# Invalid status
python todo_cli.py update 1 --status done
# Error: Invalid status 'done'. Allowed values: pending, completed, cancelled
```

**Acceptance Criteria**:
- [ ] Status updated when --status flag provided
- [ ] Only valid statuses accepted
- [ ] Invalid status shows error with allowed values
- [ ] Case-sensitive validation
- [ ] Status preserved if --status not provided

---

### FR-006: Partial Updates

**Requirement**: System shall support updating only specified fields.

**Partial Update Behavior**:
- Only fields with provided flags are updated
- Other fields remain unchanged
- At least one flag must be provided

**Examples**:
```bash
# Todo before: {id: 1, title: "Buy milk", description: "From Whole Foods", status: "pending"}

# Update only title
python todo_cli.py update 1 --title "Buy organic milk"
# After: {id: 1, title: "Buy organic milk", description: "From Whole Foods", status: "pending"}

# Update only status
python todo_cli.py update 1 --status completed
# After: {id: 1, title: "Buy organic milk", description: "From Whole Foods", status: "completed"}
```

**Acceptance Criteria**:
- [ ] Only specified fields updated
- [ ] Other fields unchanged
- [ ] Multiple fields can be updated together
- [ ] At least one flag required (error if no flags)

---

### FR-007: Update Validation (No Flags)

**Requirement**: System shall require at least one update flag.

**Error Scenario**:
```bash
python todo_cli.py update 1
```

**Expected Behavior**:
```
Error: At least one field must be updated

Usage: python todo_cli.py update <id> [--title TITLE] [--description DESC] [--status STATUS]

Provide at least one of: --title, --description, --status
```

**Acceptance Criteria**:
- [ ] Error shown if no update flags provided
- [ ] Error message shows proper usage
- [ ] Exit code: 1

---

### FR-008: Immutable Fields

**Requirement**: Certain todo fields shall not be modifiable via update.

**Immutable Fields**:
- `id` - Never changes
- `created_at` - Timestamp of creation, never changes

**Behavior**:
- These fields cannot be updated
- No flags provided for these fields
- They remain constant throughout todo lifecycle

**Acceptance Criteria**:
- [ ] ID never changes through update operation
- [ ] created_at never changes through update operation
- [ ] No --id or --created-at flags exist

---

### FR-009: Success Feedback

**Requirement**: System shall provide clear confirmation after successful update.

**Output Format**:
```
✓ Todo updated successfully!

Todo #{id}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Title: {title}
Description: {description or "(no description)"}
Status: {status}
Created: {created_at}
```

**Example Output**:
```
✓ Todo updated successfully!

Todo #1
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Title: Buy organic groceries
Description: Milk, eggs, bread from Trader Joe's
Status: completed
Created: 2025-12-29T10:30:45
```

**Acceptance Criteria**:
- [ ] Success message includes checkmark symbol
- [ ] Updated todo displayed with all fields
- [ ] Format matches read operation
- [ ] User sees final state after updates

---

## 3. Error Handling

### Error Scenarios

**E-001: Missing ID Argument**

**Scenario**: User runs update without ID
```bash
python todo_cli.py update
```

**Expected Behavior**:
- argparse shows usage help
- Error message: "the following arguments are required: id"
- Exit code: 2

---

**E-002: Invalid ID Type**

**Scenario**: User provides non-numeric ID
```bash
python todo_cli.py update abc --title "New title"
```

**Expected Behavior**:
- Error message: "Error: ID must be a positive integer (got: abc)"
- No lookup or update attempted
- Exit code: 1

---

**E-003: Todo Not Found**

**Scenario**: User provides valid ID that doesn't exist
```bash
python todo_cli.py update 999 --title "New title"
# When only todos 1-5 exist
```

**Expected Behavior**:
```
Error: Todo #999 not found

Available todos: 1, 2, 3, 4, 5

Use 'python todo_cli.py list' to see all todos.
```

**Acceptance Criteria**:
- [ ] Same error handling as read operation
- [ ] Shows available IDs
- [ ] Helpful suggestion provided

---

**E-004: No Update Flags Provided**

**Scenario**: User provides ID but no update flags
```bash
python todo_cli.py update 1
```

**Expected Behavior**:
```
Error: At least one field must be updated

Usage: python todo_cli.py update <id> [--title TITLE] [--description DESC] [--status STATUS]

Provide at least one of: --title, --description, --status
```

---

**E-005: Empty Title**

**Scenario**: User tries to set title to empty string
```bash
python todo_cli.py update 1 --title ""
python todo_cli.py update 1 --title "   "
```

**Expected Behavior**:
- Error: "Error: Title is required and cannot be empty"
- No update performed
- Exit code: 1

---

**E-006: Title Too Long**

**Scenario**: User provides title > 200 characters
```bash
python todo_cli.py update 1 --title "{"A" * 201}"
```

**Expected Behavior**:
- Error: "Error: Title must be 200 characters or less (got: 201)"
- No update performed
- Exit code: 1

---

**E-007: Description Too Long**

**Scenario**: User provides description > 1000 characters
```bash
python todo_cli.py update 1 --description "{"A" * 1001}"
```

**Expected Behavior**:
- Error: "Error: Description must be 1000 characters or less (got: 1001)"
- No update performed
- Exit code: 1

---

**E-008: Invalid Status**

**Scenario**: User provides status not in allowed list
```bash
python todo_cli.py update 1 --status done
python todo_cli.py update 1 --status COMPLETED
python todo_cli.py update 1 --status in-progress
```

**Expected Behavior**:
```
Error: Invalid status '{input}'

Allowed values: pending, completed, cancelled
```

**Acceptance Criteria**:
- [ ] Only exact matches accepted (case-sensitive)
- [ ] Error shows what was provided
- [ ] Error lists all valid options
- [ ] No update performed

---

## 4. Non-Functional Requirements

### NFR-001: Performance

**Requirement**: Update operation shall complete in < 100ms.

**Acceptance Criteria**:
- [ ] Update completes in < 100ms
- [ ] No noticeable delay

---

### NFR-002: Atomicity

**Requirement**: Updates shall be atomic (all or nothing).

**Behavior**:
- If any validation fails, no fields are updated
- Todo remains in original state on error
- Multiple field updates succeed or fail together

**Example**:
```bash
# This should fail entirely (invalid status)
python todo_cli.py update 1 --title "Valid title" --status invalid_status

# Result: Neither title nor status updated (atomic failure)
```

**Acceptance Criteria**:
- [ ] Validation happens before any updates
- [ ] Failed validation prevents all updates
- [ ] Todo state unchanged on error

---

### NFR-003: Code Quality

**Requirement**: Implementation shall follow Python best practices.

**Example Function**:
```python
def update_todo(
    todo_id: int,
    title: str | None = None,
    description: str | None = None,
    status: str | None = None
) -> dict[str, Any]:
    """Update a todo item.

    Args:
        todo_id: The ID of the todo to update
        title: New title (optional)
        description: New description (optional)
        status: New status (optional)

    Returns:
        The updated todo dictionary

    Raises:
        ValueError: If validations fail
        LookupError: If todo not found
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
  - Uses same validation rules for title/description
- **Depends on**: F-P1-002 (Read Todo)
  - Uses same ID lookup logic
  - Uses same error handling for not found

### External Dependencies
- Python standard library: `argparse`

---

## 6. Acceptance Criteria

### Definition of Done

**Feature is complete when**:

- [ ] Command `update <id> [flags]` works correctly
- [ ] Title can be updated independently
- [ ] Description can be updated independently
- [ ] Status can be updated independently
- [ ] Multiple fields can be updated together
- [ ] At least one flag required (error if none)
- [ ] All validation rules enforced
- [ ] Validation happens before updates (atomic)
- [ ] Immutable fields (id, created_at) never change
- [ ] Success message displays updated todo
- [ ] All error scenarios handled
- [ ] Code has type hints and docstrings
- [ ] Code follows PEP 8
- [ ] Manual testing demonstrates all scenarios
- [ ] Task IDs referenced in code comments

---

## 7. Testing Scenarios

### Test Case 1: Update Title Only
**Setup**: Todo exists with ID 1
**Input**: `python todo_cli.py update 1 --title "New title"`
**Expected**:
- Title updated to "New title"
- Description and status unchanged
- Success message shows updated todo

---

### Test Case 2: Update Description Only
**Setup**: Todo exists with ID 1
**Input**: `python todo_cli.py update 1 --description "New description"`
**Expected**:
- Description updated
- Title and status unchanged

---

### Test Case 3: Update Status Only
**Setup**: Todo exists with ID 1, status "pending"
**Input**: `python todo_cli.py update 1 --status completed`
**Expected**:
- Status updated to "completed"
- Title and description unchanged

---

### Test Case 4: Update Multiple Fields
**Setup**: Todo exists with ID 1
**Input**: `python todo_cli.py update 1 --title "New title" --status completed`
**Expected**:
- Title updated to "New title"
- Status updated to "completed"
- Description unchanged

---

### Test Case 5: Update All Fields
**Setup**: Todo exists with ID 1
**Input**: `python todo_cli.py update 1 --title "Title" --description "Desc" --status completed`
**Expected**:
- All three fields updated
- ID and created_at unchanged

---

### Test Case 6: Clear Description
**Setup**: Todo exists with description
**Input**: `python todo_cli.py update 1 --description ""`
**Expected**:
- Description set to empty string
- Display shows "(no description)"

---

### Test Case 7: No Flags Provided
**Input**: `python todo_cli.py update 1`
**Expected**:
- Error: "At least one field must be updated"
- Usage help shown

---

### Test Case 8: Invalid Status
**Input**: `python todo_cli.py update 1 --status done`
**Expected**:
- Error: "Invalid status 'done'"
- Shows allowed values
- No update performed

---

### Test Case 9: Update Non-Existent Todo
**Input**: `python todo_cli.py update 999 --title "Title"`
**Expected**:
- Error: "Todo #999 not found"
- Shows available IDs

---

### Test Case 10: Empty Title Update
**Input**: `python todo_cli.py update 1 --title ""`
**Expected**:
- Error: "Title is required and cannot be empty"
- No update performed

---

### Test Case 11: Atomic Failure
**Input**: `python todo_cli.py update 1 --title "Valid" --status invalid_status`
**Expected**:
- Error about invalid status
- Neither title nor status updated
- Todo remains in original state

---

### Test Case 12: ID and Created_at Immutable
**Setup**: Todo has id=1, created_at="2025-12-29T10:00:00"
**Input**: `python todo_cli.py update 1 --title "New title"`
**Expected**:
- Title updated
- ID still 1
- created_at still "2025-12-29T10:00:00"

---

## 8. Future Considerations (Out of Scope for Phase I)

- Add created_by/updated_by fields (Phase II with auth)
- Add updated_at timestamp (track when last modified)
- Add version history or audit trail
- Bulk update operations
- Update by criteria (e.g., update all pending todos)
- Undo/redo functionality

**Note**: These features may be considered in Phase II or later.

---

**Version**: 1.0
**Status**: Draft - Awaiting Approval
**Last Updated**: 2025-12-29
**Related Specs**: F-P1-001 (Create), F-P1-002 (Read), F-P1-004 (Delete), F-P1-005 (List)
