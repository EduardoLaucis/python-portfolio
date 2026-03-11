# CLI Todo App

A command-line task manager that stores tasks in a local JSON file.

## Features

- Add, list, complete, and delete tasks
- Persistent storage via `tasks.json`
- Filter to show only pending tasks

## Usage

```bash
# Add a task
python todo.py add "Buy groceries"

# List all tasks
python todo.py list

# Show only pending tasks
python todo.py list --pending

# Mark task #1 as done
python todo.py done 1

# Delete task #2
python todo.py delete 2

# Remove all completed tasks
python todo.py clear
```

## No external dependencies required.
