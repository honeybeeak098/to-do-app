"""
Todo CLI App - Main Entry Point
A simple command-line todo list manager with file persistence
"""

import tasks

# ANSI color codes for colorful output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    RESET = '\033[0m'
    BOLD = '\033[1m'


def display_menu():
    """Display the main menu options."""
    print("\n" + "="*60)
    print(f"{Colors.BOLD}{Colors.CYAN}           TODO CLI APP{Colors.RESET}")
    print("="*60)
    print("1. Add Task")
    print("2. List Tasks (with sub-menu)")
    print("3. Search Tasks")
    print("4. View Task Details")
    print("5. Mark Task Complete")
    print("6. Mark Task Incomplete")
    print("7. Update Task")
    print("8. Delete Task")
    print("9. Sort Tasks by Priority")
    print("10. Exit")
    print("="*60)


def display_list_submenu():
    """Display the list tasks sub-menu."""
    print("\n" + "-"*60)
    print(f"{Colors.BOLD}List Tasks - Choose Option:{Colors.RESET}")
    print("-"*60)
    print("A. All Tasks")
    print("B. Completed Tasks")
    print("C. Pending Tasks")
    print("-"*60)


def get_task_input():
    """Get task details from user input."""
    title = input("Enter task title: ").strip()
    if not title:
        print(f"{Colors.RED}Error: Title cannot be empty.{Colors.RESET}")
        return None

    description = input("Enter description (optional, press Enter to skip): ").strip()

    priority = input("Enter priority (low/medium/high, default: medium): ").strip().lower()
    if priority not in ["low", "medium", "high"]:
        priority = "medium"

    due_date = input("Enter due date (optional, e.g., 2024-12-31): ").strip()

    return title, description, priority, due_date


def display_tasks_table(task_list):
    """Display tasks in a colorful, aligned table format."""
    if not task_list:
        print(f"\n{Colors.YELLOW}No tasks to display.{Colors.RESET}")
        return

    print("\n" + "="*100)
    print(f"{Colors.BOLD}{'ID':<5} {'Status':<12} {'Priority':<10} {'Due Date':<12} {'Title':<40}{Colors.RESET}")
    print("="*100)

    for task in task_list:
        # Color-coded status
        if task['done']:
            status = f"{Colors.GREEN}[Done]{Colors.RESET}"
        else:
            status = f"{Colors.RED}[Pending]{Colors.RESET}"

        # Priority display
        priority = task['priority'].upper()
        if priority == "HIGH":
            priority_display = f"{Colors.RED}{priority}{Colors.RESET}"
        elif priority == "MEDIUM":
            priority_display = f"{Colors.YELLOW}{priority}{Colors.RESET}"
        else:
            priority_display = f"{Colors.BLUE}{priority}{Colors.RESET}"

        # Due date
        due_date = task.get('due_date', 'N/A')
        if not due_date:
            due_date = 'N/A'

        # Title (truncate if too long)
        title = task['title'][:40]

        # Print row with proper spacing (accounting for color codes)
        print(f"{task['id']:<5} {status:<22} {priority_display:<20} {due_date:<12} {title:<40}")

    print("="*100)


def handle_add_task(task_list):
    """Handle adding a new task."""
    print(f"\n{Colors.BOLD}--- Add New Task ---{Colors.RESET}")
    task_data = get_task_input()

    if task_data is None:
        return

    title, description, priority, due_date = task_data
    task = tasks.add_task(task_list, title, description, priority, due_date)
    print(f"\n{Colors.GREEN}Task added successfully! (ID: {task['id']}){Colors.RESET}")


def handle_list_tasks(task_list):
    """Handle listing tasks with sub-menu."""
    display_list_submenu()
    choice = input("\nEnter your choice (A/B/C): ").strip().upper()

    if choice == "A":
        print(f"\n{Colors.BOLD}--- All Tasks ---{Colors.RESET}")
        display_tasks_table(task_list)
    elif choice == "B":
        print(f"\n{Colors.BOLD}--- Completed Tasks ---{Colors.RESET}")
        completed_tasks = tasks.filter_tasks(task_list, 'completed')
        display_tasks_table(completed_tasks)
    elif choice == "C":
        print(f"\n{Colors.BOLD}--- Pending Tasks ---{Colors.RESET}")
        pending_tasks = tasks.filter_tasks(task_list, 'pending')
        display_tasks_table(pending_tasks)
    else:
        print(f"{Colors.RED}Invalid choice. Please enter A, B, or C.{Colors.RESET}")


