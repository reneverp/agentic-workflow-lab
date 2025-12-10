# Task Manager CLI - Architecture and Design

## System Overview

The Task Manager CLI is a single-executable command-line application with a layered architecture that separates concerns between presentation, business logic, and data persistence. Built as a demo application, it prioritizes simplicity and clarity while demonstrating clean architecture principles.

### Architecture Diagram

```
┌─────────────────────────────────────────────┐
│           CLI Layer (cli.py)                │
│  - Command parsing (argparse)               │
│  - User input/output formatting             │
│  - Error message display                    │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│      Service Layer (task_service.py)        │
│  - Business logic                           │
│  - Input validation                         │
│  - Task operations orchestration            │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│   Repository Layer (task_repository.py)     │
│  - Data persistence (JSON)                  │
│  - CRUD operations                          │
│  - ID generation                            │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│       Domain Model (models.py)              │
│  - Task dataclass                           │
│  - Serialization/deserialization            │
└─────────────────────────────────────────────┘
```

## Architecture Principles

### 1. Separation of Concerns
Each layer has a single, well-defined responsibility:
- **CLI Layer**: Handles user interaction only
- **Service Layer**: Implements business rules
- **Repository Layer**: Manages data persistence
- **Domain Model**: Defines data structures

### 2. Dependency Direction
Dependencies flow downward only:
- CLI → Service → Repository → Model
- Lower layers have no knowledge of upper layers
- Enables independent testing of each layer

### 3. Simplicity First
As a demo application:
- No over-engineering
- Clear, readable code over clever abstractions
- Standard library preferred over external dependencies
- Minimal configuration

## Design Patterns

### Layered Architecture
**Purpose**: Organize code into horizontal layers with clear responsibilities

**Implementation**:
- **Presentation Layer** (`cli.py`): Command-line interface using argparse
- **Business Logic Layer** (`task_service.py`): Task operations and validation
- **Data Access Layer** (`task_repository.py`): JSON file persistence
- **Domain Layer** (`models.py`): Task entity with serialization

**Benefits**:
- Easy to test each layer independently
- Can swap implementations (e.g., change from JSON to SQLite)
- Clear separation of concerns
- Each layer can evolve independently

### Repository Pattern
**Purpose**: Abstract data persistence details from business logic

**Implementation**:
```python
class TaskRepository:
    def add(self, task: Task) -> Task
    def get_all(self) -> List[Task]
    def update(self, task: Task) -> None
    def get_next_id(self) -> int
```

**Benefits**:
- Business logic doesn't know about storage format
- Easy to swap storage (JSON → Database → Cloud)
- Simplifies testing with mock repositories
- Centralizes data access logic

### Dependency Injection
**Purpose**: Provide dependencies rather than creating them internally

**Implementation**:
```python
class TaskService:
    def __init__(self, repository: TaskRepository):
        self.repository = repository
```

**Benefits**:
- Easier to test with mock dependencies
- Loose coupling between components
- Flexibility to swap implementations

### Dataclass Pattern
**Purpose**: Define data structures with minimal boilerplate

**Implementation**:
```python
@dataclass
class Task:
    id: int
    description: str
    completed: bool
    created_at: datetime
```

**Benefits**:
- Automatic `__init__`, `__repr__`, `__eq__`
- Type hints for better IDE support
- Clear data structure definition

## Component Details

### Domain Model (models.py)
**Responsibility**: Define Task entity and serialization

**Key Methods**:
- `to_dict()`: Serialize Task to dictionary (for JSON)
- `from_dict()`: Deserialize Task from dictionary

**Design Decisions**:
- Used `@dataclass` for simplicity
- ISO format for datetime serialization
- Immutable after creation (except completion status)

### Repository Layer (task_repository.py)
**Responsibility**: Manage task persistence to JSON file

**Key Methods**:
- `__init__(file_path)`: Initialize and load/create data file
- `add(task)`: Add task and assign ID
- `get_all()`: Retrieve all tasks
- `update(task)`: Update existing task
- `get_next_id()`: Get next available ID

**Design Decisions**:
- Auto-create data directory (`~/.task-manager/`)
- Atomic writes (save after each change)
- In-memory cache for performance
- Sequential ID assignment

