---

description: "Task list template for feature implementation"
---

# Tasks: [FEATURE NAME]

**Input**: Design documents from `/specs/[###-feature-name]/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are MANDATORY for Python calculator as per Test-Driven Development principle in constitution.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Python Calculator**: `calculator/` for source code, `tests/` for test files
- Paths shown below assume Python calculator project - adjust based on plan.md structure

<!-- 
  ============================================================================
  IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only.
  
  The /speckit.tasks command MUST replace these with actual tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/
  
  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment
  
  CRITICAL: All tasks MUST follow Python Language Standards principle and 
  Error Handling requirements from the constitution.
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create Python calculator project structure per implementation plan
- [ ] T002 Initialize Python project with dependencies (pytest, linting tools)
- [ ] T003 [P] Configure linting (pylint/flake8) and formatting (black/isort) tools per Python Language Standards
- [ ] T004 [P] Set up virtual environment and requirements.txt

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [ ] T005 Create calculator package structure per plan.md
- [ ] T006 [P] Create custom exception classes in calculator/errors.py for error handling
- [ ] T007 [P] Create base calculator class in calculator/core/ with proper error handling
- [ ] T008 Configure test framework (pytest) with minimum 90% coverage requirement per Code Quality Standards
- [ ] T009 Create configuration for type checking and documentation

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - [Title] (Priority: P1) 🎯 MVP

**Goal**: [Brief description of what this story delivers following MVP approach from constitution]

**Independent Test**: [How to verify this story works on its own per Test-Driven Development principle]

### Tests for User Story 1 (MANDATORY per constitution) ⚠️

> **CRITICAL: Write these tests FIRST, ensure they FAIL before implementation - per Test-Driven Development principle**

- [ ] T010 [P] [US1] Unit test for basic arithmetic operations in tests/test_operations.py
- [ ] T011 [P] [US1] Test for error handling (division by zero) in tests/test_errors.py
- [ ] T012 [P] [US1] Test edge cases and boundary conditions per constitution requirements

### Implementation for User Story 1

- [ ] T013 [P] [US1] Implement basic addition function in calculator/core/operations.py with type hints
- [ ] T014 [P] [US1] Implement basic subtraction function in calculator/core/operations.py with type hints
- [ ] T015 [US1] Implement basic multiplication function in calculator/core/operations.py with type hints
- [ ] T016 [US1] Implement basic division function in calculator/core/operations.py with proper error handling
- [ ] T017 [US1] Add validation and error handling per Error Handling principle
- [ ] T018 [US1] Add docstrings and ensure Python Language Standards compliance

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - [Title] (Priority: P2)

**Goal**: [Brief description of what this story delivers following functional requirements approach]

**Independent Test**: [How to verify this story works on its own per Test-Driven Development principle]

### Tests for User Story 2 (MANDATORY per constitution) ⚠️

- [ ] T019 [P] [US2] Unit test for advanced operations in tests/test_operations.py
- [ ] T020 [P] [US2] Test for additional error handling scenarios in tests/test_errors.py
- [ ] T021 [P] [US2] Test integration with User Story 1 functionality

### Implementation for User Story 2

- [ ] T022 [P] [US2] Implement [advanced operation] in calculator/core/operations.py with type hints
- [ ] T023 [US2] Implement [additional service] in calculator/services/ with proper error handling
- [ ] T024 [US2] Integrate with User Story 1 components while maintaining independent testability
- [ ] T025 [US2] Ensure Python Language Standards and Error Handling compliance

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - [Title] (Priority: P3)

**Goal**: [Brief description of what this story delivers]

**Independent Test**: [How to verify this story works on its own per Test-Driven Development principle]

### Tests for User Story 3 (MANDATORY per constitution) ⚠️

- [ ] T026 [P] [US3] Unit test for [feature/operation] in tests/test_operations.py
- [ ] T027 [P] [US3] Test for [specific scenario] in tests/test_errors.py
- [ ] T028 [P] [US3] Integration test for full user journey

### Implementation for User Story 3

- [ ] T029 [P] [US3] Create [Entity] in calculator/[module].py with proper type hints
- [ ] T030 [US3] Implement [Service] in calculator/[service].py with error handling
- [ ] T031 [US3] Implement [feature] in calculator/[location]/[file].py following Python standards

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] TXXX [P] Documentation updates in docs/ following Python docstring standards
- [ ] TXXX Code cleanup and refactoring following Python Language Standards
- [ ] TXXX Performance verification to ensure operations execute under 100ms
- [ ] TXXX [P] Additional unit tests to maintain 90%+ coverage per Code Quality Standards
- [ ] TXXX Security hardening for error handling
- [ ] TXXX Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (MANDATORY) MUST be written and FAIL before implementation per Test-Driven Development principle
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (mandatory):
Task: "Unit test for basic arithmetic operations in tests/test_operations.py"
Task: "Test for error handling (division by zero) in tests/test_errors.py"

# Launch all operations for User Story 1 together:
Task: "Implement basic addition function in calculator/core/operations.py"
Task: "Implement basic subtraction function in calculator/core/operations.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently following Test-Driven Development principle
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- CRITICAL: Verify tests fail before implementing (Test-Driven Development principle)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- CRITICAL: All code must meet Python Language Standards (PEP 8, type hints, docstrings)
- CRITICAL: All error conditions must be handled gracefully per Error Handling principle
- CRITICAL: Maintain minimum 90% test coverage per Code Quality Standards
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence