# Todo CLI App

A feature-rich command-line todo list manager built with Python for hackathons and personal productivity. Features colorful output, advanced filtering, keyword search, and file persistence.

## Features

### Core Features
- **Add Tasks**: Create tasks with title, optional description, priority levels (low, medium, high), and due dates
- **List Tasks with Sub-Menu**: View all tasks, completed only, or pending only through an intuitive sub-menu
- **Search Tasks**: Find tasks by keyword in title or description
- **View Details**: Display comprehensive information about any task including completion dates
- **Mark Complete/Incomplete**: Toggle task completion status with automatic timestamp tracking
- **Update Tasks**: Modify task properties (title, description, priority, due date)
- **Delete Tasks**: Remove tasks with confirmation prompt
- **Sort by Priority**: Display tasks organized by importance (High → Medium → Low)

### Bonus Features
- **File Persistence**: All tasks automatically saved to `tasks.json` - data persists between sessions
- **Keyword Search**: Quickly find tasks containing specific words in title or description
- **Status Filtering**: Filter tasks by completion status (completed/pending)
- **Colorful CLI Output**:
  - Green text for completed tasks ([Done])
  - Red text for pending tasks ([Pending])
  - Color-coded priorities (High=Red, Medium=Yellow, Low=Blue)
  - Enhanced visual feedback throughout the interface
- **Due Dates & Completion Tracking**: Track when tasks are due and when they were completed
- **Clean Table Layout**: Aligned, professional display showing ID, Status, Priority, Due Date, and Title

## Project Structure

```
todo-cli/
├── main.py         # Main entry point with menu loop and colorful CLI interface
├── tasks.py        # Core task management logic and file operations
├── tasks.json      # Automatically created data file (JSON format)
└── README.md       # This file
```

## Installation

1. Ensure you have Python 3.7 or higher installed:
   ```bash
   python --version
   ```

2. Navigate to the project directory:
   ```bash
   cd todo-cli
   ```

3. No external dependencies required - uses only Python standard library!

## Usage

Run the application:
```bash
python main.py
```

### Menu Options

```
1. Add Task                      - Create a new task with all details
2. List Tasks (with sub-menu)    - View tasks filtered by status
3. Search Tasks                  - Find tasks by keyword
4. View Task Details             - Display full task information
5. Mark Task Complete            - Mark a task as done
6. Mark Task Incomplete          - Revert a task to pending
7. Update Task                   - Modify task properties
8. Delete Task                   - Remove a task (with confirmation)
9. Sort Tasks by Priority        - View tasks by importance
10. Exit                         - Quit the application
```

### List Tasks Sub-Menu

When you select option 2 (List Tasks), you'll see:
```
A. All Tasks         - Display every task
B. Completed Tasks   - Show only finished tasks
C. Pending Tasks     - Show only incomplete tasks
```

### Example Workflow

```
1. Add a task:
   - Title: "Fix authentication bug"
   - Description: "Users can't log in with SSO"
   - Priority: high
   - Due Date: 2024-12-31

2. List all tasks to see your task with colorful status

3. Search for "authentication" to find related tasks

4. Mark task complete when done (completion date auto-recorded)

5. Sort by priority to focus on important tasks

6. Delete old completed tasks as needed
```

## Data Structure

Each task is stored as a dictionary with the following fields:

```python
{
    "id": 1,                                    # Unique task identifier
    "title": "Task title",                      # Required
    "description": "Task details",              # Optional
    "priority": "high",                         # low, medium, or high
    "done": false,                              # Completion status
    "due_date": "2024-12-31",                   # Optional due date
    "completion_date": "2024-12-15 14:30:00"    # Auto-set when completed
}
```

## Colorful Output

The app uses ANSI escape codes for enhanced visual feedback:

- **Status Colors**:
  - `[Done]` appears in green
  - `[Pending]` appears in red

- **Priority Colors**:
  - `HIGH` priority in red
  - `MEDIUM` priority in yellow
  - `LOW` priority in blue

- **Messages**:
  - Success messages in green
  - Error messages in red
  - Warnings in yellow
  - Info messages in cyan

## File Persistence

