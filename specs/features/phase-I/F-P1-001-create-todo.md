# Feature Specification: Create Todo

**Feature ID**: F-P1-001
**Phase**: I - In-Memory Python CLI
**Feature**: Create Todo
**Priority**: Critical (Core CRUD operation)

---

## 1. Feature Overview

### Purpose
Enable users to create new todo items with a title and optional description from the command line.

### User Value
- Quickly capture tasks without context switching
- Add details via description for complex tasks
- Assign unique IDs automatically for future reference
- Establish created timestamp for tracking

### Success Criteria
- User can create todo with title only
- User can create todo with title and description
- Each todo receives unique, sequential ID
- Todo is immediately available for other operations (read, update, delete, list)
- Created timestamp is automatically recorded

---

## 2. Functional Requirements

### FR-001: Command Structure

**Requirement**: Users shall create todos using a clear command-line interface.

**Command Format**:
```bash
python todo_cli.py create <title> [--description <description>]
```

**Examples**:
```bash
# Title only
python todo_cli.py create "Buy groceries"

# With description
python todo_cli.py create "Buy groceries" --description "Milk, eggs, bread from Whole Foods"

# Multi-word title (quoted)
python todo_cli.py create "Schedule dentist appointment"

# Multi-word title and description
python todo_cli.py create "Finish Phase I" --description "Complete all 5 CRUD operations with tests"
```

**Acceptance Criteria**:
- [ ] Command follows format: `create <title> [--description <description>]`
- [ ] Title is required positional argument
- [ ] Description is optional flag argument
- [ ] Multi-word titles and descriptions work when quoted
- [ ] Command parsing uses argparse

---

### FR-002: Todo Data Structure

**Requirement**: Each todo shall be stored as a dictionary with standardized fields.

**Data Structure**:
```python
{
    'id': int,              # Unique, auto-incrementing ID starting from 1
    'title': str,           # User-provided title (required)
    'description': str,     # User-provided description (default: "")
    'status': str,          # Default: 'pending' (options: 'pending', 'completed', 'cancelled')
    'created_at': str       # ISO 8601 format timestamp (auto-generated)
}
```

**Field Details**:

1. **id** (int):
   - Auto-generated, sequential
   - Starts at 1 for first todo
   - Increments by 1 for each new todo
   - Never reused (even after deletion)
   - Used for read, update, delete operations

2. **title** (str):
   - User-provided (required)
   - Minimum length: 1 character
   - Maximum length: 200 characters
   - Any printable characters allowed
   - Leading/trailing whitespace trimmed

3. **description** (str):
   - User-provided (optional)
   - Default: empty string ""
   - Maximum length: 1000 characters
   - Any printable characters allowed
   - Leading/trailing whitespace trimmed

4. **status** (str):
   - Auto-set to 'pending' on creation
   - Cannot be set during creation (only via update)
   - Valid values: 'pending', 'completed', 'cancelled'
   - Case-sensitive

5. **created_at** (str):
   - Auto-generated timestamp
   - Format: ISO 8601 (YYYY-MM-DDTHH:MM:SS)
   - Example: "2025-12-29T10:30:45"
   - Uses system local time
   - Immutable (never changes)

**Acceptance Criteria**:
- [ ] Todo structure matches specification exactly
- [ ] All fields have correct types (type hints enforced)
- [ ] ID is auto-generated and sequential
- [ ] Status defaults to 'pending'
- [ ] Timestamp is ISO 8601 format

---

### FR-003: Input Validation

**Requirement**: All user input shall be validated before creating a todo.

**Validation Rules**:

1. **Title Validation**:
   - **Required**: Title must be provided
   - **Non-Empty**: After trimming whitespace, title must have at least 1 character
   - **Length**: Title must be ≤ 200 characters
   - **Error**: "Error: Title is required and cannot be empty"
   - **Error**: "Error: Title must be 200 characters or less (got: {length})"

2. **Description Validation**:
   - **Optional**: Can be omitted
   - **Length**: If provided, must be ≤ 1000 characters
   - **Error**: "Error: Description must be 1000 characters or less (got: {length})"

**Acceptance Criteria**:
- [ ] Empty title is rejected with helpful error
- [ ] Title > 200 chars is rejected with length shown
- [ ] Description > 1000 chars is rejected with length shown
- [ ] Whitespace-only title is rejected
- [ ] Valid inputs are accepted

---

### FR-004: ID Generation

**Requirement**: System shall automatically generate unique, sequential IDs.

