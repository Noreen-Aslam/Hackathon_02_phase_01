# Feature Specification: List Todos

**Feature ID**: F-P1-005
**Phase**: I - In-Memory Python CLI
**Feature**: List All Todos
**Priority**: Critical (Core CRUD operation)

---

## 1. Feature Overview

### Purpose
Enable users to view all their todos in a clear, organized list format.

### User Value
- See all tasks at a glance
- Plan and prioritize work
- Track overall progress
- Identify completed vs pending tasks
- Get overview without checking individual todos

### Success Criteria
- User can list all todos with single command
- Todos displayed in readable table/list format
- Key information shown for each todo (ID, title, status)
- Empty list handled gracefully
- Output is scannable and organized

---

## 2. Functional Requirements

### FR-001: Command Structure

**Requirement**: Users shall list all todos using a simple command.

**Command Format**:
```bash
python todo_cli.py list
```

**Examples**:
```bash
# List all todos
python todo_cli.py list

# No arguments required
```

**Acceptance Criteria**:
- [ ] Command is simply: `list`
- [ ] No arguments required
- [ ] No flags required (filtering is out of scope for Phase I)
- [ ] Command parsing uses argparse

---

### FR-002: Display Format

**Requirement**: Todos shall be displayed in a clear, scannable table format.

**Table Format**:
```
Your Todos ({count})
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ID  | Status      | Title                              | Created
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1   | pending     | Buy groceries                      | 2025-12-29 10:30
2   | completed   | Schedule dentist appointment       | 2025-12-29 10:31
3   | pending     | Finish Phase I implementation      | 2025-12-29 11:45
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

**Column Details**:

1. **ID** (Width: 4)
   - Right-aligned integer
   - No padding for 1-3 digit IDs

2. **Status** (Width: 12)
   - Left-aligned
   - Values: "pending", "completed", "cancelled"
   - Consider color coding in future (Phase II)

3. **Title** (Width: 36)
   - Left-aligned
   - Truncated with "..." if longer than 36 characters
   - Full title visible via `read` command

4. **Created** (Width: 16)
   - Date and time from created_at
   - Format: "YYYY-MM-DD HH:MM"
   - Example: "2025-12-29 10:30"

**Acceptance Criteria**:
- [ ] Header shows "Your Todos ({count})"
- [ ] Column headers clearly labeled
- [ ] Visual separators between sections
- [ ] Aligned columns for readability
- [ ] Long titles truncated gracefully

---

### FR-003: Title Truncation

**Requirement**: Long titles shall be truncated to fit table width.

**Truncation Logic**:
- Maximum display width: 36 characters
- If title > 36 chars, truncate to 33 chars + "..."
- Full title available via `read <id>` command

**Examples**:
```
Original: "This is a very long todo title that exceeds the maximum display width"
Displayed: "This is a very long todo title..."

Original: "Short title"
Displayed: "Short title"
```

**Acceptance Criteria**:
- [ ] Titles > 36 chars truncated
- [ ] Truncation indicator "..." shown
- [ ] Truncation doesn't break formatting
- [ ] Original title unchanged in data structure

---

### FR-004: Timestamp Display Format

**Requirement**: Creation timestamps shall be formatted for readability.

**Display Format**:
- **Stored**: "2025-12-29T10:30:45" (ISO 8601)
- **Displayed**: "2025-12-29 10:30" (date and time, no seconds)

**Formatting Logic**:
```python
# created_at: "2025-12-29T10:30:45"
display_time = created_at[:16].replace('T', ' ')
# Result: "2025-12-29 10:30"
```

**Acceptance Criteria**:
- [ ] Date and time shown (no seconds)
- [ ] Format: "YYYY-MM-DD HH:MM"
- [ ] Consistent width across all rows

---

### FR-005: Sort Order

**Requirement**: Todos shall be displayed in a consistent order.

**Default Sort**: **By ID (ascending)**
- ID 1 first
- ID 2 second
- Etc.

**Rationale**:
- Creation order (IDs are sequential)
- Predictable and consistent
- Easy to find recently created todos (higher IDs)

**Out of Scope for Phase I**:
- Sort by status
- Sort by creation date (different from ID order if deletions occur)
- Sort by title (alphabetical)
- Reverse order

**Acceptance Criteria**:
- [ ] Todos sorted by ID ascending
- [ ] Order is consistent across multiple list calls
- [ ] Recent todos (higher IDs) appear last

---

### FR-006: Empty List Handling

**Requirement**: Empty todo list shall be handled gracefully.

**Empty List Output**:
```
Your Todos (0)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