- Tasks are automatically saved to `tasks.json` after every operation
- The JSON file is created automatically on first use
- Data persists between application sessions
- Human-readable format (formatted JSON with indentation)
- Includes all task fields: id, title, description, priority, done, due_date, completion_date

## Error Handling

The application includes comprehensive error handling for:
- Invalid menu choices
- Non-existent task IDs
- Empty task titles
- Invalid priority values
- File I/O errors
- JSON parsing errors
- Invalid date formats
- Invalid user input

## Clean Code Practices

- Separate modules for concerns (UI vs logic)
- Descriptive function names with clear purposes
- Type hints for better code clarity
- Comprehensive docstrings for all functions
- Input validation and error handling
- User-friendly confirmation messages
- Color-coded visual feedback

## Use of Claude Code

This project was developed with assistance from **Claude Code**, Anthropic's AI-powered coding assistant. Claude Code significantly contributed to:

### ANSI Color Integration
Claude Code helped implement the colorful CLI output using ANSI escape codes. Specifically:
- Designed the `Colors` class with appropriate ANSI codes for different colors (green, red, yellow, blue, cyan)
- Integrated color codes throughout the user interface for status indicators, priority levels, and feedback messages
- Ensured proper color reset codes to prevent color bleeding across the terminal
- Implemented color-aware string formatting to maintain proper table alignment despite invisible ANSI characters

### Search Algorithm Logic
Claude Code assisted in developing the `search_tasks()` function with the following optimizations:
- **Case-insensitive matching**: Converts both search keyword and task content to lowercase for flexible searching
- **Multi-field search**: Searches across both title and description fields to maximize findability
- **Defensive programming**: Uses `.get()` method to safely handle tasks that may not have description fields
- **Efficient filtering**: Uses list comprehension for clean, readable, and performant code
- **Empty keyword handling**: Returns all tasks when no keyword provided, preventing edge case errors

### Additional Contributions
- **Sub-menu design**: Created intuitive sub-menu structure for listing tasks with filtering options
- **Table layout**: Designed aligned table format with proper column spacing and color code compensation
- **Date handling**: Implemented automatic timestamp generation for completion dates using Python's datetime module
- **Filter function**: Developed clean status filtering logic for completed/pending task separation
- **Code organization**: Structured the codebase with clear separation between UI logic (main.py) and business logic (tasks.py)
- **Error handling**: Added comprehensive input validation and user-friendly error messages

Claude Code provided intelligent suggestions, caught potential bugs, and helped maintain code quality throughout the development process.

## Bonus Features Summary

1. **Persistence** ✓
   - JSON file storage (`tasks.json`)
   - Automatic save on all operations
   - Data survives app restarts

2. **Keyword Search** ✓
   - Search in title and description
   - Case-insensitive matching
   - Shows count of matching tasks

3. **Status Filtering** ✓
   - Filter by completed/pending
   - Accessible through list sub-menu
   - Clean, focused views

4. **Colorful CLI Output** ✓
   - ANSI escape codes for colors
   - Status colors (green/red)
   - Priority colors (red/yellow/blue)
   - Enhanced user experience

5. **Date Tracking** ✓
   - Optional due dates
   - Automatic completion timestamps
   - Displayed in task details

6. **Sort by Priority** ✓
   - High → Medium → Low ordering
   - Maintains ID order within same priority
   - Non-destructive sorting

## Tips for Hackathons

- All core and bonus functionality implemented and tested
- Clean, readable code that's easy to extend
- No external dependencies to install
- Professional colorful output impresses judges
- Search and filter features demonstrate advanced thinking
- File-based persistence is reliable and simple
- Ready to demo immediately

## Future Enhancements (Ideas)

- Date parsing and validation for due dates
- Recurring tasks support
- Task categories/tags with color coding
- Export to CSV or other formats
- Task statistics and analytics dashboard
- Reminders and notifications
- Collaborative features (share tasks)
- Bulk operations (complete multiple tasks at once)

## License

Free to use for personal and hackathon projects!

---

**Built with Python 3 | Powered by Claude Code**

*Simple • Fast • Effective • Colorful*