**ID Generation Logic**:
- **First Todo**: ID = 1
- **Subsequent Todos**: ID = max(existing_ids) + 1
- **After Deletion**: IDs are never reused
- **Thread Safety**: Not required (single-user CLI)

**Implementation Notes**:
```python
# Pseudo-code
if not todos:
    next_id = 1
else:
    next_id = max(todo['id'] for todo in todos) + 1
```

**Acceptance Criteria**:
- [ ] First todo has ID 1
- [ ] Second todo has ID 2
- [ ] After deleting ID 2, next todo has ID 3 (not 2)
- [ ] IDs are always positive integers

---

### FR-005: Timestamp Generation

**Requirement**: System shall automatically record creation time in ISO 8601 format.

**Timestamp Format**:
- **Standard**: ISO 8601
- **Pattern**: YYYY-MM-DDTHH:MM:SS
- **Timezone**: Local system time (no timezone suffix)
- **Precision**: Seconds (no milliseconds)

**Implementation**:
```python
from datetime import datetime
created_at = datetime.now().strftime('%Y-%m-%dT%H:%M:%S')
```

**Examples**:
- "2025-12-29T10:30:45"
- "2025-12-29T22:15:03"

**Acceptance Criteria**:
- [ ] Timestamp format matches ISO 8601
- [ ] Timestamp reflects current system time at creation
- [ ] No timezone information included
- [ ] Second precision (no microseconds)

---

### FR-006: Storage

**Requirement**: Created todos shall be stored in an in-memory list.

**Storage Structure**:
```python
todos: list[dict[str, Any]] = []
```

**Storage Operations**:
- **Append**: New todo appended to list
- **Persistence**: In-memory only (lost on exit)
- **Access**: List is accessible to all CRUD operations

**Acceptance Criteria**:
- [ ] Todos stored in Python list
- [ ] List is module-level or globally accessible
- [ ] New todos appended (insertion order preserved)
- [ ] Data structure supports efficient lookup by ID

---

### FR-007: Success Feedback

**Requirement**: System shall provide clear confirmation after successful creation.

**Output Format**:
```
✓ Todo created successfully!

ID: {id}
Title: {title}
Description: {description or "(no description)"}
Status: {status}
Created: {created_at}
```

**Example Output**:
```
✓ Todo created successfully!

ID: 1
Title: Buy groceries
Description: Milk, eggs, bread from Whole Foods
Status: pending
Created: 2025-12-29T10:30:45
```

**Without Description**:
```
✓ Todo created successfully!

ID: 2
Title: Schedule dentist appointment
Description: (no description)
Status: pending
Created: 2025-12-29T10:31:20
```

**Acceptance Criteria**:
- [ ] Success message includes checkmark symbol
- [ ] All todo fields displayed
- [ ] Empty description shows "(no description)"
- [ ] Output is clearly formatted and readable

---

## 3. Non-Functional Requirements

### NFR-001: Performance

**Requirement**: Todo creation shall complete in < 100ms.

**Rationale**: CLI operations must feel instant.

**Acceptance Criteria**:
- [ ] Creation operation completes in < 100ms
- [ ] No noticeable delay for user

---

### NFR-002: Usability

**Requirement**: Command structure shall be intuitive and memorable.

**Usability Standards**:
- Verb-first command pattern (create, read, update, delete, list)
- Positional args for required params (title)
- Flag args for optional params (--description)
- Help text available via `--help`

**Acceptance Criteria**:
- [ ] Command follows standard CLI patterns
- [ ] `python todo_cli.py create --help` shows usage
- [ ] Command is self-explanatory
- [ ] Error messages guide toward correct usage

---

### NFR-003: Code Quality

**Requirement**: Implementation shall follow Python best practices.

**Quality Standards**:
- Type hints on all functions
- Google-style docstrings
- PEP 8 compliance
- No code duplication
- Proper error handling

**Example Function Signature**:
```python
def create_todo(title: str, description: str = "") -> dict[str, Any]:
    """Create a new todo item.

    Args:
        title: The todo title (required, 1-200 chars)
        description: Optional detailed description (max 1000 chars)

    Returns:
        The created todo as a dictionary with all fields

    Raises:
        ValueError: If title is empty or exceeds 200 characters
        ValueError: If description exceeds 1000 characters
    """
```

**Acceptance Criteria**:
- [ ] All functions have type hints
- [ ] All functions have docstrings
- [ ] Code follows PEP 8 (verified with linter)
- [ ] No code duplication

