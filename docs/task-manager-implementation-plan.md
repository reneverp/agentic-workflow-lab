---
title: Python Task Manager CLI with JSON Persistence
version: 1.0
date_created: 2025-12-10
last_updated: 2025-12-10
---

# Implementation Plan: Task Manager CLI

## Overview

Build a simple Python-based Task Manager CLI application that allows users to add, list, and complete tasks via command-line interface. The application will persist tasks to a JSON file and follow a layered architecture with clear separation of concerns between presentation (CLI), business logic (service), and data persistence (repository).

**User Requirements:**
- Single executable command structure: `task-manager <command> [args]`
- JSON file persistence for tasks between sessions
- Three core commands: `add`, `list`, and `complete`

## Architecture and Design

### Design Principles
Following the project's architectural guidelines, this implementation will use:

1. **Layered Architecture**
   - **Presentation Layer** (`cli.py`): Handles command-line argument parsing and user interaction
   - **Business Logic Layer** (`task_service.py`): Manages task operations and business rules
   - **Data Layer** (`task_repository.py`): Abstracts JSON file persistence
   - **Domain Model** (`models.py`): Defines the Task data structure

2. **Repository Pattern**
   - Abstract data persistence behind a repository interface
   - Easy to swap JSON storage for other implementations later
   - Facilitates unit testing with mock repositories

3. **Simplicity First**
   - No over-engineering - this is a demo application
   - Clear, readable code over complex abstractions
   - Minimal dependencies (Python standard library + pytest for testing)

### Project Structure
```
agentic-workflow-lab/
├── src/
│   └── task_manager/
│       ├── __init__.py
│       ├── cli.py              # CLI entry point and command handlers
│       ├── task_service.py     # Business logic for task operations
│       ├── task_repository.py  # JSON file persistence
│       └── models.py           # Task data model
├── tests/
│   ├── __init__.py
│   ├── test_cli.py            # CLI integration tests
│   ├── test_task_service.py   # Service layer unit tests
│   └── test_task_repository.py # Repository unit tests
├── pyproject.toml             # Modern Python packaging config
├── requirements.txt           # Development dependencies
└── .gitignore                 # Updated for Python
```

### Data Model
```python
Task:
  - id: int (auto-incrementing)
  - description: str
  - completed: bool
  - created_at: datetime
```

### Storage Format (JSON)
```json
{
  "tasks": [
    {
      "id": 1,
      "description": "Buy groceries",
      "completed": false,
      "created_at": "2025-12-10T10:30:00"
    }
  ],
  "next_id": 2
}
```

### Command Interface
- `task-manager add "Task description"` - Add a new task
- `task-manager list` - List all tasks with numbering
- `task-manager complete <task_id>` - Mark task as complete

## Tasks

### Phase 1: Project Setup
- [ ] Create Python project structure (`src/task_manager/`, `tests/`)
- [ ] Create `pyproject.toml` with project metadata and console script entry point
- [ ] Create `requirements.txt` with pytest dependency
- [ ] Update `.gitignore` with Python-specific patterns
- [ ] Create empty `__init__.py` files in appropriate directories

### Phase 2: Domain Model
- [ ] Create `models.py` with `Task` dataclass
  - Fields: id, description, completed, created_at
  - Methods: `to_dict()`, `from_dict()` for JSON serialization
- [ ] Write unit tests for Task model in `test_task_service.py`

### Phase 3: Data Persistence Layer
- [ ] Create `task_repository.py` with `TaskRepository` class
  - `__init__(file_path)` - Initialize with JSON file path
  - `load()` - Load tasks from JSON file
  - `save(tasks, next_id)` - Save tasks to JSON file
  - `get_all()` - Return all tasks
  - `add(task)` - Add new task and return it with assigned ID
  - `update(task)` - Update existing task
  - `get_next_id()` - Get next available task ID
- [ ] Write unit tests for `TaskRepository` in `test_task_repository.py`
  - Use temporary files for testing
  - Test file creation, reading, writing, error handling

### Phase 4: Business Logic Layer
- [ ] Create `task_service.py` with `TaskService` class
  - `__init__(repository)` - Inject repository dependency
  - `add_task(description)` - Create and store new task
  - `list_tasks()` - Retrieve all tasks
  - `complete_task(task_id)` - Mark task as completed
- [ ] Write unit tests for `TaskService` in `test_task_service.py`
  - Mock the repository using pytest fixtures
  - Test all service methods
  - Test edge cases (invalid IDs, empty descriptions, etc.)

### Phase 5: CLI Interface
- [ ] Create `cli.py` with command-line interface
  - Use `argparse` for command parsing
  - Define subcommands: add, list, complete
  - Implement command handlers that use `TaskService`
  - Format output for user readability
  - Handle errors gracefully with helpful messages
- [ ] Write integration tests in `test_cli.py`
  - Test each command with sample inputs
  - Test error scenarios
  - Use temporary data files for isolated tests

### Phase 6: Entry Point and Packaging
- [ ] Configure `pyproject.toml` with console_scripts entry point
  - Map `task-manager` command to `cli.py:main()`
- [ ] Create default data directory (e.g., `~/.task-manager/tasks.json`)
- [ ] Test installation in development mode: `pip install -e .`
- [ ] Verify all commands work as expected

### Phase 7: Documentation and Polish
- [ ] Update main `README.md` with:
  - Installation instructions
  - Usage examples for all commands
  - Requirements (Python version)
- [ ] Add docstrings to all classes and public methods
- [ ] Run final test suite and ensure 100% pass rate
- [ ] Update `CONTRIBUTING.md` with Python-specific guidelines (PEP 8, testing with pytest)

## Open Questions

1. **Default Data Location**: Should the JSON file be stored in:
   - User's home directory (`~/.task-manager/tasks.json`)?
   - Current working directory (`./tasks.json`)?
   - Configurable via environment variable or CLI flag?
   
   **Recommendation**: Use `~/.task-manager/tasks.json` to avoid cluttering working directories.

2. **Task Display Format**: For the `list` command, what information should be shown?
   - Just ID and description?
   - Include completion status and creation date?
   - Different formatting for completed vs. incomplete tasks?
   
   **Recommendation**: Show ID, completion indicator (checkbox), and description for simplicity.

3. **Error Handling Strategy**: How should the CLI handle errors?
   - Exit with error codes (0 = success, 1 = error)?
   - Print error messages to stderr?
   - Both?
   
   **Recommendation**: Print user-friendly messages to stderr and use appropriate exit codes.

---

## Next Steps

This plan will be implemented following a Test-Driven Development (TDD) approach:
1. Start with Phase 1 (Project Setup) to establish the foundation
2. For each subsequent phase: write tests first, then implementation
3. Test each phase before moving to the next
4. Use pytest with AAA pattern (Arrange, Act, Assert) as per testing guidelines
