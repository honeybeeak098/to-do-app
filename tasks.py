"""
Task management module for Todo CLI App
Handles all CRUD operations and file persistence
"""

import json
import os
from typing import List, Dict, Optional
from datetime import datetime

TASKS_FILE = "tasks.json"


def load_tasks() -> List[Dict]:
    """Load tasks from JSON file. Returns empty list if file doesn't exist."""
    if not os.path.exists(TASKS_FILE):
        return []

    try:
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        print(f"Warning: Could not load tasks file. Starting fresh. Error: {e}")
        return []


def save_tasks(tasks: List[Dict]) -> None:
    """Save tasks to JSON file."""
    try:
        with open(TASKS_FILE, 'w') as f:
            json.dump(tasks, f, indent=2)
    except IOError as e:
        print(f"Error: Could not save tasks. {e}")


def get_next_id(tasks: List[Dict]) -> int:
    """Generate next available task ID."""
    if not tasks:
        return 1
    return max(task['id'] for task in tasks) + 1


def add_task(tasks: List[Dict], title: str, description: str = "", priority: str = "medium", due_date: str = "") -> Dict:
    """
    Add a new task to the list.

    Args:
        tasks: Current list of tasks
        title: Task title (required)
        description: Task description (optional)
        priority: Task priority - low, medium, or high (default: medium)
        due_date: Due date as string (optional)

    Returns:
        The newly created task dictionary
    """
    valid_priorities = ["low", "medium", "high"]
    if priority.lower() not in valid_priorities:
        priority = "medium"

    task = {
        "id": get_next_id(tasks),
        "title": title,
        "description": description,
        "priority": priority.lower(),
        "done": False,
        "due_date": due_date,
        "completion_date": ""
    }

    tasks.append(task)
    save_tasks(tasks)
    return task


def list_tasks(tasks: List[Dict], show_all: bool = True) -> None:
    """
    Display all tasks in a formatted table.

    Args:
        tasks: List of tasks to display
        show_all: If True, show all tasks; if False, show only incomplete tasks
    """
    if not tasks:
        print("\nNo tasks found.")
        return

    filtered_tasks = tasks if show_all else [t for t in tasks if not t['done']]

    if not filtered_tasks:
        print("\nNo tasks to display.")
        return

    print("\n" + "="*80)
    print(f"{'ID':<5} {'Title':<30} {'Priority':<10} {'Status':<10}")
    print("="*80)

    for task in filtered_tasks:
        status = "[Done]" if task['done'] else "Pending"
        priority_display = task['priority'].upper()
        print(f"{task['id']:<5} {task['title'][:30]:<30} {priority_display:<10} {status:<10}")

    print("="*80)


def find_task_by_id(tasks: List[Dict], task_id: int) -> Optional[Dict]:
    """Find and return a task by its ID."""
    for task in tasks:
        if task['id'] == task_id:
            return task
    return None


def mark_task_complete(tasks: List[Dict], task_id: int, complete: bool = True) -> bool:
    """
    Mark a task as complete or incomplete.

    Args:
        tasks: List of tasks
        task_id: ID of the task to update
        complete: True to mark complete, False to mark incomplete

    Returns:
        True if successful, False if task not found
    """
    task = find_task_by_id(tasks, task_id)
    if task is None:
        return False

    task['done'] = complete

    # Set completion date when marking complete, clear it when marking incomplete
    if complete:
        task['completion_date'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    else:
        task['completion_date'] = ""

    save_tasks(tasks)
    return True


def update_task(tasks: List[Dict], task_id: int, title: Optional[str] = None,
                description: Optional[str] = None, priority: Optional[str] = None,
                due_date: Optional[str] = None) -> bool:
    """
    Update task properties.

    Args:
        tasks: List of tasks
        task_id: ID of the task to update
        title: New title (optional)
        description: New description (optional)
        priority: New priority (optional)
        due_date: New due date (optional)

    Returns:
        True if successful, False if task not found
    """
    task = find_task_by_id(tasks, task_id)
    if task is None:
        return False

    if title is not None:
        task['title'] = title
    if description is not None:
        task['description'] = description
    if priority is not None:
        valid_priorities = ["low", "medium", "high"]
        if priority.lower() in valid_priorities:
            task['priority'] = priority.lower()
    if due_date is not None:
        task['due_date'] = due_date

    save_tasks(tasks)
    return True


def delete_task(tasks: List[Dict], task_id: int) -> bool:
    """
    Delete a task by ID.

    Args:
        tasks: List of tasks
        task_id: ID of the task to delete

    Returns:
        True if successful, False if task not found
    """
    task = find_task_by_id(tasks, task_id)
    if task is None:
        return False

    tasks.remove(task)
    save_tasks(tasks)
    return True


def view_task_details(tasks: List[Dict], task_id: int) -> None:
    """Display detailed information about a specific task."""
    task = find_task_by_id(tasks, task_id)
    if task is None:
        print(f"\nError: Task with ID {task_id} not found.")
        return

    print("\n" + "="*50)
    print(f"Task ID: {task['id']}")
    print(f"Title: {task['title']}")
    print(f"Description: {task['description'] if task['description'] else 'N/A'}")
    print(f"Priority: {task['priority'].upper()}")
    print(f"Status: {'Completed' if task['done'] else 'Pending'}")
    print(f"Due Date: {task.get('due_date', 'N/A') if task.get('due_date') else 'N/A'}")
    print(f"Completion Date: {task.get('completion_date', 'N/A') if task.get('completion_date') else 'N/A'}")
    print("="*50)


def sort_tasks_by_priority(tasks: List[Dict]) -> List[Dict]:
    """
    Sort tasks by priority (high -> medium -> low) and return sorted list.

    Args:
        tasks: List of tasks to sort

    Returns:
        Sorted list of tasks (original list remains unchanged)
    """
    # Define priority order: high=3, medium=2, low=1
    priority_order = {"high": 3, "medium": 2, "low": 1}

    # Sort by priority (descending) and then by ID (ascending) for consistent ordering
    sorted_tasks = sorted(
        tasks,
        key=lambda task: (-priority_order.get(task['priority'], 0), task['id'])
    )

    return sorted_tasks


def search_tasks(tasks: List[Dict], keyword: str) -> List[Dict]:
    """
    Search for tasks containing the keyword in title or description.

    Args:
        tasks: List of tasks to search
        keyword: Search term to look for (case-insensitive)

    Returns:
        List of tasks matching the search keyword
    """
    if not keyword:
        return tasks

    keyword_lower = keyword.lower()
    matching_tasks = []

    for task in tasks:
        title_match = keyword_lower in task['title'].lower()
        description_match = keyword_lower in task.get('description', '').lower()

        if title_match or description_match:
            matching_tasks.append(task)

    return matching_tasks


def filter_tasks(tasks: List[Dict], status: str) -> List[Dict]:
    """
    Filter tasks by completion status.

    Args:
        tasks: List of tasks to filter
        status: 'completed' or 'pending'

    Returns:
        List of tasks matching the status filter
    """
    status_lower = status.lower()

    if status_lower == 'completed':
        return [task for task in tasks if task['done']]
    elif status_lower == 'pending':
        return [task for task in tasks if not task['done']]
    else:
        return tasks