### Service Layer (task_service.py)
**Responsibility**: Implement business logic and validation

**Key Methods**:
- `add_task(description)`: Validate and create task
- `list_tasks()`: Retrieve all tasks
- `complete_task(task_id)`: Mark task complete

**Design Decisions**:
- Validate inputs before processing
- Strip whitespace from descriptions
- Raise `ValueError` for invalid inputs
- Let repository handle persistence

### CLI Layer (cli.py)
**Responsibility**: Handle user interaction

**Key Functions**:
- `main()`: Entry point and command routing
- `create_parser()`: Configure argparse
- `cmd_add()`, `cmd_list()`, `cmd_complete()`: Command handlers

**Design Decisions**:
- Use argparse for command parsing
- Separate handler per command
- Print to stdout, errors to stderr
- Return exit codes (0=success, 1=error, 2=usage error)

## Data Flow Examples

### Adding a Task
```
User: task-manager add "Buy groceries"
  ↓
CLI: Parse command and arguments
  ↓
Service: Validate description (not empty)
  ↓
Service: Create Task object with current timestamp
  ↓
Repository: Assign ID, save to JSON
  ↓
CLI: Display success message
```

### Listing Tasks
```
User: task-manager list
  ↓
CLI: Parse command
  ↓
Service: Get all tasks from repository
  ↓
Repository: Load from JSON file
  ↓
CLI: Format and display tasks
```

## Error Handling Strategy

### Validation Errors
- Caught at service layer
- `ValueError` with descriptive message
- CLI prints to stderr and returns exit code 1

### Data Errors
- Repository handles file I/O errors
- Corrupt JSON raises `JSONDecodeError`
- Missing files automatically created

### User Input Errors
- argparse handles missing arguments
- Returns exit code 2 for usage errors
- Shows help text automatically

## Testing Strategy

### Unit Tests
- Each layer tested independently
- Mock dependencies for isolation
- Test edge cases and error conditions

### Test Coverage
- Models: 100% (5 tests)
- Repository: 100% (12 tests)
- Service: 100% (11 tests)
- CLI: 88% (11 tests)

### TDD Approach
1. Write failing test
2. Implement minimal code to pass
3. Refactor while keeping tests green
4. Repeat

## Security Considerations

### Threat Model
- **Single-user, local application**
- No network access
- No authentication required
- File stored in user's home directory

### Security Measures
- Input validation (prevent empty tasks)
- File permissions (user-only access via OS)
- No code execution from task descriptions
- No SQL injection risk (JSON storage)

## Performance Considerations

### Current Implementation
- In-memory task list (fast read access)
- Write to disk after each change (durability)
- Linear search for task lookup (acceptable for demo)

### Scalability Limits
- Suitable for 1-1000 tasks
- Not optimized for large datasets
- Would need database for production use

### Trade-offs
- **Durability over Speed**: Save after every change
- **Simplicity over Performance**: Linear search acceptable
- **Developer Experience over Optimization**: Clear code preferred

## Technology Choices

### Python 3.8+
**Why**: Simple, readable, widely known, excellent for CLI tools

### Standard Library
**Why**: Minimal dependencies, easier deployment, faster startup

### JSON Storage
**Why**: Human-readable, simple, standard library support, easy debugging

### pytest
**Why**: Powerful, simple syntax, excellent fixture support, industry standard

### argparse
**Why**: Standard library, well-documented, handles edge cases

## Future Architecture Considerations

If the application grows beyond demo scope:

1. **Database Storage**: Replace JSON with SQLite or PostgreSQL
2. **Plugin System**: Allow custom commands
3. **Configuration**: Support config files for user preferences
4. **Sync**: Add cloud synchronization
5. **API Layer**: REST API for web/mobile clients
6. **Caching**: Add caching layer for large datasets

## Code Quality Standards

- **Type Hints**: All function signatures
- **Docstrings**: All public classes and methods
- **PEP 8**: Follow Python style guide
- **Line Length**: Maximum 100 characters
- **Testing**: Minimum 90% coverage
- **Documentation**: Keep docs up-to-date with code