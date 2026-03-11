"""
CLI Todo App — manage tasks from the terminal with JSON persistence.

Usage:
    python todo.py add "Buy groceries"
    python todo.py list
    python todo.py done 1
    python todo.py delete 1
    python todo.py clear
"""

import argparse
import json
import os
from datetime import datetime

STORAGE_FILE = os.path.join(os.path.dirname(__file__), "tasks.json")


def load_tasks() -> list:
    if not os.path.exists(STORAGE_FILE):
        return []
    with open(STORAGE_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks: list):
    with open(STORAGE_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(description: str):
    tasks = load_tasks()
    task = {
        "id": (tasks[-1]["id"] + 1) if tasks else 1,
        "description": description,
        "done": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"[+] Task #{task['id']} added: {description}")


def list_tasks(show_all: bool = True):
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet. Add one with: python todo.py add \"Your task\"")
        return
    print(f"\n{'ID':<5} {'Status':<10} {'Created':<18} Description")
    print("-" * 60)
    for task in tasks:
        if not show_all and task["done"]:
            continue
        status = "[x]" if task["done"] else "[ ]"
        print(f"{task['id']:<5} {status:<10} {task['created_at']:<18} {task['description']}")
    print()


def mark_done(task_id: int):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            print(f"[✓] Task #{task_id} marked as done.")
            return
    print(f"[!] Task #{task_id} not found.")


def delete_task(task_id: int):
    tasks = load_tasks()
    updated = [t for t in tasks if t["id"] != task_id]
    if len(updated) == len(tasks):
        print(f"[!] Task #{task_id} not found.")
        return
    save_tasks(updated)
    print(f"[-] Task #{task_id} deleted.")


def clear_done():
    tasks = load_tasks()
    remaining = [t for t in tasks if not t["done"]]
    removed = len(tasks) - len(remaining)
    save_tasks(remaining)
    print(f"[✓] Cleared {removed} completed task(s).")


def main():
    parser = argparse.ArgumentParser(
        description="A simple CLI Todo App",
        formatter_class=argparse.RawTextHelpFormatter,
    )
    subparsers = parser.add_subparsers(dest="command")

    add_p = subparsers.add_parser("add", help="Add a new task")
    add_p.add_argument("description", help="Task description")

    list_p = subparsers.add_parser("list", help="List tasks")
    list_p.add_argument("--pending", action="store_true", help="Show only pending tasks")

    done_p = subparsers.add_parser("done", help="Mark a task as done")
    done_p.add_argument("id", type=int, help="Task ID")

    del_p = subparsers.add_parser("delete", help="Delete a task")
    del_p.add_argument("id", type=int, help="Task ID")

    subparsers.add_parser("clear", help="Remove all completed tasks")

    args = parser.parse_args()

    if args.command == "add":
        add_task(args.description)
    elif args.command == "list":
        list_tasks(show_all=not args.pending)
    elif args.command == "done":
        mark_done(args.id)
    elif args.command == "delete":
        delete_task(args.id)
    elif args.command == "clear":
        clear_done()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
