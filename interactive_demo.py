#!/usr/bin/env python3
"""
Interactive Todo CLI Demo
Run this to manually test all features in a single session
"""

import sys
from src.todo_cli import (
    create_todo,
    read_todo,
    update_todo,
    delete_todo,
    list_todos,
    format_todo_display,
    format_todo_table,
    todos
)

def print_separator():
    print("=" * 80)

def print_menu():
    print_separator()
    print("TODO CLI - INTERACTIVE DEMO")
    print_separator()
    print("Commands:")
    print("  1. create   - Create a new todo")
    print("  2. read     - Read a todo by ID")
    print("  3. update   - Update a todo")
    print("  4. delete   - Delete a todo")
    print("  5. list     - List all todos")
    print("  6. help     - Show this menu")
    print("  7. exit     - Exit the program")
    print_separator()

def handle_create():
    print("\n>>> CREATE TODO")
    title = input("Enter title: ").strip()

    if not title:
        print("[ERROR] Title cannot be empty!")
        return

    description = input("Enter description (optional, press Enter to skip): ").strip()

    try:
        todo = create_todo(title, description if description else "")
        print("\n[SUCCESS] Todo created successfully!\n")
        print(format_todo_display(todo))
    except ValueError as e:
        print(f"\n[ERROR] {e}")

def handle_read():
    print("\n>>> READ TODO")

    if not todos:
        print("[INFO] No todos available. Create one first!")
        return

    try:
        todo_id = int(input("Enter todo ID: "))
        todo = read_todo(todo_id)
        print()
        print(format_todo_display(todo))
    except ValueError as e:
        print(f"\n[ERROR] {e}")
    except Exception as e:
        print(f"\n[ERROR] Please enter a valid number")

def handle_update():
    print("\n>>> UPDATE TODO")

    if not todos:
        print("[INFO] No todos available. Create one first!")
        return

    try:
        todo_id = int(input("Enter todo ID: "))

        print("\nWhat do you want to update? (press Enter to skip)")
        new_title = input("New title: ").strip()
        new_description = input("New description: ").strip()
        print("New status (pending/completed/cancelled): ", end="")
        new_status = input().strip()

        # Build kwargs
        kwargs = {}
        if new_title:
            kwargs['title'] = new_title
        if new_description:
            kwargs['description'] = new_description
        if new_status:
            kwargs['status'] = new_status

        if not kwargs:
            print("\n[ERROR] No fields provided to update!")
            return

        updated_todo = update_todo(todo_id, **kwargs)
        print("\n[SUCCESS] Todo updated successfully!\n")
        print(format_todo_display(updated_todo))
    except ValueError as e:
        print(f"\n[ERROR] {e}")
    except Exception as e:
        print(f"\n[ERROR] Invalid input: {e}")

def handle_delete():
    print("\n>>> DELETE TODO")

    if not todos:
        print("[INFO] No todos available.")
        return

    try:
        todo_id = int(input("Enter todo ID to delete: "))
        deleted_todo = delete_todo(todo_id)
        print(f"\n[SUCCESS] Todo #{deleted_todo['id']} deleted: \"{deleted_todo['title']}\"")
    except ValueError as e:
        print(f"\n[ERROR] {e}")
    except Exception as e:
        print(f"\n[ERROR] Please enter a valid number")

def handle_list():
    print("\n>>> LIST TODOS\n")

    if not todos:
        print("No todos yet. Create your first todo!")
        return

    print(format_todo_table(todos))

def main():
    """Interactive demo main loop"""
    print("\n" + "=" * 80)
    print("WELCOME TO TODO CLI - INTERACTIVE DEMO")
    print("=" * 80)
    print("\nYou can manually test all features in this session.")
    print("Data will persist as long as this program is running.")
    print("\nType 'help' to see available commands, or 'exit' to quit.\n")

    while True:
        try:
            command = input("\nEnter command (or 'help'): ").strip().lower()

            if command in ['exit', 'quit', 'q']:
                print("\n[INFO] Goodbye! Thanks for testing!")
                break

            elif command in ['help', 'h', '6']:
                print_menu()

            elif command in ['create', '1']:
                handle_create()

            elif command in ['read', '2']:
                handle_read()

            elif command in ['update', '3']:
                handle_update()

            elif command in ['delete', '4']:
                handle_delete()

            elif command in ['list', '5']:
                handle_list()

            else:
                print(f"[ERROR] Unknown command: '{command}'. Type 'help' for available commands.")

        except KeyboardInterrupt:
            print("\n\n[INFO] Exiting... Goodbye!")
            break
        except Exception as e:
            print(f"\n[ERROR] Unexpected error: {e}")

if __name__ == "__main__":
    main()
