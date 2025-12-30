# Phase I Testing Guide

## Quick Start

### Option 1: Automated Test Suite (Recommended)

Run all 19 tests automatically:

```bash
python test_todo_cli.py
```

**What it tests**:
- ✓ Create todos (with/without descriptions)
- ✓ Input validation (empty titles, too long)
- ✓ Read todos by ID
- ✓ Update todos (title, description, status)
- ✓ Delete todos (with ID reuse prevention)
- ✓ List todos (formatted table)
- ✓ Complete CRUD workflow

**Expected Result**: All 19 tests pass

---

### Option 2: Manual Testing

**IMPORTANT**: Phase I uses in-memory storage. Each command is a separate process, so todos don't persist between commands. Use the automated test suite to see everything working together.

---

## Manual Command Reference

### 1. CREATE a Todo

**Simple (title only)**:
```bash
python src/todo_cli.py create "Buy milk"
```

**With description**:
```bash
python src/todo_cli.py create "Team meeting" --description "Discuss Q1 roadmap"
```

**Expected Output**:
```
[SUCCESS] Todo created successfully!

ID: 1
Title: Team meeting
Description: Discuss Q1 roadmap
Status: pending
Created: 2025-12-30T12:00:00
```

---

### 2. READ a Todo

```bash
python src/todo_cli.py read 1
```

**Expected Output**:
```
Todo #1
----------------------------------------

Title: Buy milk
Description: (no description)
Status: pending
Created: 2025-12-30T12:00:00
```

---

### 3. LIST All Todos

```bash
python src/todo_cli.py list
```

**Expected Output**:
```
Your Todos (3)
--------------------------------------------------------------------------------

ID   | Status       | Title                                | Created
--------------------------------------------------------------------------------
1    | pending      | Buy groceries                        | 2025-12-30 12:00
2    | completed    | Team meeting                         | 2025-12-30 12:05
3    | pending      | Finish Phase I                       | 2025-12-30 12:10
--------------------------------------------------------------------------------
```

---

### 4. UPDATE a Todo

**Update title**:
```bash
python src/todo_cli.py update 1 --title "Buy organic milk"
```

**Update status**:
```bash
python src/todo_cli.py update 1 --status completed
```

**Update multiple fields**:
```bash
python src/todo_cli.py update 1 --title "New title" --description "New desc" --status cancelled
```

**Valid statuses**: `pending`, `completed`, `cancelled`

**Expected Output**:
```
[SUCCESS] Todo #1 updated successfully!

Todo #1
----------------------------------------

Title: New title
Description: New desc
Status: cancelled
Created: 2025-12-30T12:00:00
```

---

### 5. DELETE a Todo

```bash
python src/todo_cli.py delete 1
```

**Expected Output**:
```
[SUCCESS] Todo #1 deleted successfully!

Deleted todo: "Buy milk"
```

**Important**: IDs are NEVER reused. If you delete ID 2, the next todo will be ID 4 (not ID 2).

---

## Testing Error Handling

### Test 1: Empty Title

```bash
python src/todo_cli.py create ""
```

**Expected Error**:
```
Error: Title is required and cannot be empty
```

---

### Test 2: Title Too Long

```bash
python src/todo_cli.py create "AAAAAAAAAA..." (201 chars)
```

**Expected Error**:
```
Error: Title must be 200 characters or less (got: 201)
```

---

### Test 3: Invalid Status

```bash
python src/todo_cli.py update 1 --status invalid
```

**Expected Error**:
```
Error: Status must be one of: pending, completed, cancelled (got: 'invalid')
```

---

### Test 4: Non-existent Todo

```bash
python src/todo_cli.py read 999
```

**Expected Error**:
```
Error: Todo with ID 999 not found
Available IDs: 1, 3, 4
```

---

## Get Help

### General help:
```bash
python src/todo_cli.py --help
```

### Command-specific help:
```bash
python src/todo_cli.py create --help
python src/todo_cli.py read --help
python src/todo_cli.py update --help
python src/todo_cli.py delete --help
python src/todo_cli.py list --help
```

---

## Understanding Phase I Limitations

### In-Memory Storage

Phase I uses **in-memory storage** by design:

- Each CLI command runs in a **separate Python process**
- Data is stored in a Python list: `todos = []`
- When the process exits, data is lost
- This is **intentional** for Phase I

**Why?**
- Phase I focuses on core logic and validation
- Demonstrates proper CLI architecture
- Foundation for Phase II (which adds database persistence)

**Solution for Testing**:
- Use `test_todo_cli.py` which runs all operations in a single process
- This demonstrates todos persisting within a session
- Phase II will add Neon DB for real persistence

---

## Verification Checklist

After running `python test_todo_cli.py`, you should see:

- ✓ CREATE FEATURE: ALL TESTS PASSED (5/5)
- ✓ READ FEATURE: ALL TESTS PASSED (3/3)
- ✓ LIST FEATURE: ALL TESTS PASSED (1/1)
- ✓ UPDATE FEATURE: ALL TESTS PASSED (6/6)
- ✓ DELETE FEATURE: ALL TESTS PASSED (4/4)
- ✓ INTEGRATION TEST: PASSED (1/1)

**Total**: 19/19 tests passed (100%)

---

## Troubleshooting

### Issue: "python not found"

**Solution**: Try `python3` instead:
```bash
python3 src/todo_cli.py --help
```

---

### Issue: "Module not found"

**Solution**: Make sure you're in the project root:
```bash
cd "C:\Users\pc\Desktop\New folder (2)"
python test_todo_cli.py
```

---

### Issue: "Can't see multiple todos"

**This is expected for Phase I!**

Individual commands don't persist data. Use the test suite:
```bash
python test_todo_cli.py
```

The test suite runs everything in one session, so you'll see all features working together.

---

## Next Steps

### After Testing Phase I

1. ✓ Verify all tests pass
2. ✓ Review the code in `src/todo_cli.py`
3. ✓ Check specifications in `specs/`
4. ✓ Read `README.md` for project overview

### Ready for Phase II?

Phase II adds:
- **Database**: Neon PostgreSQL (data persists!)
- **Backend**: FastAPI REST API
- **Frontend**: Next.js 16 web interface
- **Auth**: Better Auth with JWT

---

## Summary

**Automated Testing** (Recommended):
```bash
python test_todo_cli.py
```

**Manual Commands**:
```bash
# Create
python src/todo_cli.py create "Buy milk"

# Read
python src/todo_cli.py read 1

# Update
python src/todo_cli.py update 1 --status completed

# Delete
python src/todo_cli.py delete 1

# List
python src/todo_cli.py list
```

**Help**:
```bash
python src/todo_cli.py --help
python src/todo_cli.py create --help
```

---

**Phase I Status**: Complete ✓
**Tests**: 19/19 passing ✓
**Ready for**: Phase II ✓
