# Phase I Implementation Plan: In-Memory Python CLI Todo Manager

**Phase**: I - Foundation
**Document Type**: Implementation Plan
**Status**: Draft - Awaiting Approval
**Last Updated**: 2025-12-29

---

## Table of Contents

1. [Architecture Overview](#1-architecture-overview)
2. [Implementation Strategy](#2-implementation-strategy)
3. [Technical Decisions](#3-technical-decisions)
4. [File Structure](#4-file-structure)
5. [Module Organization](#5-module-organization)
6. [Testing Strategy](#6-testing-strategy)
7. [Development Workflow](#7-development-workflow)

---

## 1. Architecture Overview

### 1.1 System Architecture

**Architecture Pattern**: **Simple CLI Application with Functional Core**

```
┌─────────────────────────────────────────────────────────────┐
│                     CLI Interface Layer                     │
│                        (argparse)                           │
│  ┌─────────┬─────────┬─────────┬─────────┬─────────┐      │
│  │ create  │  read   │ update  │ delete  │  list   │      │
│  └────┬────┴────┬────┴────┬────┴────┬────┴────┬────┘      │
└───────┼─────────┼─────────┼─────────┼─────────┼───────────┘
        │         │         │         │         │
        ▼         ▼         ▼         ▼         ▼
┌─────────────────────────────────────────────────────────────┐
│                   Business Logic Layer                      │
│                   (Pure Python Functions)                   │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  create_todo()  read_todo()  update_todo()           │ │
│  │  delete_todo()  list_todos()  find_todo_by_id()      │ │
│  └───────────────────────────────────────────────────────┘ │
└─────────────┬───────────────────────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────────────────────────┐
│                      Data Layer                             │
│                   (In-Memory Storage)                       │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  todos: list[dict[str, Any]] = []                     │ │
│  │  next_id: int = 1                                     │ │
│  └───────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

**Key Characteristics**:
- **Layered**: Clear separation between CLI, logic, and data
- **Functional**: Core operations are pure functions (testable)
- **Simple**: No unnecessary abstractions or frameworks
- **Maintainable**: Easy to understand and modify
- **Evolvable**: Ready for database migration in Phase II

---

### 1.2 Data Flow

**Create Todo Example**:
```
User Input: python todo_cli.py create "Buy milk" --description "Whole Foods"
      │
      ▼
[CLI Parser] - Validate command syntax (argparse)
      │
      ▼
[Input Validation] - Check title/description length, non-empty
      │
      ▼
[ID Generation] - Calculate next_id = max(todos) + 1
      │
      ▼
[Todo Creation] - Build dict with all fields
      │
      ▼
[Storage] - Append to todos list
      │
      ▼
[Output Formatting] - Format success message
      │
      ▼
User Output: ✓ Todo created successfully! [details]
```

**Read Todo Example**:
```
User Input: python todo_cli.py read 5
      │
      ▼
[CLI Parser] - Extract ID argument
      │
      ▼
[ID Validation] - Ensure positive integer
      │
      ▼
[Lookup] - Find todo in list by ID
      │
      ├─ Found ──▶ [Display Formatting] ──▶ User Output
      │
      └─ Not Found ──▶ [Error Message] ──▶ User Output
```

---

### 1.3 Component Responsibilities

**CLI Interface Layer**:
- Parse command-line arguments
- Route to appropriate business logic function
- Handle argparse errors
- Display output to user

**Business Logic Layer**:
- Execute CRUD operations
- Validate inputs
- Generate IDs and timestamps
- Find todos by ID
- Format success/error messages
- Enforce business rules

**Data Layer**:
- Store todos in memory (list)
- Track next available ID
- Provide data structure access

---

## 2. Implementation Strategy

### 2.1 Development Approach

**Single-File Application**:
- All code in `src/todo_cli.py`
- Rationale: Simple scope, easy to understand, no module complexity

**Top-Down Structure**:
```python
# src/todo_cli.py

# 1. Imports and Type Hints
from datetime import datetime
from typing import Any
import argparse
import sys

# 2. Data Storage (module-level)
todos: list[dict[str, Any]] = []

# 3. Helper Functions
def find_todo_by_id(todo_id: int) -> dict[str, Any] | None:
    ...

def validate_title(title: str) -> None:
    ...

# 4. CRUD Functions
def create_todo(title: str, description: str = "") -> dict[str, Any]:
    ...

def read_todo(todo_id: int) -> dict[str, Any]:
    ...

# 5. CLI Handlers
def handle_create(args: argparse.Namespace) -> None:
    ...

# 6. Main Entry Point
def main() -> None:
    parser = argparse.ArgumentParser(...)
    ...

if __name__ == "__main__":
    main()
```

---

### 2.2 Code Organization Strategy

**Organizational Principles**:
1. **Separation of Concerns**: CLI handling separate from business logic
2. **Reusability**: Core functions usable outside CLI context
3. **Testability**: Pure functions easy to test
4. **Readability**: Clear function names, logical grouping

**Function Categories**:

| Category | Functions | Purpose |
|----------|-----------|---------|
| **Validation** | `validate_title()`, `validate_description()`, `validate_status()` | Input validation |
| **Data Access** | `find_todo_by_id()`, `get_next_id()` | Data layer operations |
| **CRUD Operations** | `create_todo()`, `read_todo()`, `update_todo()`, `delete_todo()`, `list_todos()` | Business logic |
| **Formatting** | `format_todo_display()`, `format_todo_list()` | Output formatting |
| **CLI Handlers** | `handle_create()`, `handle_read()`, etc. | Command routing |
| **Main** | `main()` | Entry point and CLI setup |

---

### 2.3 Error Handling Strategy

**Error Hierarchy**:

```python
# Use built-in exceptions
ValueError       # For validation errors (empty title, too long, invalid status)
LookupError      # For todo not found errors
TypeError        # For type conversion errors (ID not integer)
```

**Error Handling Pattern**:

```python
def create_todo(title: str, description: str = "") -> dict[str, Any]:
    """Create a new todo item.

    Raises:
        ValueError: If validation fails
    """
    # Validation (raise ValueError on failure)
    validate_title(title)
    validate_description(description)

    # Business logic (assumes valid input)
    todo_id = get_next_id()
    ...

def handle_create(args: argparse.Namespace) -> None:
    """CLI handler for create command."""
    try:
        todo = create_todo(args.title, args.description or "")
        print(format_success_message(todo))
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
```

**Benefits**:
- Business logic raises exceptions
- CLI handlers catch and format for users
- Testable (can test exception raising)
- Clean separation

---

## 3. Technical Decisions

### 3.1 Python Version

**Decision**: Require Python 3.11+

**Rationale**:
- Modern type hints: `dict[str, Any]` instead of `Dict[str, Any]`
- Union types: `str | None` instead of `Optional[str]`
- Performance improvements
- Latest features and best practices

**Trade-off**:
- ❌ Requires users have Python 3.11+
- ✅ Cleaner, more modern code
- ✅ Prepares for Phase II (FastAPI, modern frameworks)

---

### 3.2 CLI Framework

**Decision**: Use standard library `argparse`

**Rationale**:
- ✅ No external dependencies (constitution principle)
- ✅ Powerful enough for 5 commands
- ✅ Built-in help generation
- ✅ Familiar to Python developers
- ❌ More verbose than Click or Typer

**Alternative Considered**: Click
- ❌ External dependency (violates Phase I constraints)
- ✅ Cleaner syntax
- Decision: Use for Phase II, not Phase I

---

### 3.3 Data Storage

**Decision**: In-memory list of dictionaries

**Rationale**:
- ✅ Meets Phase I requirements (in-memory)
- ✅ Simple to implement
- ✅ No persistence needed
- ✅ Easy to migrate to database in Phase II

**Data Structure**:
```python
todos: list[dict[str, Any]] = []

# Each todo:
{
    'id': int,
    'title': str,
    'description': str,
    'status': str,
    'created_at': str
}
```

**Alternative Considered**: List of dataclasses or Pydantic models
- ✅ Type safety
- ❌ Extra complexity for Phase I
- ✅ Use in Phase II with SQLModel

---

### 3.4 ID Generation

**Decision**: Sequential auto-increment, never reuse

**Implementation**:
```python
def get_next_id() -> int:
    """Get the next available todo ID.

    Returns:
        Next sequential ID (starts at 1)
    """
    if not todos:
        return 1
    return max(todo['id'] for todo in todos) + 1
```

**Rationale**:
- ✅ Simple and predictable
- ✅ Matches database auto-increment behavior
- ✅ Never reuse IDs (prevents confusion)
- ❌ O(n) lookup (acceptable for Phase I)
- ✅ Consistent with Phase II migration

---

### 3.5 Timestamp Format

**Decision**: ISO 8601 format (YYYY-MM-DDTHH:MM:SS)

**Implementation**:
```python
from datetime import datetime

created_at = datetime.now().strftime('%Y-%m-%dT%H:%M:%S')
```

**Rationale**:
- ✅ International standard
- ✅ Sortable as strings
- ✅ Database-compatible (PostgreSQL, etc.)
- ✅ Unambiguous (no locale issues)
- ❌ Not timezone-aware (acceptable for Phase I)

---

### 3.6 Output Formatting

**Decision**: Plain text with unicode box drawing

**Example**:
```
Todo #1
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Title: Buy groceries
Description: Milk, eggs, bread
Status: pending
Created: 2025-12-29T10:30:45
```

**Rationale**:
- ✅ Clear and professional
- ✅ Works in all terminals
- ✅ No external dependencies
- ❌ No colors (add in Phase II with `rich` library)

**Box Drawing Characters**:
- Horizontal: `━` (U+2501)
- Alternative: `─` or simple `---`

---

### 3.7 Validation Limits

**Decision**: Enforce reasonable limits per spec

| Field | Limit | Rationale |
|-------|-------|-----------|
| Title | 1-200 chars | Database column width, readability |
| Description | 0-1000 chars | Reasonable detail, performance |
| Status | Enum | Data integrity |

**Implementation**:
```python
TITLE_MAX_LENGTH = 200
DESCRIPTION_MAX_LENGTH = 1000
VALID_STATUSES = {'pending', 'completed', 'cancelled'}
```

---

## 4. File Structure

### 4.1 Project Files

```
evolution-of-todo/
│
├── src/
│   └── todo_cli.py          # Single application file (~500-700 lines)
│
├── specs/                   # All specifications (already created)
│   ├── constitution/
│   │   └── phase-I-constitution.md
│   ├── features/phase-I/
│   │   ├── F-P1-001-create-todo.md
│   │   ├── F-P1-002-read-todo.md
│   │   ├── F-P1-003-update-todo.md
│   │   ├── F-P1-004-delete-todo.md
│   │   └── F-P1-005-list-todos.md
│   ├── architecture/
│   │   └── phase-I-plan.md  # This file
│   └── tasks/
│       └── phase-I-tasks.md # To be created next
│
├── docs/
│   └── prompts/
│       └── phase-I-prompts.md  # Prompt history for judging
│
├── CLAUDE.md                # Root governance
├── AGENTS.md                # Agent behavior brain
├── README.md                # Setup and usage instructions
└── .gitignore               # Git exclusions
```

---

### 4.2 Application File Structure (src/todo_cli.py)

**Estimated Lines**: ~500-700 lines

**Sections**:

```python
# ============================================================================
# IMPORTS AND TYPE DEFINITIONS
# ============================================================================
# ~20 lines

from datetime import datetime
from typing import Any
import argparse
import sys

# ============================================================================
# CONSTANTS
# ============================================================================
# ~10 lines

TITLE_MAX_LENGTH = 200
DESCRIPTION_MAX_LENGTH = 1000
VALID_STATUSES = {'pending', 'completed', 'cancelled'}

# ============================================================================
# DATA STORAGE
# ============================================================================
# ~5 lines

todos: list[dict[str, Any]] = []

# ============================================================================
# VALIDATION FUNCTIONS
# ============================================================================
# ~60 lines (3 functions × ~20 lines each)

def validate_title(title: str) -> None:
    """Validate todo title."""
    ...

def validate_description(description: str) -> None:
    """Validate todo description."""
    ...

def validate_status(status: str) -> None:
    """Validate todo status."""
    ...

# ============================================================================
# DATA ACCESS FUNCTIONS
# ============================================================================
# ~40 lines (2 functions × ~20 lines each)

def find_todo_by_id(todo_id: int) -> dict[str, Any] | None:
    """Find a todo by ID."""
    ...

def get_next_id() -> int:
    """Get next available todo ID."""
    ...

# ============================================================================
# CRUD OPERATIONS
# ============================================================================
# ~200 lines (5 functions × ~40 lines each)

def create_todo(title: str, description: str = "") -> dict[str, Any]:
    """[T-P1-F001-XXX] Create a new todo."""
    ...

def read_todo(todo_id: int) -> dict[str, Any]:
    """[T-P1-F002-XXX] Read a todo by ID."""
    ...

def update_todo(...) -> dict[str, Any]:
    """[T-P1-F003-XXX] Update a todo."""
    ...

def delete_todo(todo_id: int) -> dict[str, Any]:
    """[T-P1-F004-XXX] Delete a todo by ID."""
    ...

def list_todos() -> list[dict[str, Any]]:
    """[T-P1-F005-XXX] Get all todos."""
    ...

# ============================================================================
# OUTPUT FORMATTING
# ============================================================================
# ~100 lines (formatting functions)

def format_todo_display(todo: dict[str, Any]) -> str:
    """Format a single todo for display."""
    ...

def format_todo_table(todos: list[dict[str, Any]]) -> str:
    """Format todos as a table."""
    ...

# ============================================================================
# CLI COMMAND HANDLERS
# ============================================================================
# ~150 lines (5 handlers × ~30 lines each)

def handle_create(args: argparse.Namespace) -> None:
    """Handle create command."""
    ...

def handle_read(args: argparse.Namespace) -> None:
    """Handle read command."""
    ...

# (handle_update, handle_delete, handle_list)

# ============================================================================
# MAIN ENTRY POINT
# ============================================================================
# ~80 lines (argparse setup)

def main() -> None:
    """Main entry point for CLI."""
    parser = argparse.ArgumentParser(
        description="Todo CLI Manager - Phase I",
        epilog="Example: python todo_cli.py create 'Buy milk'"
    )
    subparsers = parser.add_subparsers(dest='command', required=True)

    # Create command
    create_parser = subparsers.add_parser('create', help='Create a new todo')
    create_parser.add_argument('title', help='Todo title (required)')
    create_parser.add_argument('--description', help='Todo description (optional)')
    create_parser.set_defaults(func=handle_create)

    # ... (other commands)

    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
```

---

## 5. Module Organization

### 5.1 Function Dependency Graph

```
main()
  ├─▶ argparse setup
  └─▶ Command Handlers (handle_create, handle_read, etc.)
       ├─▶ CRUD Operations (create_todo, read_todo, etc.)
       │    ├─▶ Validation Functions
       │    ├─▶ Data Access Functions
       │    └─▶ Data Storage (todos list)
       └─▶ Formatting Functions
```

**Key Principle**: Lower-level functions have no dependencies on higher levels.
- Validation functions: Pure, no dependencies
- Data access: Only depends on data storage
- CRUD operations: Depend on validation + data access
- CLI handlers: Depend on CRUD + formatting
- Main: Depends on CLI handlers

---

### 5.2 Reusability for Phase II

**Functions Ready for API Reuse**:
- `create_todo()` → API endpoint logic
- `read_todo()` → API endpoint logic
- `update_todo()` → API endpoint logic
- `delete_todo()` → API endpoint logic
- `list_todos()` → API endpoint logic

**Migration Strategy**:
1. Extract CRUD functions to `backend/core/todos.py`
2. Replace in-memory list with database session
3. Reuse same function signatures and logic
4. CLI handlers become API route handlers

---

## 6. Testing Strategy

### 6.1 Testing Approach for Phase I

**Manual Testing** (Phase I):
- Test each command with various inputs
- Verify success cases
- Verify error cases
- Check edge cases

**Why No Unit Tests in Phase I**:
- Keeping Phase I simple (no test framework = no dependencies)
- Focus on working implementation
- Manual testing sufficient for small scope
- Unit tests added in Phase II

---

### 6.2 Test Scenarios Checklist

Refer to individual feature specifications for complete test cases:
- `specs/features/phase-I/F-P1-001-create-todo.md` (Section 7)
- `specs/features/phase-I/F-P1-002-read-todo.md` (Section 7)
- `specs/features/phase-I/F-P1-003-update-todo.md` (Section 7)
- `specs/features/phase-I/F-P1-004-delete-todo.md` (Section 7)
- `specs/features/phase-I/F-P1-005-list-todos.md` (Section 7)

---

### 6.3 Manual Testing Workflow

**Test Script** (to be created in `docs/testing/`):

```bash
# Test Create
python src/todo_cli.py create "Test Todo 1"
python src/todo_cli.py create "Test Todo 2" --description "With description"

# Test List
python src/todo_cli.py list

# Test Read
python src/todo_cli.py read 1
python src/todo_cli.py read 999  # Not found

# Test Update
python src/todo_cli.py update 1 --title "Updated Title"
python src/todo_cli.py update 1 --status completed

# Test Delete
python src/todo_cli.py delete 2
python src/todo_cli.py list  # Verify deleted

# Edge Cases
python src/todo_cli.py create ""  # Empty title
python src/todo_cli.py update 1 --status invalid  # Invalid status
```

---

## 7. Development Workflow

### 7.1 Implementation Sequence (Task-by-Task)

**Implementation follows Task IDs** (from `phase-I-tasks.md`, to be created):

1. **Setup Tasks** (~3 tasks)
   - File structure
   - Imports and constants
   - Data storage setup

2. **Foundation Tasks** (~5 tasks)
   - Validation functions
   - Data access functions
   - ID generation

3. **Create Feature Tasks** (~4 tasks)
   - create_todo() function
   - handle_create() CLI handler
   - Output formatting
   - Testing

4. **Read Feature Tasks** (~3 tasks)
   - read_todo() function
   - handle_read() CLI handler
   - Testing

5. **Update Feature Tasks** (~5 tasks)
   - update_todo() function
   - handle_update() CLI handler
   - Multi-field update logic
   - Testing

6. **Delete Feature Tasks** (~3 tasks)
   - delete_todo() function
   - handle_delete() CLI handler
   - Testing

7. **List Feature Tasks** (~4 tasks)
   - list_todos() function
   - Table formatting
   - handle_list() CLI handler
   - Testing

8. **Integration Tasks** (~3 tasks)
   - Main entry point
   - Argparse full setup
   - End-to-end testing

---

### 7.2 Git Workflow

**Commit Strategy**:
- One commit per task completion
- Commit message format: `[Task ID] Brief description`
- Example: `[T-P1-F001-001] Implement create_todo() function`

**Branch Strategy**:
- Single branch: `main` (simple for Phase I)
- Phase II will use feature branches

**Git Tags**:
- `phase-I-complete` when all tasks done

---

### 7.3 Code Review Checklist

Before marking task complete:
- [ ] Task ID referenced in code comments
- [ ] Type hints on all functions
- [ ] Docstrings present (Google style)
- [ ] PEP 8 compliant (check with linter)
- [ ] Error handling implemented
- [ ] Manual testing passed
- [ ] Acceptance criteria met
- [ ] Committed with task ID in message

---

## 8. Migration Path to Phase II

### 8.1 Phase II Changes

**From CLI to Web**:
- Extract CRUD functions to backend module
- Replace CLI handlers with FastAPI routes
- Replace in-memory list with database (Neon + SQLModel)
- Add authentication and multi-user support

**Code Reuse**:
- Todo data structure → SQLModel schema
- CRUD logic → API endpoint logic
- Validation functions → Pydantic validators

---

### 8.2 Data Migration Strategy

**Phase I to Phase II**:
- Phase I: No persistence (data lost on exit)
- Phase II: Database persistence

**No Data Migration Needed**:
- Phase I is throwaway data (in-memory only)
- Phase II starts fresh with database
- Schema designed to match Phase I structure

---

## 9. Risk Mitigation

### 9.1 Identified Risks

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| Scope creep (adding extra features) | High | Medium | Strict adherence to specs, constitution review |
| Code quality shortcuts | Medium | Medium | Code review checklist, no task complete without quality |
| Poor foundation for Phase II | High | Low | Architecture designed with evolution in mind |
| Validation bugs | Medium | Medium | Comprehensive edge case testing |

---

### 9.2 Quality Gates

**Before Implementation Starts**:
- [ ] Constitution approved
- [ ] All 5 feature specs approved
- [ ] This plan approved
- [ ] Task breakdown approved

**During Implementation**:
- [ ] Each task reviewed against checklist
- [ ] Code committed with task ID
- [ ] Manual testing passes

**After Implementation**:
- [ ] All acceptance criteria met
- [ ] Full manual test suite passes
- [ ] README with usage instructions
- [ ] Demo ready for presentation

---

## 10. Success Criteria

**Phase I is Complete and Successful When**:

- [ ] All 5 CRUD operations working correctly
- [ ] All feature specs implemented exactly
- [ ] All edge cases handled
- [ ] Code quality meets standards (type hints, docstrings, PEP 8)
- [ ] Complete traceability (Task IDs in code)
- [ ] Manual testing demonstrates all features
- [ ] README with setup and usage instructions
- [ ] Git history clean with task-based commits
- [ ] Ready for Phase II evolution
- [ ] User approval obtained

---

**Version**: 1.0
**Status**: Draft - Awaiting Approval
**Last Updated**: 2025-12-29
**Next Step**: Create Task Breakdown (phase-I-tasks.md)
