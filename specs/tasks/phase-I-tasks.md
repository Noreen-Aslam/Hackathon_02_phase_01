# Phase I Task Breakdown: In-Memory Python CLI Todo Manager

**Phase**: I - Foundation
**Document Type**: Task Breakdown
**Status**: Draft - Awaiting Approval
**Last Updated**: 2025-12-29

---

## Task ID Format

**Pattern**: `T-P{phase}-F{feature}-{number}`

**Examples**:
- `T-P1-F000-001` - Setup/Foundation tasks (no specific feature)
- `T-P1-F001-001` - Create todo feature, task 1
- `T-P1-F002-001` - Read todo feature, task 1

---

## Task Status Legend

- **[PENDING]** - Not yet started
- **[IN PROGRESS]** - Currently being worked on
- **[COMPLETED]** - Finished and tested
- **[BLOCKED]** - Waiting on dependency

---

## Table of Contents

1. [Foundation Tasks (F000)](#foundation-tasks-f000)
2. [Create Todo Feature (F001)](#create-todo-feature-f001)
3. [Read Todo Feature (F002)](#read-todo-feature-f002)
4. [Update Todo Feature (F003)](#update-todo-feature-f003)
5. [Delete Todo Feature (F004)](#delete-todo-feature-f004)
6. [List Todos Feature (F005)](#list-todos-feature-f005)
7. [Integration & Testing (F006)](#integration--testing-f006)
8. [Documentation (F007)](#documentation-f007)

---

## Foundation Tasks (F000)

### T-P1-F000-001: Create Application File Structure

**Description**: Set up the main application file with proper organization and sections.

**Spec Reference**: `specs/architecture/phase-I-plan.md` (Section 4.2)

**Dependencies**: None

**File Changes**:
- CREATE: `src/todo_cli.py`

**Implementation**:
```python
# src/todo_cli.py
"""
Todo CLI Manager - Phase I: In-Memory Implementation

A simple command-line todo application with CRUD operations.
Phase I focuses on in-memory storage with no external dependencies.

Usage:
    python todo_cli.py create "<title>" [--description "<description>"]
    python todo_cli.py read <id>
    python todo_cli.py update <id> [--title "<title>"] [--description "<desc>"] [--status <status>]
    python todo_cli.py delete <id>
    python todo_cli.py list
"""

# ============================================================================
# IMPORTS AND TYPE DEFINITIONS
# ============================================================================

# ============================================================================
# CONSTANTS
# ============================================================================

# ============================================================================
# DATA STORAGE
# ============================================================================

# ============================================================================
# VALIDATION FUNCTIONS
# ============================================================================

# ============================================================================
# DATA ACCESS FUNCTIONS
# ============================================================================

# ============================================================================
# CRUD OPERATIONS
# ============================================================================

# ============================================================================
# OUTPUT FORMATTING
# ============================================================================

# ============================================================================
# CLI COMMAND HANDLERS
# ============================================================================

# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    pass  # To be implemented
```

**Acceptance Criteria**:
- [ ] File created at `src/todo_cli.py`
- [ ] Module docstring present
- [ ] Section headers in place
- [ ] File runs without errors (`python src/todo_cli.py` doesn't crash)

**Estimated Complexity**: Low

---

### T-P1-F000-002: Add Imports and Constants

**Description**: Import required modules and define application constants.

**Spec Reference**: `specs/architecture/phase-I-plan.md` (Section 3.7)

**Dependencies**: T-P1-F000-001

**File Changes**:
- MODIFY: `src/todo_cli.py` (imports and constants sections)

**Implementation**:
```python
# ============================================================================
# IMPORTS AND TYPE DEFINITIONS
# ============================================================================

from datetime import datetime
from typing import Any
import argparse
import sys

# ============================================================================
# CONSTANTS
# ============================================================================

TITLE_MAX_LENGTH: int = 200
DESCRIPTION_MAX_LENGTH: int = 1000
VALID_STATUSES: set[str] = {'pending', 'completed', 'cancelled'}
DEFAULT_STATUS: str = 'pending'
```

**Acceptance Criteria**:
- [ ] All required imports present
- [ ] Constants defined with type hints
- [ ] Constants match specification values
- [ ] No import errors when running file

**Estimated Complexity**: Low

---

### T-P1-F000-003: Initialize Data Storage

**Description**: Create module-level data structure for storing todos in memory.

**Spec Reference**: `specs/features/phase-I/F-P1-001-create-todo.md` (Section 2.6)

**Dependencies**: T-P1-F000-002

**File Changes**:
- MODIFY: `src/todo_cli.py` (data storage section)

**Implementation**:
```python
# ============================================================================
# DATA STORAGE
# ============================================================================

# In-memory storage for todos (lost on application exit)
todos: list[dict[str, Any]] = []
```

**Acceptance Criteria**:
- [ ] todos list defined with correct type hint
- [ ] Initialized as empty list
- [ ] Comment explains in-memory nature

**Estimated Complexity**: Low

---

### T-P1-F000-004: Implement ID Generation Function

**Description**: Create function to generate unique, sequential todo IDs.

**Spec Reference**: `specs/features/phase-I/F-P1-001-create-todo.md` (FR-004)

**Dependencies**: T-P1-F000-003

**File Changes**:
- MODIFY: `src/todo_cli.py` (data access functions section)

**Implementation**:
```python
# ============================================================================
# DATA ACCESS FUNCTIONS
# ============================================================================

def get_next_id() -> int:
    """Get the next available todo ID.

    IDs are sequential and never reused, even after deletion.
    The first todo gets ID 1, and subsequent todos increment from
    the maximum existing ID.

    Returns:
        int: The next available ID (starts at 1)

    Examples:
        >>> todos = []
        >>> get_next_id()
        1
        >>> todos = [{'id': 1}, {'id': 3}]
        >>> get_next_id()
        4
    """
    if not todos:
        return 1
    return max(todo['id'] for todo in todos) + 1
```

**Acceptance Criteria**:
- [ ] Returns 1 for empty list
- [ ] Returns max(ids) + 1 for non-empty list
- [ ] Type hints present
- [ ] Google-style docstring with examples
- [ ] Never reuses deleted IDs

**Estimated Complexity**: Low

---

### T-P1-F000-005: Implement Find by ID Function

**Description**: Create function to locate a todo by its ID.

**Spec Reference**: `specs/features/phase-I/F-P1-002-read-todo.md` (FR-002)

**Dependencies**: T-P1-F000-003

**File Changes**:
- MODIFY: `src/todo_cli.py` (data access functions section)

**Implementation**:
```python
def find_todo_by_id(todo_id: int) -> dict[str, Any] | None:
    """Find a todo by its ID.

    Args:
        todo_id: The ID to search for

    Returns:
        The todo dictionary if found, None otherwise

    Examples:
        >>> find_todo_by_id(1)
        {'id': 1, 'title': 'Buy milk', ...}
        >>> find_todo_by_id(999)
        None
    """
    for todo in todos:
        if todo['id'] == todo_id:
            return todo
    return None
```

**Acceptance Criteria**:
- [ ] Returns todo dict if ID exists
- [ ] Returns None if ID doesn't exist
- [ ] Type hints present
- [ ] Docstring with examples

**Estimated Complexity**: Low

---

### T-P1-F000-006: Implement Title Validation Function

**Description**: Create function to validate todo titles according to specification.

**Spec Reference**: `specs/features/phase-I/F-P1-001-create-todo.md` (FR-003)

**Dependencies**: T-P1-F000-002

**File Changes**:
- MODIFY: `src/todo_cli.py` (validation functions section)

**Implementation**:
```python
# ============================================================================
# VALIDATION FUNCTIONS
# ============================================================================

def validate_title(title: str) -> None:
    """Validate a todo title.

    Args:
        title: The title to validate

    Raises:
        ValueError: If title is empty (after stripping whitespace)
        ValueError: If title exceeds TITLE_MAX_LENGTH characters

    Examples:
        >>> validate_title("Valid title")  # OK
        >>> validate_title("")  # Raises ValueError
        >>> validate_title("A" * 201)  # Raises ValueError
    """
    # Strip whitespace for checking
    stripped_title = title.strip()

    if not stripped_title:
        raise ValueError("Title is required and cannot be empty")

    if len(title) > TITLE_MAX_LENGTH:
        raise ValueError(
            f"Title must be {TITLE_MAX_LENGTH} characters or less "
            f"(got: {len(title)})"
        )
```

**Acceptance Criteria**:
- [ ] Empty/whitespace-only titles raise ValueError
- [ ] Titles > 200 chars raise ValueError with length shown
- [ ] Valid titles pass without error
- [ ] Error messages match specification
- [ ] Type hints and docstring present

**Estimated Complexity**: Low

---

### T-P1-F000-007: Implement Description Validation Function

**Description**: Create function to validate todo descriptions.

**Spec Reference**: `specs/features/phase-I/F-P1-001-create-todo.md` (FR-003)

**Dependencies**: T-P1-F000-002

**File Changes**:
- MODIFY: `src/todo_cli.py` (validation functions section)

**Implementation**:
```python
def validate_description(description: str) -> None:
    """Validate a todo description.

    Args:
        description: The description to validate

    Raises:
        ValueError: If description exceeds DESCRIPTION_MAX_LENGTH characters

    Examples:
        >>> validate_description("Valid description")  # OK
        >>> validate_description("")  # OK (empty allowed)
        >>> validate_description("A" * 1001)  # Raises ValueError
    """
    if len(description) > DESCRIPTION_MAX_LENGTH:
        raise ValueError(
            f"Description must be {DESCRIPTION_MAX_LENGTH} characters or less "
            f"(got: {len(description)})"
        )
```

**Acceptance Criteria**:
- [ ] Empty descriptions allowed
- [ ] Descriptions > 1000 chars raise ValueError
- [ ] Error message shows actual length
- [ ] Type hints and docstring present

**Estimated Complexity**: Low

---

### T-P1-F000-008: Implement Status Validation Function

**Description**: Create function to validate todo status values.

**Spec Reference**: `specs/features/phase-I/F-P1-003-update-todo.md` (FR-005)

**Dependencies**: T-P1-F000-002

**File Changes**:
- MODIFY: `src/todo_cli.py` (validation functions section)

**Implementation**:
```python
def validate_status(status: str) -> None:
    """Validate a todo status.

    Args:
        status: The status to validate

    Raises:
        ValueError: If status is not in VALID_STATUSES

    Examples:
        >>> validate_status("pending")  # OK
        >>> validate_status("completed")  # OK
        >>> validate_status("done")  # Raises ValueError
    """
    if status not in VALID_STATUSES:
        allowed = ', '.join(VALID_STATUSES)
        raise ValueError(
            f"Invalid status '{status}'\n\n"
            f"Allowed values: {allowed}"
        )
```

**Acceptance Criteria**:
- [ ] Valid statuses (pending, completed, cancelled) pass
- [ ] Invalid statuses raise ValueError
- [ ] Error message lists allowed values
- [ ] Case-sensitive validation

**Estimated Complexity**: Low

---

## Create Todo Feature (F001)

### T-P1-F001-001: Implement create_todo() Function

**Description**: Create the core business logic function for creating todos.

**Spec Reference**: `specs/features/phase-I/F-P1-001-create-todo.md` (Section 2)

**Dependencies**: T-P1-F000-004, T-P1-F000-006, T-P1-F000-007

**File Changes**:
- MODIFY: `src/todo_cli.py` (CRUD operations section)

**Implementation**:
```python
# ============================================================================
# CRUD OPERATIONS
# ============================================================================

def create_todo(title: str, description: str = "") -> dict[str, Any]:
    """Create a new todo item.

    Args:
        title: The todo title (required, 1-200 chars after stripping)
        description: Optional detailed description (max 1000 chars)

    Returns:
        The created todo as a dictionary with all fields

    Raises:
        ValueError: If title is empty or exceeds 200 characters
        ValueError: If description exceeds 1000 characters

    Examples:
        >>> todo = create_todo("Buy milk")
        >>> todo['title']
        'Buy milk'
        >>> todo['status']
        'pending'
    """
    # [T-P1-F001-001] Validate inputs
    validate_title(title)
    validate_description(description)

    # Strip whitespace from inputs
    title = title.strip()
    description = description.strip()

    # Generate ID and timestamp
    todo_id = get_next_id()
    created_at = datetime.now().strftime('%Y-%m-%dT%H:%M:%S')

    # Create todo dictionary
    todo: dict[str, Any] = {
        'id': todo_id,
        'title': title,
        'description': description,
        'status': DEFAULT_STATUS,
        'created_at': created_at
    }

    # Add to storage
    todos.append(todo)

    return todo
```

**Acceptance Criteria**:
- [ ] Validates title and description
- [ ] Strips whitespace from title and description
- [ ] Generates unique sequential ID
- [ ] Sets status to 'pending' by default
- [ ] Creates ISO 8601 timestamp
- [ ] Appends todo to todos list
- [ ] Returns created todo
- [ ] Type hints and docstring present
- [ ] Task ID in comment

**Estimated Complexity**: Medium

---

### T-P1-F001-002: Implement handle_create() CLI Handler

**Description**: Create the CLI command handler for the create command.

**Spec Reference**: `specs/features/phase-I/F-P1-001-create-todo.md` (FR-001)

**Dependencies**: T-P1-F001-001

**File Changes**:
- MODIFY: `src/todo_cli.py` (CLI command handlers section)

**Implementation**:
```python
# ============================================================================
# CLI COMMAND HANDLERS
# ============================================================================

def handle_create(args: argparse.Namespace) -> None:
    """Handle the create command.

    Args:
        args: Parsed command-line arguments containing title and description

    Exits:
        0 on success, 1 on error
    """
    # [T-P1-F001-002] Handle create command
    try:
        todo = create_todo(args.title, args.description or "")
        print(format_todo_creation_success(todo))
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
```

**Acceptance Criteria**:
- [ ] Calls create_todo() with parsed arguments
- [ ] Handles ValueError exceptions
- [ ] Prints success message on success
- [ ] Prints error to stderr on failure
- [ ] Exits with code 1 on error
- [ ] Task ID in comment

**Estimated Complexity**: Low

---

### T-P1-F001-003: Implement format_todo_creation_success() Function

**Description**: Create function to format success message after todo creation.

**Spec Reference**: `specs/features/phase-I/F-P1-001-create-todo.md` (FR-007)

**Dependencies**: None

**File Changes**:
- MODIFY: `src/todo_cli.py` (output formatting section)

**Implementation**:
```python
# ============================================================================
# OUTPUT FORMATTING
# ============================================================================

def format_todo_creation_success(todo: dict[str, Any]) -> str:
    """Format success message for todo creation.

    Args:
        todo: The created todo dictionary

    Returns:
        Formatted success message string

    Example Output:
        ✓ Todo created successfully!

        ID: 1
        Title: Buy groceries
        Description: Milk, eggs, bread
        Status: pending
        Created: 2025-12-29T10:30:45
    """
    # [T-P1-F001-003] Format creation success message
    desc_display = todo['description'] or "(no description)"

    return f"""✓ Todo created successfully!

ID: {todo['id']}
Title: {todo['title']}
Description: {desc_display}
Status: {todo['status']}
Created: {todo['created_at']}"""
```

**Acceptance Criteria**:
- [ ] Includes checkmark symbol
- [ ] Shows all todo fields
- [ ] Displays "(no description)" for empty description
- [ ] Matches specification format
- [ ] Task ID in comment

**Estimated Complexity**: Low

---

### T-P1-F001-004: Add Create Command to Argparse

**Description**: Configure argparse to handle the create subcommand.

**Spec Reference**: `specs/features/phase-I/F-P1-001-create-todo.md` (FR-001)

**Dependencies**: T-P1-F001-002

**File Changes**:
- MODIFY: `src/todo_cli.py` (main entry point section)

**Implementation**:
```python
# In main() function:
create_parser = subparsers.add_parser(
    'create',
    help='Create a new todo'
)
create_parser.add_argument(
    'title',
    help='Todo title (required, max 200 chars)'
)
create_parser.add_argument(
    '--description',
    default='',
    help='Todo description (optional, max 1000 chars)'
)
create_parser.set_defaults(func=handle_create)
```

**Acceptance Criteria**:
- [ ] Create subcommand registered
- [ ] Title as required positional argument
- [ ] Description as optional flag argument
- [ ] Help text present
- [ ] Handler function set

**Estimated Complexity**: Low

---

## Read Todo Feature (F002)

### T-P1-F002-001: Implement read_todo() Function

**Description**: Create the core business logic function for reading todos by ID.

**Spec Reference**: `specs/features/phase-I/F-P1-002-read-todo.md` (Section 2)

**Dependencies**: T-P1-F000-005

**File Changes**:
- MODIFY: `src/todo_cli.py` (CRUD operations section)

**Implementation**:
```python
def read_todo(todo_id: int) -> dict[str, Any]:
    """Retrieve a todo by ID.

    Args:
        todo_id: The ID of the todo to read

    Returns:
        The todo dictionary if found

    Raises:
        ValueError: If todo_id is not a positive integer
        LookupError: If todo with given ID doesn't exist

    Examples:
        >>> todo = read_todo(1)
        >>> todo['title']
        'Buy milk'
    """
    # [T-P1-F002-001] Validate and read todo
    if todo_id <= 0:
        raise ValueError(f"ID must be a positive integer (got: {todo_id})")

    todo = find_todo_by_id(todo_id)
    if todo is None:
        # Generate helpful error message
        if not todos:
            raise LookupError(
                f"Todo #{todo_id} not found\n\n"
                "No todos exist yet.\n\n"
                "Use 'python todo_cli.py create <title>' to create your first todo."
            )
        else:
            available_ids = ', '.join(str(t['id']) for t in sorted(todos, key=lambda x: x['id']))
            raise LookupError(
                f"Todo #{todo_id} not found\n\n"
                f"Available todos: {available_ids}\n\n"
                "Use 'python todo_cli.py list' to see all todos."
            )

    return todo
```

**Acceptance Criteria**:
- [ ] Validates todo_id is positive
- [ ] Finds todo by ID
- [ ] Returns todo if found
- [ ] Raises LookupError if not found
- [ ] Error message lists available IDs
- [ ] Error message handles empty list case
- [ ] Task ID in comment

**Estimated Complexity**: Medium

---

### T-P1-F002-002: Implement format_todo_display() Function

**Description**: Create function to format a single todo for display.

**Spec Reference**: `specs/features/phase-I/F-P1-002-read-todo.md` (FR-003)

**Dependencies**: None

**File Changes**:
- MODIFY: `src/todo_cli.py` (output formatting section)

**Implementation**:
```python
def format_todo_display(todo: dict[str, Any]) -> str:
    """Format a single todo for display.

    Args:
        todo: The todo dictionary to format

    Returns:
        Formatted todo display string

    Example Output:
        Todo #1
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

        Title: Buy groceries
        Description: Milk, eggs, bread
        Status: pending
        Created: 2025-12-29T10:30:45
    """
    # [T-P1-F002-002] Format todo for display
    desc_display = todo['description'] or "(no description)"

    return f"""Todo #{todo['id']}
{'━' * 40}

Title: {todo['title']}
Description: {desc_display}
Status: {todo['status']}
Created: {todo['created_at']}"""
```

**Acceptance Criteria**:
- [ ] Shows "Todo #{id}" header
- [ ] Visual separator line
- [ ] All fields displayed
- [ ] "(no description)" for empty description
- [ ] Matches specification format

**Estimated Complexity**: Low

---

### T-P1-F002-003: Implement handle_read() CLI Handler

**Description**: Create the CLI command handler for the read command.

**Spec Reference**: `specs/features/phase-I/F-P1-002-read-todo.md` (FR-001)

**Dependencies**: T-P1-F002-001, T-P1-F002-002

**File Changes**:
- MODIFY: `src/todo_cli.py` (CLI command handlers section)

**Implementation**:
```python
def handle_read(args: argparse.Namespace) -> None:
    """Handle the read command.

    Args:
        args: Parsed command-line arguments containing id

    Exits:
        0 on success, 1 on error
    """
    # [T-P1-F002-003] Handle read command
    try:
        # Validate ID type
        try:
            todo_id = int(args.id)
        except ValueError:
            raise ValueError(f"ID must be a positive integer (got: {args.id})")

        todo = read_todo(todo_id)
        print(format_todo_display(todo))
    except (ValueError, LookupError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
```

**Acceptance Criteria**:
- [ ] Converts ID to integer
- [ ] Handles non-numeric IDs
- [ ] Calls read_todo()
- [ ] Prints formatted todo
- [ ] Handles all exceptions
- [ ] Task ID in comment

**Estimated Complexity**: Low

---

### T-P1-F002-004: Add Read Command to Argparse

**Description**: Configure argparse to handle the read subcommand.

**Spec Reference**: `specs/features/phase-I/F-P1-002-read-todo.md` (FR-001)

**Dependencies**: T-P1-F002-003

**File Changes**:
- MODIFY: `src/todo_cli.py` (main entry point section)

**Implementation**:
```python
# In main() function:
read_parser = subparsers.add_parser(
    'read',
    help='Read a todo by ID'
)
read_parser.add_argument(
    'id',
    help='Todo ID to read'
)
read_parser.set_defaults(func=handle_read)
```

**Acceptance Criteria**:
- [ ] Read subcommand registered
- [ ] ID as required positional argument
- [ ] Help text present
- [ ] Handler function set

**Estimated Complexity**: Low

---

## Update Todo Feature (F003)

### T-P1-F003-001: Implement update_todo() Function

**Description**: Create the core business logic function for updating todos.

**Spec Reference**: `specs/features/phase-I/F-P1-003-update-todo.md` (Section 2)

**Dependencies**: T-P1-F000-005, T-P1-F000-006, T-P1-F000-007, T-P1-F000-008

**File Changes**:
- MODIFY: `src/todo_cli.py` (CRUD operations section)

**Implementation**:
```python
def update_todo(
    todo_id: int,
    title: str | None = None,
    description: str | None = None,
    status: str | None = None
) -> dict[str, Any]:
    """Update a todo item.

    At least one of title, description, or status must be provided.
    Only provided fields are updated; others remain unchanged.

    Args:
        todo_id: The ID of the todo to update
        title: New title (optional)
        description: New description (optional)
        status: New status (optional)

    Returns:
        The updated todo dictionary

    Raises:
        ValueError: If validations fail or no fields provided
        LookupError: If todo not found

    Examples:
        >>> todo = update_todo(1, title="New title")
        >>> todo = update_todo(1, status="completed")
        >>> todo = update_todo(1, title="New", description="Desc", status="completed")
    """
    # [T-P1-F003-001] Validate and update todo

    # Ensure at least one field is being updated
    if title is None and description is None and status is None:
        raise ValueError(
            "At least one field must be updated\n\n"
            "Usage: python todo_cli.py update <id> [--title TITLE] "
            "[--description DESC] [--status STATUS]\n\n"
            "Provide at least one of: --title, --description, --status"
        )

    # Validate ID and find todo
    if todo_id <= 0:
        raise ValueError(f"ID must be a positive integer (got: {todo_id})")

    todo = find_todo_by_id(todo_id)
    if todo is None:
        if not todos:
            raise LookupError(
                f"Todo #{todo_id} not found\n\n"
                "No todos exist yet."
            )
        else:
            available_ids = ', '.join(str(t['id']) for t in sorted(todos, key=lambda x: x['id']))
            raise LookupError(
                f"Todo #{todo_id} not found\n\n"
                f"Available todos: {available_ids}"
            )

    # Validate new values before making any changes (atomic update)
    if title is not None:
        validate_title(title)
    if description is not None:
        validate_description(description)
    if status is not None:
        validate_status(status)

    # Update fields (only if provided)
    if title is not None:
        todo['title'] = title.strip()
    if description is not None:
        todo['description'] = description.strip()
    if status is not None:
        todo['status'] = status

    return todo
```

**Acceptance Criteria**:
- [ ] At least one field must be provided
- [ ] Validates all provided fields before updating
- [ ] Updates are atomic (all or nothing)
- [ ] Only specified fields updated
- [ ] Immutable fields (id, created_at) never change
- [ ] Returns updated todo
- [ ] Task ID in comment

**Estimated Complexity**: High

---

### T-P1-F003-002: Implement handle_update() CLI Handler

**Description**: Create the CLI command handler for the update command.

**Spec Reference**: `specs/features/phase-I/F-P1-003-update-todo.md` (FR-001)

**Dependencies**: T-P1-F003-001

**File Changes**:
- MODIFY: `src/todo_cli.py` (CLI command handlers section)

**Implementation**:
```python
def handle_update(args: argparse.Namespace) -> None:
    """Handle the update command.

    Args:
        args: Parsed command-line arguments

    Exits:
        0 on success, 1 on error
    """
    # [T-P1-F003-002] Handle update command
    try:
        # Validate ID type
        try:
            todo_id = int(args.id)
        except ValueError:
            raise ValueError(f"ID must be a positive integer (got: {args.id})")

        # Update todo
        todo = update_todo(
            todo_id,
            title=args.title,
            description=args.description,
            status=args.status
        )

        # Display success
        print("✓ Todo updated successfully!\n")
        print(format_todo_display(todo))

    except (ValueError, LookupError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
```

**Acceptance Criteria**:
- [ ] Converts ID to integer
- [ ] Passes optional arguments to update_todo()
- [ ] Prints success message
- [ ] Displays updated todo
- [ ] Handles all exceptions

**Estimated Complexity**: Low

---

### T-P1-F003-003: Add Update Command to Argparse

**Description**: Configure argparse to handle the update subcommand.

**Spec Reference**: `specs/features/phase-I/F-P1-003-update-todo.md` (FR-001)

**Dependencies**: T-P1-F003-002

**File Changes**:
- MODIFY: `src/todo_cli.py` (main entry point section)

**Implementation**:
```python
# In main() function:
update_parser = subparsers.add_parser(
    'update',
    help='Update a todo'
)
update_parser.add_argument(
    'id',
    help='Todo ID to update'
)
update_parser.add_argument(
    '--title',
    help='New title'
)
update_parser.add_argument(
    '--description',
    help='New description'
)
update_parser.add_argument(
    '--status',
    choices=list(VALID_STATUSES),
    help=f'New status ({", ".join(VALID_STATUSES)})'
)
update_parser.set_defaults(func=handle_update)
```

**Acceptance Criteria**:
- [ ] Update subcommand registered
- [ ] ID as required positional argument
- [ ] All three flags as optional
- [ ] Status uses choices for validation
- [ ] Help text present

**Estimated Complexity**: Low

---

## Delete Todo Feature (F004)

### T-P1-F004-001: Implement delete_todo() Function

**Description**: Create the core business logic function for deleting todos.

**Spec Reference**: `specs/features/phase-I/F-P1-004-delete-todo.md` (Section 2)

**Dependencies**: T-P1-F000-005

**File Changes**:
- MODIFY: `src/todo_cli.py` (CRUD operations section)

**Implementation**:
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

    Examples:
        >>> deleted = delete_todo(1)
        >>> deleted['id']
        1
    """
    # [T-P1-F004-001] Validate and delete todo

    # Validate ID
    if todo_id <= 0:
        raise ValueError(f"ID must be a positive integer (got: {todo_id})")

    # Find todo
    todo = find_todo_by_id(todo_id)
    if todo is None:
        if not todos:
            raise LookupError(
                f"Todo #{todo_id} not found\n\n"
                "No todos exist yet."
            )
        else:
            available_ids = ', '.join(str(t['id']) for t in sorted(todos, key=lambda x: x['id']))
            raise LookupError(
                f"Todo #{todo_id} not found\n\n"
                f"Available todos: {available_ids}"
            )

    # Remove from list
    todos.remove(todo)

    return todo
```

**Acceptance Criteria**:
- [ ] Validates todo_id is positive
- [ ] Finds todo by ID
- [ ] Removes todo from list
- [ ] Returns deleted todo for confirmation
- [ ] Raises appropriate errors
- [ ] Task ID in comment

**Estimated Complexity**: Medium

---

### T-P1-F004-002: Implement handle_delete() CLI Handler

**Description**: Create the CLI command handler for the delete command.

**Spec Reference**: `specs/features/phase-I/F-P1-004-delete-todo.md` (FR-001)

**Dependencies**: T-P1-F004-001

**File Changes**:
- MODIFY: `src/todo_cli.py` (CLI command handlers section)

**Implementation**:
```python
def handle_delete(args: argparse.Namespace) -> None:
    """Handle the delete command.

    Args:
        args: Parsed command-line arguments

    Exits:
        0 on success, 1 on error
    """
    # [T-P1-F004-002] Handle delete command
    try:
        # Validate ID type
        try:
            todo_id = int(args.id)
        except ValueError:
            raise ValueError(f"ID must be a positive integer (got: {args.id})")

        # Delete todo
        deleted_todo = delete_todo(todo_id)

        # Display confirmation
        print("✓ Todo deleted successfully!\n")
        print("Deleted Todo:")
        print('━' * 40)
        print()
        print(f"ID: {deleted_todo['id']}")
        print(f"Title: {deleted_todo['title']}")
        desc_display = deleted_todo['description'] or "(no description)"
        print(f"Description: {desc_display}")
        print(f"Status: {deleted_todo['status']}")
        print(f"Created: {deleted_todo['created_at']}")

    except (ValueError, LookupError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
```

**Acceptance Criteria**:
- [ ] Converts ID to integer
- [ ] Calls delete_todo()
- [ ] Shows success message
- [ ] Displays deleted todo details
- [ ] Handles all exceptions

**Estimated Complexity**: Low

---

### T-P1-F004-003: Add Delete Command to Argparse

**Description**: Configure argparse to handle the delete subcommand.

**Spec Reference**: `specs/features/phase-I/F-P1-004-delete-todo.md` (FR-001)

**Dependencies**: T-P1-F004-002

**File Changes**:
- MODIFY: `src/todo_cli.py` (main entry point section)

**Implementation**:
```python
# In main() function:
delete_parser = subparsers.add_parser(
    'delete',
    help='Delete a todo by ID'
)
delete_parser.add_argument(
    'id',
    help='Todo ID to delete'
)
delete_parser.set_defaults(func=handle_delete)
```

**Acceptance Criteria**:
- [ ] Delete subcommand registered
- [ ] ID as required positional argument
- [ ] Help text present
- [ ] Handler function set

**Estimated Complexity**: Low

---

## List Todos Feature (F005)

### T-P1-F005-001: Implement list_todos() Function

**Description**: Create the core business logic function for listing all todos.

**Spec Reference**: `specs/features/phase-I/F-P1-005-list-todos.md` (Section 2)

**Dependencies**: T-P1-F000-003

**File Changes**:
- MODIFY: `src/todo_cli.py` (CRUD operations section)

**Implementation**:
```python
def list_todos() -> list[dict[str, Any]]:
    """Get all todos sorted by ID.

    Returns:
        List of all todos sorted by ID (ascending)

    Examples:
        >>> todos_list = list_todos()
        >>> len(todos_list)
        5
    """
    # [T-P1-F005-001] Return todos sorted by ID
    return sorted(todos, key=lambda t: t['id'])
```

**Acceptance Criteria**:
- [ ] Returns all todos
- [ ] Sorted by ID ascending
- [ ] Empty list if no todos
- [ ] Task ID in comment

**Estimated Complexity**: Low

---

### T-P1-F005-002: Implement format_todo_table() Function

**Description**: Create function to format todos as a table.

**Spec Reference**: `specs/features/phase-I/F-P1-005-list-todos.md` (FR-002)

**Dependencies**: None

**File Changes**:
- MODIFY: `src/todo_cli.py` (output formatting section)

**Implementation**:
```python
def format_todo_table(todos_list: list[dict[str, Any]]) -> str:
    """Format todos as a table.

    Args:
        todos_list: List of todo dictionaries

    Returns:
        Formatted table string

    Example Output:
        Your Todos (3)
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

        ID  | Status      | Title                              | Created
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        1   | pending     | Buy groceries                      | 2025-12-29 10:30
        2   | completed   | Schedule dentist                   | 2025-12-29 10:31
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    """
    # [T-P1-F005-002] Format todos as table

    # Handle empty list
    if not todos_list:
        return f"""Your Todos (0)
{'━' * 80}

No todos yet! Create your first todo with:

  python todo_cli.py create "<title>\""""

    # Build table
    count = len(todos_list)
    header = f"Your Todos ({count})"
    separator = '━' * 80

    # Column headers
    table_header = f"{'ID':<4} | {'Status':<12} | {'Title':<36} | {'Created':<16}"

    # Build rows
    rows = []
    for todo in todos_list:
        todo_id = str(todo['id'])
        status = todo['status']

        # Truncate title if too long
        title = todo['title']
        if len(title) > 36:
            title = title[:33] + "..."

        # Format timestamp for display (remove seconds)
        created = todo['created_at'][:16].replace('T', ' ')

        row = f"{todo_id:<4} | {status:<12} | {title:<36} | {created:<16}"
        rows.append(row)

    # Combine all parts
    return f"""{header}
{separator}

{table_header}
{separator}
{chr(10).join(rows)}
{separator}"""
```

**Acceptance Criteria**:
- [ ] Shows count in header
- [ ] Table with ID, Status, Title, Created columns
- [ ] Titles truncated to 36 chars
- [ ] Timestamps formatted as "YYYY-MM-DD HH:MM"
- [ ] Empty list handled gracefully
- [ ] Task ID in comment

**Estimated Complexity**: Medium

---

### T-P1-F005-003: Implement handle_list() CLI Handler

**Description**: Create the CLI command handler for the list command.

**Spec Reference**: `specs/features/phase-I/F-P1-005-list-todos.md` (FR-001)

**Dependencies**: T-P1-F005-001, T-P1-F005-002

**File Changes**:
- MODIFY: `src/todo_cli.py` (CLI command handlers section)

**Implementation**:
```python
def handle_list(args: argparse.Namespace) -> None:
    """Handle the list command.

    Args:
        args: Parsed command-line arguments (none expected)

    Exits:
        Always exits with 0
    """
    # [T-P1-F005-003] Handle list command
    todos_list = list_todos()
    print(format_todo_table(todos_list))
```

**Acceptance Criteria**:
- [ ] Calls list_todos()
- [ ] Prints formatted table
- [ ] No error handling needed (list always succeeds)
- [ ] Task ID in comment

**Estimated Complexity**: Low

---

### T-P1-F005-004: Add List Command to Argparse

**Description**: Configure argparse to handle the list subcommand.

**Spec Reference**: `specs/features/phase-I/F-P1-005-list-todos.md` (FR-001)

**Dependencies**: T-P1-F005-003

**File Changes**:
- MODIFY: `src/todo_cli.py` (main entry point section)

**Implementation**:
```python
# In main() function:
list_parser = subparsers.add_parser(
    'list',
    help='List all todos'
)
list_parser.set_defaults(func=handle_list)
```

**Acceptance Criteria**:
- [ ] List subcommand registered
- [ ] No arguments required
- [ ] Help text present
- [ ] Handler function set

**Estimated Complexity**: Low

---

## Integration & Testing (F006)

### T-P1-F006-001: Implement Main Entry Point

**Description**: Create the main() function with complete argparse setup.

**Spec Reference**: `specs/architecture/phase-I-plan.md` (Section 4.2)

**Dependencies**: All F001-F005 tasks

**File Changes**:
- MODIFY: `src/todo_cli.py` (main entry point section)

**Implementation**:
```python
# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

def main() -> None:
    """Main entry point for the Todo CLI application.

    Parses command-line arguments and routes to appropriate handler.
    """
    # [T-P1-F006-001] Main entry point setup

    parser = argparse.ArgumentParser(
        prog='todo_cli',
        description='Todo CLI Manager - Phase I: In-Memory Implementation',
        epilog='Example: python todo_cli.py create "Buy milk" --description "From Whole Foods"'
    )

    # Create subparsers for commands
    subparsers = parser.add_subparsers(
        dest='command',
        required=True,
        help='Available commands'
    )

    # [Commands added in previous tasks: create, read, update, delete, list]

    # Parse and execute
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
```

**Acceptance Criteria**:
- [ ] Main function defined
- [ ] Argparse configured
- [ ] All subcommands integrated
- [ ] Help text comprehensive
- [ ] Executes correct handler
- [ ] Task ID in comment

**Estimated Complexity**: Low

---

### T-P1-F006-002: Manual Testing - Create Feature

**Description**: Thoroughly test the create command with all scenarios.

**Spec Reference**: `specs/features/phase-I/F-P1-001-create-todo.md` (Section 7)

**Dependencies**: T-P1-F006-001

**Testing Checklist**:
- [ ] Create todo with title only
- [ ] Create todo with title and description
- [ ] Create multiple todos (IDs increment)
- [ ] Error: empty title
- [ ] Error: title too long (201 chars)
- [ ] Error: description too long (1001 chars)
- [ ] Special characters in title/description
- [ ] Multi-word titles and descriptions

**Estimated Complexity**: Medium

---

### T-P1-F006-003: Manual Testing - Read Feature

**Description**: Thoroughly test the read command with all scenarios.

**Spec Reference**: `specs/features/phase-I/F-P1-002-read-todo.md` (Section 7)

**Dependencies**: T-P1-F006-002

**Testing Checklist**:
- [ ] Read existing todo
- [ ] Read non-existent todo (with other todos)
- [ ] Read from empty list
- [ ] Error: invalid ID type (abc)
- [ ] Error: negative ID
- [ ] Error: zero ID
- [ ] Read todo without description
- [ ] Read todo with long description

**Estimated Complexity**: Medium

---

### T-P1-F006-004: Manual Testing - Update Feature

**Description**: Thoroughly test the update command with all scenarios.

**Spec Reference**: `specs/features/phase-I/F-P1-003-update-todo.md` (Section 7)

**Dependencies**: T-P1-F006-002

**Testing Checklist**:
- [ ] Update title only
- [ ] Update description only
- [ ] Update status only
- [ ] Update multiple fields
- [ ] Update all fields
- [ ] Clear description (empty string)
- [ ] Error: no flags provided
- [ ] Error: invalid status
- [ ] Error: non-existent todo
- [ ] Error: empty title
- [ ] Atomic failure (valid title + invalid status)
- [ ] Verify ID and created_at immutable

**Estimated Complexity**: High

---

### T-P1-F006-005: Manual Testing - Delete Feature

**Description**: Thoroughly test the delete command with all scenarios.

**Spec Reference**: `specs/features/phase-I/F-P1-004-delete-todo.md` (Section 7)

**Dependencies**: T-P1-F006-002

**Testing Checklist**:
- [ ] Delete existing todo
- [ ] Verify ID not reused
- [ ] Delete non-existent todo
- [ ] Delete from empty list
- [ ] Error: invalid ID type
- [ ] Error: negative ID
- [ ] Delete all todos
- [ ] Delete last remaining todo
- [ ] Verify deletion is permanent (try to read deleted)

**Estimated Complexity**: Medium

---

### T-P1-F006-006: Manual Testing - List Feature

**Description**: Thoroughly test the list command with all scenarios.

**Spec Reference**: `specs/features/phase-I/F-P1-005-list-todos.md` (Section 7)

**Dependencies**: T-P1-F006-002

**Testing Checklist**:
- [ ] List multiple todos
- [ ] List empty todos
- [ ] List single todo
- [ ] Long title truncation
- [ ] Mixed statuses displayed
- [ ] List after create (count updates)
- [ ] List after delete (ID gap shown)
- [ ] Many todos (20+)
- [ ] No description in list
- [ ] Timestamp formatting

**Estimated Complexity**: Medium

---

### T-P1-F006-007: End-to-End Integration Testing

**Description**: Test complete workflows combining multiple commands.

**Dependencies**: T-P1-F006-002 through T-P1-F006-006

**Testing Workflows**:

**Workflow 1: Complete CRUD Cycle**
```bash
# Create
python src/todo_cli.py create "Task 1"
python src/todo_cli.py create "Task 2" --description "Details"

# List
python src/todo_cli.py list

# Read
python src/todo_cli.py read 1

# Update
python src/todo_cli.py update 1 --status completed

# List again
python src/todo_cli.py list

# Delete
python src/todo_cli.py delete 2

# List final
python src/todo_cli.py list
```

**Workflow 2: Error Recovery**
- Try invalid operations
- Verify system remains stable
- Verify helpful error messages

**Workflow 3: Edge Cases**
- Maximum length inputs
- Special characters
- Boundary values

**Acceptance Criteria**:
- [ ] All workflows execute correctly
- [ ] Data consistency maintained
- [ ] Errors handled gracefully
- [ ] IDs never reused

**Estimated Complexity**: High

---

## Documentation (F007)

### T-P1-F007-001: Create README.md

**Description**: Write comprehensive README with setup and usage instructions.

**Dependencies**: T-P1-F006-007

**File Changes**:
- CREATE: `README.md`

**Content Sections**:
1. Project overview
2. Requirements (Python 3.11+)
3. Installation (none needed - pure Python)
4. Usage examples for all commands
5. Features list
6. Phase roadmap
7. License

**Acceptance Criteria**:
- [ ] Clear setup instructions
- [ ] Examples for all 5 commands
- [ ] Troubleshooting section
- [ ] Links to specifications
- [ ] Professional formatting

**Estimated Complexity**: Medium

---

### T-P1-F007-002: Document Prompt History

**Description**: Create document tracking all prompts and iterations for hackathon judging.

**Dependencies**: None (ongoing throughout development)

**File Changes**:
- CREATE: `docs/prompts/phase-I-prompts.md`

**Content**:
- Initial prompt for Phase I
- Spec refinement prompts
- Implementation prompts
- Testing and debugging prompts
- Lessons learned

**Acceptance Criteria**:
- [ ] Complete prompt history
- [ ] Organized chronologically
- [ ] Shows spec-driven approach
- [ ] Demonstrates AI-native development

**Estimated Complexity**: Low

---

### T-P1-F007-003: Create Initial Git Commit

**Description**: Create initial commit with all Phase I code and documentation.

**Dependencies**: T-P1-F006-007, T-P1-F007-001

**Git Commands**:
```bash
git add src/todo_cli.py README.md specs/ docs/ CLAUDE.md AGENTS.md .gitignore
git commit -m "[Phase I] Complete in-memory Python CLI todo manager

Implemented Features:
- Create todo (F-P1-001)
- Read todo (F-P1-002)
- Update todo (F-P1-003)
- Delete todo (F-P1-004)
- List todos (F-P1-005)

All tasks completed following Spec-Driven Development workflow:
Constitution → Specify → Plan → Tasks → Implement

See specs/ directory for complete specifications and task breakdown."

git tag -a phase-I-complete -m "Phase I: In-Memory Python CLI - Complete"
```

**Acceptance Criteria**:
- [ ] All files committed
- [ ] Comprehensive commit message
- [ ] Git tag created
- [ ] Clean git history

**Estimated Complexity**: Low

---

## Task Summary

### Task Count by Feature

- **Foundation (F000)**: 8 tasks
- **Create Todo (F001)**: 4 tasks
- **Read Todo (F002)**: 4 tasks
- **Update Todo (F003)**: 3 tasks
- **Delete Todo (F004)**: 3 tasks
- **List Todos (F005)**: 4 tasks
- **Integration & Testing (F006)**: 7 tasks
- **Documentation (F007)**: 3 tasks

**Total**: 36 tasks

---

### Estimated Timeline

- **Foundation**: ~2-3 hours (8 low-complexity tasks)
- **CRUD Features**: ~4-6 hours (18 tasks, mixed complexity)
- **Integration & Testing**: ~3-4 hours (7 tasks, includes thorough testing)
- **Documentation**: ~1-2 hours (3 tasks)

**Total Estimated Effort**: 10-15 hours of focused development

---

## Implementation Checklist

**Before Starting**:
- [ ] Constitution approved
- [ ] All 5 feature specifications approved
- [ ] Architecture plan approved
- [ ] This task breakdown approved

**During Implementation** (for each task):
- [ ] Read task description and spec reference
- [ ] Implement according to specification
- [ ] Add Task ID in code comments
- [ ] Write type hints and docstrings
- [ ] Follow PEP 8
- [ ] Test manually
- [ ] Verify acceptance criteria
- [ ] Commit with task ID in message

**After All Tasks**:
- [ ] Full manual test suite passes
- [ ] README complete
- [ ] Prompt history documented
- [ ] Git commit and tag created
- [ ] Phase I demo ready
- [ ] User approval obtained

---

**Version**: 1.0
**Status**: Draft - Awaiting Approval
**Last Updated**: 2025-12-29
**Next Step**: Obtain user approval to begin implementation