def handle_search_tasks(task_list):
    """Handle searching for tasks by keyword."""
    print(f"\n{Colors.BOLD}--- Search Tasks ---{Colors.RESET}")
    keyword = input("Enter search keyword: ").strip()

    if not keyword:
        print(f"{Colors.YELLOW}No keyword entered.{Colors.RESET}")
        return

    matching_tasks = tasks.search_tasks(task_list, keyword)

    if matching_tasks:
        print(f"\n{Colors.GREEN}Found {len(matching_tasks)} task(s) matching '{keyword}':{Colors.RESET}")
        display_tasks_table(matching_tasks)
    else:
        print(f"\n{Colors.YELLOW}No tasks found matching '{keyword}'.{Colors.RESET}")


def handle_view_task(task_list):
    """Handle viewing task details."""
    print(f"\n{Colors.BOLD}--- View Task Details ---{Colors.RESET}")
    try:
        task_id = int(input("Enter task ID: ").strip())
        task = tasks.find_task_by_id(task_list, task_id)

        if task is None:
            print(f"\n{Colors.RED}Error: Task with ID {task_id} not found.{Colors.RESET}")
            return

        # Display detailed task information with colors
        print("\n" + "="*60)
        print(f"{Colors.BOLD}Task Details:{Colors.RESET}")
        print("="*60)
        print(f"ID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Description: {task.get('description', 'N/A') if task.get('description') else 'N/A'}")

        priority = task['priority'].upper()
        if priority == "HIGH":
            print(f"Priority: {Colors.RED}{priority}{Colors.RESET}")
        elif priority == "MEDIUM":
            print(f"Priority: {Colors.YELLOW}{priority}{Colors.RESET}")
        else:
            print(f"Priority: {Colors.BLUE}{priority}{Colors.RESET}")

        if task['done']:
            print(f"Status: {Colors.GREEN}Completed{Colors.RESET}")
        else:
            print(f"Status: {Colors.RED}Pending{Colors.RESET}")

        print(f"Due Date: {task.get('due_date', 'N/A') if task.get('due_date') else 'N/A'}")
        print(f"Completion Date: {task.get('completion_date', 'N/A') if task.get('completion_date') else 'N/A'}")
        print("="*60)

    except ValueError:
        print(f"{Colors.RED}Error: Invalid ID. Please enter a number.{Colors.RESET}")


def handle_mark_complete(task_list):
    """Handle marking a task as complete."""
    print(f"\n{Colors.BOLD}--- Mark Task Complete ---{Colors.RESET}")
    try:
        task_id = int(input("Enter task ID to mark complete: ").strip())
        if tasks.mark_task_complete(task_list, task_id, True):
            print(f"\n{Colors.GREEN}Task {task_id} marked as complete!{Colors.RESET}")
        else:
            print(f"\n{Colors.RED}Error: Task with ID {task_id} not found.{Colors.RESET}")
    except ValueError:
        print(f"{Colors.RED}Error: Invalid ID. Please enter a number.{Colors.RESET}")


def handle_mark_incomplete(task_list):
    """Handle marking a task as incomplete."""
    print(f"\n{Colors.BOLD}--- Mark Task Incomplete ---{Colors.RESET}")
    try:
        task_id = int(input("Enter task ID to mark incomplete: ").strip())
        if tasks.mark_task_complete(task_list, task_id, False):
            print(f"\n{Colors.YELLOW}Task {task_id} marked as incomplete!{Colors.RESET}")
        else:
            print(f"\n{Colors.RED}Error: Task with ID {task_id} not found.{Colors.RESET}")
    except ValueError:
        print(f"{Colors.RED}Error: Invalid ID. Please enter a number.{Colors.RESET}")