---

## 4. Error Handling

### Error Scenarios

**E-001: Missing Title**

**Scenario**: User runs command without title
```bash
python todo_cli.py create
```

**Expected Behavior**:
- argparse shows usage help
- Error message: "the following arguments are required: title"
- Exit code: 2

---

**E-002: Empty Title**

**Scenario**: User provides empty or whitespace-only title
```bash
python todo_cli.py create ""
python todo_cli.py create "   "
```

**Expected Behavior**:
- Error message: "Error: Title is required and cannot be empty"
- No todo created
- Exit code: 1

---

**E-003: Title Too Long**

**Scenario**: User provides title > 200 characters
```bash
python todo_cli.py create "A very long title that exceeds the maximum allowed length of 200 characters..."
```

**Expected Behavior**:
- Error message: "Error: Title must be 200 characters or less (got: {actual_length})"
- No todo created
- Exit code: 1

---

**E-004: Description Too Long**

**Scenario**: User provides description > 1000 characters
```bash
python todo_cli.py create "Title" --description "Very long description..."
```

**Expected Behavior**:
- Error message: "Error: Description must be 1000 characters or less (got: {actual_length})"
- No todo created
- Exit code: 1

---

## 5. Dependencies

### Internal Dependencies
- None (first CRUD operation)

### External Dependencies
- Python standard library: `argparse`, `datetime`
- No third-party packages

---

## 6. Acceptance Criteria

### Definition of Done

**Feature is complete when**:

- [ ] Command `create <title>` works correctly
- [ ] Command `create <title> --description <desc>` works correctly
- [ ] Todo data structure matches specification
- [ ] All validation rules enforced
- [ ] IDs generated sequentially starting from 1
- [ ] Timestamps in ISO 8601 format
- [ ] Success message displays all todo fields
- [ ] All error scenarios handled with helpful messages
- [ ] Code has type hints and docstrings
- [ ] Code follows PEP 8
- [ ] Manual testing demonstrates all scenarios
- [ ] Task IDs referenced in code comments

---

## 7. Testing Scenarios

### Test Case 1: Create Todo with Title Only
**Input**: `python todo_cli.py create "Buy milk"`
**Expected**:
- Todo created with ID 1
- Title: "Buy milk"
- Description: ""
- Status: "pending"
- Created_at: current timestamp
- Success message displayed

---

### Test Case 2: Create Todo with Title and Description
**Input**: `python todo_cli.py create "Project meeting" --description "Discuss Q1 roadmap at 2pm"`
**Expected**:
- Todo created with auto-incremented ID
- Title: "Project meeting"
- Description: "Discuss Q1 roadmap at 2pm"
- Success message with all fields

---

### Test Case 3: Create Multiple Todos
**Input**:
1. `python todo_cli.py create "Todo 1"`
2. `python todo_cli.py create "Todo 2"`
3. `python todo_cli.py create "Todo 3"`

**Expected**:
- IDs: 1, 2, 3 (sequential)
- All stored in memory
- Each has unique timestamp

---

### Test Case 4: Empty Title Error
**Input**: `python todo_cli.py create ""`
**Expected**:
- Error: "Title is required and cannot be empty"
- No todo created
- Exit code: 1

---

### Test Case 5: Title Too Long
**Input**: `python todo_cli.py create "{"A" * 201}"`
**Expected**:
- Error: "Title must be 200 characters or less (got: 201)"
- No todo created

---

### Test Case 6: Description Too Long
**Input**: `python todo_cli.py create "Title" --description "{"A" * 1001}"`
**Expected**:
- Error: "Description must be 1000 characters or less (got: 1001)"
- No todo created

---

### Test Case 7: Special Characters
**Input**: `python todo_cli.py create "Meeting @ 2pm!" --description "Don't forget: bring notes & slides"`
**Expected**:
- Todo created successfully
- Special characters preserved
- All fields displayed correctly

---

## 8. Future Considerations (Out of Scope for Phase I)

- Priority levels (low, medium, high, urgent)
- Tags or categories
- Due dates and reminders
- Bulk creation from file
- Template todos
- Duplicate detection

**Note**: These features may be considered in Phase II or later.

---

**Version**: 1.0
**Status**: Draft - Awaiting Approval
**Last Updated**: 2025-12-29
**Related Specs**: F-P1-002 (Read), F-P1-003 (Update), F-P1-004 (Delete), F-P1-005 (List)
