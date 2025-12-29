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

Examples:
    python todo_cli.py create "Buy groceries"
    python todo_cli.py create "Team meeting" --description "Discuss Q1 roadmap at 2pm"
    python todo_cli.py read 1
    python todo_cli.py update 1 --status completed
    python todo_cli.py delete 2
    python todo_cli.py list

Features:
    - Create todos with title and optional description
    - Read individual todos by ID
    - Update todo title, description, or status
    - Delete todos by ID
    - List all todos in a formatted table

Architecture:
    - In-memory storage (data lost on exit)
    - Sequential auto-increment IDs (never reused)
    - ISO 8601 timestamps
    - Three status values: pending, completed, cancelled

Project: The Evolution of Todo - Hackathon II (Panaversity)
Phase: I - In-Memory Python CLI
Methodology: Spec-Driven Development
"""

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

# [T-P1-F000-002] Application constants
TITLE_MAX_LENGTH: int = 200
DESCRIPTION_MAX_LENGTH: int = 1000
VALID_STATUSES: set[str] = {'pending', 'completed', 'cancelled'}
DEFAULT_STATUS: str = 'pending'

# ============================================================================
# DATA STORAGE
# ============================================================================

# [T-P1-F000-003] In-memory storage for todos (lost on application exit)
todos: list[dict[str, Any]] = []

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
    # [T-P1-F000-006] Validate title
    stripped_title = title.strip()

    if not stripped_title:
        raise ValueError("Title is required and cannot be empty")

    if len(title) > TITLE_MAX_LENGTH:
        raise ValueError(
            f"Title must be {TITLE_MAX_LENGTH} characters or less "
            f"(got: {len(title)})"
        )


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
    # [T-P1-F000-007] Validate description
    if len(description) > DESCRIPTION_MAX_LENGTH:
        raise ValueError(
            f"Description must be {DESCRIPTION_MAX_LENGTH} characters or less "
            f"(got: {len(description)})"
        )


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
    # [T-P1-F000-008] Validate status
    if status not in VALID_STATUSES:
        allowed = ', '.join(VALID_STATUSES)
        raise ValueError(
            f"Invalid status '{status}'\n\n"
            f"Allowed values: {allowed}"
        )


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
    # [T-P1-F000-004] Generate next ID
    if not todos:
        return 1
    return max(todo['id'] for todo in todos) + 1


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
    # [T-P1-F000-005] Find todo by ID
    for todo in todos:
        if todo['id'] == todo_id:
            return todo
    return None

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
    # [T-P1-F001-001] Create todo
    # Validate inputs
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
    # [T-P1-F002-001] Read todo
    # Validate ID
    if todo_id <= 0:
        raise ValueError(f"ID must be a positive integer (got: {todo_id})")

    # Find todo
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
    # [T-P1-F003-001] Update todo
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
    # [T-P1-F004-001] Delete todo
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


def list_todos() -> list[dict[str, Any]]:
    """Get all todos sorted by ID.

    Returns:
        List of all todos sorted by ID (ascending)

    Examples:
        >>> todos_list = list_todos()
        >>> len(todos_list)
        5
    """
    # [T-P1-F005-001] List all todos
    return sorted(todos, key=lambda t: t['id'])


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

    return f"""[SUCCESS] Todo created successfully!

ID: {todo['id']}
Title: {todo['title']}
Description: {desc_display}
Status: {todo['status']}
Created: {todo['created_at']}"""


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
{'-' * 40}

Title: {todo['title']}
Description: {desc_display}
Status: {todo['status']}
Created: {todo['created_at']}"""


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
{'-' * 80}

No todos yet! Create your first todo with:

  python todo_cli.py create "<title>\""""

    # Build table
    count = len(todos_list)
    header = f"Your Todos ({count})"
    separator = '-' * 80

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
        print("[SUCCESS] Todo updated successfully!\n")
        print(format_todo_display(todo))

    except (ValueError, LookupError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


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
        print("[SUCCESS] Todo deleted successfully!\n")
        print("Deleted Todo:")
        print('-' * 40)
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

    # [T-P1-F001-004] Create command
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

    # [T-P1-F002-004] Read command
    read_parser = subparsers.add_parser(
        'read',
        help='Read a todo by ID'
    )
    read_parser.add_argument(
        'id',
        help='Todo ID to read'
    )
    read_parser.set_defaults(func=handle_read)

    # [T-P1-F003-003] Update command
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

    # [T-P1-F004-003] Delete command
    delete_parser = subparsers.add_parser(
        'delete',
        help='Delete a todo by ID'
    )
    delete_parser.add_argument(
        'id',
        help='Todo ID to delete'
    )
    delete_parser.set_defaults(func=handle_delete)

    # [T-P1-F005-004] List command
    list_parser = subparsers.add_parser(
        'list',
        help='List all todos'
    )
    list_parser.set_defaults(func=handle_list)

    # Parse and execute
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
