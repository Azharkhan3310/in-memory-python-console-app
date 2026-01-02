# Data Model for Phase I Todo Console Application

## Task Entity

### Fields
- **id**: Integer (auto-incrementing, unique, positive)
  - Purpose: Unique identifier for the task
  - Constraints: Must be a positive integer, unique across all tasks
  - Validation: Positive integer, not already in use

- **description**: String (required, non-empty)
  - Purpose: Text description of the task
  - Constraints: Cannot be empty or whitespace only
  - Validation: Must contain at least one non-whitespace character

- **status**: Boolean (required)
  - Purpose: Completion status of the task
  - Constraints: Must be either true (complete) or false (incomplete)
  - Default: false (incomplete) when task is created

### Relationships
- None (single entity, no relationships needed for Phase I)

### Validation Rules
- Task ID must be unique across all tasks
- Task description cannot be empty or whitespace-only
- Task status must be a boolean value (true/false)
- Task ID must be a positive integer

### State Transitions
- Status transitions: incomplete (false) → complete (true) or complete (true) → incomplete (false)
- Task creation: New tasks start with status=false (incomplete)
- Task deletion: Task is removed from the collection entirely