No todos yet! Create your first todo with:

  python todo_cli.py create "<title>"
```

**Acceptance Criteria**:
- [ ] Header shows "Your Todos (0)"
- [ ] Friendly message instead of empty table
- [ ] Helpful suggestion to create first todo
- [ ] No error thrown

---

### FR-007: Todo Count

**Requirement**: Total number of todos shall be displayed in header.

**Count Format**:
- Header: "Your Todos ({count})"
- Count includes all statuses (pending, completed, cancelled)

**Examples**:
- "Your Todos (5)" - 5 todos total
- "Your Todos (1)" - 1 todo
- "Your Todos (0)" - empty list

**Acceptance Criteria**:
- [ ] Accurate count of all todos
- [ ] Count updated after create/delete operations
- [ ] Count matches number of rows in table

---

### FR-008: Description Exclusion

**Requirement**: Descriptions shall NOT be shown in list view.

**Rationale**:
- Descriptions can be long (up to 1000 chars)
- Would break table formatting
- List is for quick overview, not details
- Full details available via `read <id>` command

**What to Show**:
- ✅ ID
- ✅ Status
- ✅ Title (truncated if needed)
- ✅ Created timestamp
- ❌ Description (excluded)

**Acceptance Criteria**:
- [ ] Description not shown in list
- [ ] Table remains compact and scannable
- [ ] Users directed to `read` command for full details

---

## 3. Non-Functional Requirements

### NFR-001: Performance

**Requirement**: List operation shall complete in < 100ms for up to 100 todos.

**Rationale**: List view should feel instant.

**Acceptance Criteria**:
- [ ] List displays in < 100ms for 100 todos
- [ ] No noticeable delay

---

### NFR-002: Usability

**Requirement**: List output shall be easy to scan and understand.

**Usability Standards**:
- Clear column headers
- Aligned columns
- Visual separators
- Consistent formatting
- Readable even with many todos

**Acceptance Criteria**:
- [ ] User can quickly find specific todos
- [ ] Status visually distinct
- [ ] No horizontal scrolling needed
- [ ] Output fits standard terminal width (80 cols)

---

### NFR-003: Consistency

**Requirement**: List format shall be consistent with read operation.

**Consistency Points**:
- Status values same format (pending, completed, cancelled)
- Timestamp format consistent
- Same "no description" handling
- Similar visual separators

**Acceptance Criteria**:
- [ ] User experience consistent across commands
- [ ] No surprises in data representation

---

### NFR-004: Code Quality

**Requirement**: Implementation shall follow Python best practices.

**Example Function**:
```python
def list_todos() -> None:
    """Display all todos in a formatted table.

    Outputs:
        Formatted table of all todos to stdout
        Empty state message if no todos exist
    """
```

**Acceptance Criteria**:
- [ ] Type hints on all functions
- [ ] Google-style docstrings
- [ ] PEP 8 compliance
- [ ] No code duplication

---

## 4. Error Handling

### Error Scenarios

**E-001: Unexpected Arguments**

**Scenario**: User provides arguments to list command
```bash
python todo_cli.py list something
python todo_cli.py list --status pending
```

**Expected Behavior**:
- argparse may ignore extra arguments (depending on setup)
- OR show error if strict parsing enabled
- In Phase I, simple `list` with no arguments

**Acceptance Criteria**:
- [ ] Command works as `list` with no arguments
- [ ] Extra arguments handled gracefully

**Note**: Filtering (e.g., --status, --date) is out of scope for Phase I.

---

## 5. Dependencies

### Internal Dependencies
- **Depends on**: F-P1-001 (Create Todo)
  - Requires todos to exist for meaningful list
  - Uses same data structure

### External Dependencies
- Python standard library: `argparse`

---

## 6. Acceptance Criteria

### Definition of Done

**Feature is complete when**:

- [ ] Command `list` works correctly
- [ ] All todos displayed in table format
- [ ] Table includes ID, status, title, created columns
- [ ] Long titles truncated to 36 chars with "..."
- [ ] Timestamps formatted as "YYYY-MM-DD HH:MM"
- [ ] Todos sorted by ID (ascending)
- [ ] Todo count shown in header
- [ ] Empty list handled with helpful message
- [ ] Descriptions excluded from list view
- [ ] Output fits standard terminal width
- [ ] Code has type hints and docstrings
- [ ] Code follows PEP 8
- [ ] Manual testing demonstrates all scenarios
- [ ] Task IDs referenced in code comments

---

## 7. Testing Scenarios

### Test Case 1: List Multiple Todos
**Setup**: Create 5 todos with various statuses
**Input**: `python todo_cli.py list`
**Expected**:
- Table header: "Your Todos (5)"
- All 5 todos displayed
- Columns aligned
- IDs in ascending order
- All statuses shown correctly

---

### Test Case 2: List Empty Todos
**Setup**: No todos exist
**Input**: `python todo_cli.py list`
**Expected**:
- Header: "Your Todos (0)"
- Message: "No todos yet!"
- Suggestion to create first todo
- No table rows

---

### Test Case 3: List Single Todo
**Setup**: One todo exists
**Input**: `python todo_cli.py list`
**Expected**:
- Header: "Your Todos (1)"
- Table with single row
- All columns present

---

### Test Case 4: Long Title Truncation
**Setup**: Create todo with 100-character title
**Input**: `python todo_cli.py list`
**Expected**:
- Title truncated to 33 chars + "..."
- Table alignment maintained
- Full title available via `read <id>`

---

### Test Case 5: Mixed Statuses
**Setup**: Create todos with pending, completed, cancelled statuses
**Input**: `python todo_cli.py list`
**Expected**:
- All statuses displayed correctly
- No filtering (all shown)
- Status column readable

---

### Test Case 6: After Create
**Setup**:
1. Create 3 todos
2. List
3. Create 1 more
4. List again

**Expected**:
- First list shows 3 todos
- Second list shows 4 todos
- New todo appears with ID 4
- Count updates correctly

---

### Test Case 7: After Delete
**Setup**:
1. Create todos 1, 2, 3
2. Delete todo 2
3. List

**Expected**:
- List shows todos 1, 3 only
- ID 2 not displayed
- Count shows (2)
- Gap in IDs is normal

---

### Test Case 8: Many Todos
**Setup**: Create 20 todos
**Input**: `python todo_cli.py list`
**Expected**:
- All 20 displayed
- Table formatting maintained
- No performance issues
- Scrollable in terminal

---

### Test Case 9: No Description in List
**Setup**: Create todos with and without descriptions
**Input**: `python todo_cli.py list`
**Expected**:
- Descriptions not shown in list
- Table remains compact
- No indication of whether description exists
- Full details via `read` command

---

### Test Case 10: Timestamp Formatting
**Setup**: Create todos at different times
**Input**: `python todo_cli.py list`
**Expected**:
- All timestamps formatted consistently
- Format: "YYYY-MM-DD HH:MM"
- No seconds shown
- Column width consistent

---

## 8. Future Considerations (Out of Scope for Phase I)

### Filtering
- `list --status pending` - Show only pending todos
- `list --status completed` - Show only completed todos
- `list --today` - Show todos created today

### Sorting
- `list --sort title` - Alphabetical by title
- `list --sort status` - Group by status
- `list --sort created` - By creation time (oldest first)

### Pagination
- `list --page 2` - Show page 2 of results
- `list --limit 10` - Show only 10 todos

### Search
- `list --search "groceries"` - Filter by keyword

### Formatting Options
- `list --verbose` - Include descriptions
- `list --compact` - Minimal output
- `list --json` - JSON output for scripting

### Visual Enhancements (Phase II)
- Color-coded status (green=completed, yellow=pending, red=cancelled)
- Icons/emoji for status
- Priority indicators
- Due date column

**Note**: These features may be considered in Phase II or later.

---

**Version**: 1.0
**Status**: Draft - Awaiting Approval
**Last Updated**: 2025-12-29
**Related Specs**: F-P1-001 (Create), F-P1-002 (Read), F-P1-003 (Update), F-P1-004 (Delete)
