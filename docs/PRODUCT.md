# Task Manager CLI - Quick Demo Version

## Product Overview

A minimal task manager CLI for quick demos, built with Python and designed to demonstrate clean architecture principles and TDD practices.

## Core Features (MVP)

### Must-Have Features ✅
1. **Add Task**: Create a task with just a description
   ```bash
   task-manager add "Buy groceries"
   ```
   Output: `Task added: [1] Buy groceries`

2. **List Tasks**: Show all tasks with simple numbering and completion status
   ```bash
   task-manager list
   ```
   Output:
   ```
   Tasks:
     [ ] [1] Buy groceries
     [✓] [2] Write documentation
     [ ] [3] Run tests
   ```

3. **Complete Task**: Mark a task as done by number
   ```bash
   task-manager complete 1
   ```
   Output: `Task completed: [1] Buy groceries`

## Implementation Status

### ✅ Completed Features

- **Task Creation**: Users can add tasks with descriptions
- **Task Listing**: Display all tasks with completion indicators ([ ] / [✓])
- **Task Completion**: Mark tasks as completed by ID
- **Data Persistence**: JSON file storage at `~/.task-manager/tasks.json`
- **Error Handling**: Graceful handling of invalid inputs and edge cases
- **Command-line Interface**: Intuitive argparse-based CLI

### Technical Implementation

#### Technologies Used
- **Language**: Python 3.8+
- **Testing**: pytest with 95% code coverage
- **Packaging**: Modern pyproject.toml configuration
- **CLI Framework**: argparse (standard library)

#### Data Model
```python
Task:
  - id: int (auto-incrementing)
  - description: str
  - completed: bool
  - created_at: datetime
```

#### Storage Format
Tasks are persisted in JSON format:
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

## Quality Metrics

### Test Coverage
- **Total Tests**: 39 (all passing)
- **Overall Coverage**: 95%
- **Domain Model**: 100% (5 tests)
- **Repository Layer**: 100% (12 tests)
- **Service Layer**: 100% (11 tests)
- **CLI Layer**: 88% (11 tests)

### Code Quality
- ✅ Type hints throughout codebase
- ✅ Comprehensive docstrings
- ✅ PEP 8 compliant
- ✅ Clean separation of concerns
- ✅ Dependency injection pattern
- ✅ Repository pattern for data access

## User Experience

### Command Structure
All commands follow the pattern: `task-manager <command> [arguments]`

### Help System
```bash
task-manager --help        # Show all available commands
task-manager add --help    # Show help for add command
```

### Error Messages
User-friendly error messages for common issues:
- Empty task descriptions
- Invalid task IDs
- Missing required arguments

## Implementation Guidelines

### Design Principles Applied
- **Simplicity First**: Keep it simple - this is a demo application
- **Test-Driven Development**: All features built using TDD methodology
- **Clean Architecture**: Clear separation between layers
- **SOLID Principles**: Single responsibility, dependency injection
- **Fail Fast**: Validate inputs early, provide clear error messages

### File Organization
```
src/task_manager/
├── models.py           # Domain model (Task)
├── task_repository.py  # Data persistence
├── task_service.py     # Business logic
└── cli.py             # User interface
```

## Future Enhancements (Not in MVP)

Potential features for future iterations:
- Task priorities
- Due dates
- Task categories/tags
- Search and filter capabilities
- Task deletion
- Task editing
- Export to different formats
- Multiple task lists

## Success Criteria ✅

- [x] Users can add tasks
- [x] Users can list all tasks
- [x] Users can complete tasks
- [x] Tasks persist between sessions
- [x] Clean, maintainable code
- [x] Comprehensive test coverage (>90%)
- [x] Clear error messages
- [x] Simple, intuitive commands
- [x] Documentation complete