def handle_update_task(task_list):
    """Handle updating task properties."""
    print(f"\n{Colors.BOLD}--- Update Task ---{Colors.RESET}")
    try:
        task_id = int(input("Enter task ID to update: ").strip())

        # Check if task exists first
        task = tasks.find_task_by_id(task_list, task_id)
        if task is None:
            print(f"\n{Colors.RED}Error: Task with ID {task_id} not found.{Colors.RESET}")
            return

        # Display current task details
        print(f"\n{Colors.CYAN}Current task: {task['title']}{Colors.RESET}")
        print("Leave fields blank to keep current values.\n")

        title = input("Enter new title (or press Enter to skip): ").strip()
        description = input("Enter new description (or press Enter to skip): ").strip()
        priority = input("Enter new priority (low/medium/high, or press Enter to skip): ").strip().lower()
        due_date = input("Enter new due date (or press Enter to skip): ").strip()

        # Only update if values were provided
        title = title if title else None
        description = description if description else None
        priority = priority if priority in ["low", "medium", "high"] else None
        due_date = due_date if due_date else None

        if tasks.update_task(task_list, task_id, title, description, priority, due_date):
            print(f"\n{Colors.GREEN}Task {task_id} updated successfully!{Colors.RESET}")
        else:
            print(f"\n{Colors.RED}Error: Could not update task {task_id}.{Colors.RESET}")
    except ValueError:
        print(f"{Colors.RED}Error: Invalid ID. Please enter a number.{Colors.RESET}")


def handle_delete_task(task_list):
    """Handle deleting a task."""
    print(f"\n{Colors.BOLD}--- Delete Task ---{Colors.RESET}")
    try:
        task_id = int(input("Enter task ID to delete: ").strip())

        # Show task details before deletion
        task = tasks.find_task_by_id(task_list, task_id)
        if task is None:
            print(f"\n{Colors.RED}Error: Task with ID {task_id} not found.{Colors.RESET}")
            return

        print(f"\n{Colors.YELLOW}Task to delete: {task['title']}{Colors.RESET}")
        confirm = input("Are you sure you want to delete this task? (yes/no): ").strip().lower()

        if confirm in ["yes", "y"]:
            if tasks.delete_task(task_list, task_id):
                print(f"\n{Colors.GREEN}Task {task_id} deleted successfully!{Colors.RESET}")
            else:
                print(f"\n{Colors.RED}Error: Could not delete task {task_id}.{Colors.RESET}")
        else:
            print(f"\n{Colors.CYAN}Deletion cancelled.{Colors.RESET}")
    except ValueError:
        print(f"{Colors.RED}Error: Invalid ID. Please enter a number.{Colors.RESET}")


def handle_sort_by_priority(task_list):
    """Handle sorting tasks by priority."""
    print(f"\n{Colors.BOLD}--- Tasks Sorted by Priority ---{Colors.RESET}")
    print(f"{Colors.CYAN}(High -> Medium -> Low){Colors.RESET}")

    if not task_list:
        print(f"\n{Colors.YELLOW}No tasks to sort.{Colors.RESET}")
        return

    sorted_tasks = tasks.sort_tasks_by_priority(task_list)
    display_tasks_table(sorted_tasks)


def main():
    """Main application loop."""
    print(f"\n{Colors.BOLD}{Colors.CYAN}Welcome to Todo CLI App!{Colors.RESET}")

    # Load existing tasks
    task_list = tasks.load_tasks()
    print(f"Loaded {Colors.GREEN}{len(task_list)}{Colors.RESET} existing task(s).")

    while True:
        display_menu()

        choice = input(f"\n{Colors.BOLD}Enter your choice (1-10): {Colors.RESET}").strip()

        if choice == "1":
            handle_add_task(task_list)
        elif choice == "2":
            handle_list_tasks(task_list)
        elif choice == "3":
            handle_search_tasks(task_list)
        elif choice == "4":
            handle_view_task(task_list)
        elif choice == "5":
            handle_mark_complete(task_list)
        elif choice == "6":
            handle_mark_incomplete(task_list)
        elif choice == "7":
            handle_update_task(task_list)
        elif choice == "8":
            handle_delete_task(task_list)
        elif choice == "9":
            handle_sort_by_priority(task_list)
        elif choice == "10":
            print(f"\n{Colors.BOLD}{Colors.GREEN}Thank you for using Todo CLI App. Goodbye!{Colors.RESET}")
            break
        else:
            print(f"\n{Colors.RED}Invalid choice. Please enter a number between 1 and 10.{Colors.RESET}")


if __name__ == "__main__":
    main()
