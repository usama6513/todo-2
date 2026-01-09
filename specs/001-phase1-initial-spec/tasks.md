---
description: "Task list for implementing the Basic Todo Application (Phase I)"
---

# Tasks: Phase I - Basic Todo Application

**Input**: Design documents from `/specs/001-phase1-initial-spec/`
**Prerequisites**: plan.md, spec.md, data-model.md

**Tests**: Unit tests are included to ensure the model and service layers are working correctly.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 [P] Create the directory structure `src` and `tests`
- [ ] T002 [P] Create empty files `src/models.py`, `src/services.py`, `src/cli.py`, `tests/test_models.py`, `tests/test_services.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core data model that MUST be complete before ANY user story can be implemented.

- [ ] T003 Define the `Task` class in `src/models.py` with `id`, `description`, and `completed` attributes.
- [ ] T004 Write a unit test in `tests/test_models.py` to verify that a `Task` object can be created correctly.

**Checkpoint**: Foundation ready - user story implementation can now begin.

---

## Phase 3: User Story 1 & 2 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Allows users to add tasks and see the list of tasks.

**Independent Test**: A user can run the application, add one or more tasks, and see them listed on the screen.

### Implementation for User Story 1 & 2

- [ ] T005 [US1] In `src/services.py`, create a `TaskService` class to manage tasks in an in-memory list.
- [ ] T006 [US1] In `TaskService`, implement an `add_task` method that takes a description, creates a `Task` object, and adds it to the list. Implement ID generation (sequential, starting from 1).
- [ ] T007 [US2] In `TaskService`, implement a `get_tasks` method that returns the list of all tasks.
- [ ] T008 [P] [US1] Write a unit test in `tests/test_services.py` for the `add_task` method, checking that a task is added and an ID is assigned.
- [ ] T009 [P] [US2] Write a unit test in `tests/test_services.py` for the `get_tasks` method.
- [ ] T010 [US1, US2] In `src/cli.py`, implement the basic CLI loop and menu. Implement the functions to call `add_task` and `get_tasks` from the `TaskService` and display the results.

**Checkpoint**: At this point, adding and viewing tasks should be fully functional.

---

## Phase 4: User Story 3 - Update Task (Priority: P2)

**Goal**: Allows a user to edit the description of a task.

**Independent Test**: A user can update a task's description and see the change reflected in the task list.

### Implementation for User Story 3

- [ ] T011 [US3] In `TaskService` (`src/services.py`), implement an `update_task` method that finds a task by ID and updates its description.
- [ ] T012 [P] [US3] Write a unit test in `tests/test_services.py` for the `update_task` method.
- [ ] T013 [US3] In `src/cli.py`, add the "Update Task" option to the menu and implement the corresponding function to call the `update_task` method.

**Checkpoint**: At this point, updating tasks should be fully functional.

---

## Phase 5: User Story 4 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Allows a user to toggle the completion status of a task.

**Independent Test**: A user can mark a task as complete and see the status change in the list, and then mark it back to incomplete.

### Implementation for User Story 4

- [ ] T014 [US4] In `TaskService` (`src/services.py`), implement a `toggle_task_status` method that finds a task by ID and toggles its `completed` status.
- [ ] T015 [P] [US4] Write a unit test in `tests/test_services.py` for the `toggle_task_status` method.
- [ ] T016 [US4] In `src/cli.py`, add the "Mark Task Complete/Incomplete" option to the menu and implement the corresponding function to call the `toggle_task_status` method.

**Checkpoint**: At this point, toggling task status should be fully functional.

---

## Phase 6: User Story 5 - Delete Task (Priority: P3)

**Goal**: Allows a user to remove a task from the list.

**Independent Test**: A user can delete a task, and it will no longer appear in the task list.

### Implementation for User Story 5

- [ ] T017 [US5] In `TaskService` (`src/services.py`), implement a `delete_task` method that removes a task from the list by its ID.
- [ ] T018 [P] [US5] Write a unit test in `tests/test_services.py` for the `delete_task` method.
- [ ] T019 [US5] In `src/cli.py`, add the "Delete Task" option to the menu and implement the corresponding function to call the `delete_task` method.

**Checkpoint**: All core CRUD operations are now implemented.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Finalize the application by adding error handling and improving user experience.

- [ ] T020 In `src/cli.py`, implement error handling for invalid user input from the menu (e.g., non-numeric choices, out-of-range choices).
- [ ] T021 In `src/services.py`, add error handling for operations on non-existent task IDs (e.g., raise a `ValueError` or return `None`).
- [ ] T022 In `src/cli.py`, implement user-friendly messages for all defined error cases (e.g., "Task not found", "Invalid input").
- [ ] T023 In `src/cli.py`, add a clean exit option to the main menu loop.

---

## Dependencies & Execution Order

- **Phase 1 (Setup)** must be completed first.
- **Phase 2 (Foundational)** depends on Phase 1.
- **Phase 3 (US1 & US2)** depends on Phase 2.
- **Phases 4, 5, and 6** depend on Phase 3. They can be implemented in any order after Phase 3 is complete.
- **Phase 7 (Polish)** should be done last, as it affects all other features.

## Implementation Strategy

### MVP First (User Story 1 & 2)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1 & 2
4. **STOP and VALIDATE**: Test adding and viewing tasks independently. This is the core loop of the application.
