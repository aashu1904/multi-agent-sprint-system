# Architecture Documentation

## System Architecture Diagram

```
┌──────────────────────────────────────────────────────────────────┐
│                        USER INTERFACE LAYER                      │
├──────────────────────────────────────────────────────────────────┤
│                   Streamlit Dashboard (ui/dashboard.py)          │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐                │
│  │State Panel  │ │Agent Panel  │ │Metrics      │                │
│  ├─────────────┤ ├─────────────┤ │Dashboard    │                │
│  │ - Current   │ │ - Active    │ ├─────────────┤                │
│  │   State     │ │   Agents    │ │ - Iterations│                │
│  │ - Transition│ │ - Exec      │ │ - Revisions │                │
│  │   History   │ │   Count     │ │ - Quality   │                │
│  └─────────────┘ └─────────────┘ │   Score     │                │
│                                  └─────────────┘ Run Controls    │
│  ┌──────────────┐ ┌──────────────┐ ┌────────────────────────┐   │
│  │Interactions  │ │Artifact      │ │- Start Run             │   │
│  │Panel         │ │Viewer        │ │- Reset                 │   │
│  ├──────────────┤ ├──────────────┤ │- Set Seed              │   │
│  │- Message    │ │- Version     │ │- Save Run              │   │
│  │  Timeline    │ │  Selector    │ │- Test Scenarios        │   │
│  │- Agent      │ │- Content     │ └────────────────────────┘   │
│  │  Comms      │ │  Viewer       │                               │
│  └──────────────┘ └──────────────┘                               │
└──────────────────────────────────────────────────────────────────┘
                            ↓ (Manages)
┌──────────────────────────────────────────────────────────────────┐
│                   ORCHESTRATION LAYER                            │
├──────────────────────────────────────────────────────────────────┤
│              SpringOrchestrator (orchestrator.py)                │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │ Core Responsibilities:                                     │  │
│  │ - Manage ticket lifecycle and state transitions           │  │
│  │ - Coordinate agent execution                              │  │
│  │ - Track run metrics                                       │  │
│  │ - Manage artifact versioning                              │  │
│  │ - Handle review loop logic                                │  │
│  └────────────────────────────────────────────────────────────┘  │
│                                                                  │
│  ┌─────────────────────┐         ┌──────────────────────────┐   │
│  │ State Machine       │         │ Agent Manager            │   │
│  │ (state_machine/)    │         │ (agents/)                │   │
│  ├─────────────────────┤         ├──────────────────────────┤   │
│  │ - Transitions       │         │ - ProductManagerAgent    │   │
│  │ - Validation        │         │ - PlannerAgent           │   │
│  │ - Path Finding      │         │ - DeveloperAgent         │   │
│  │ - Callbacks         │         │ - ReviewerAgent          │   │
│  │                     │         │ - EvaluatorAgent         │   │
│  └─────────────────────┘         └──────────────────────────┘   │
│           ↓                                  ↓                   │
└──────────────────────────────────────────────────────────────────┘
        Execute State               Execute Agent
            ↓                           ↓
┌──────────────────────────────────────────────────────────────────┐
│                    STATE MACHINE LAYER                           │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  BACKLOG ──(PM creates spec)──→ PLANNING                        │
│           ──(Planner creates plan)──→ DEVELOPMENT               │
│           ──(Developer generates code)──→ REVIEW                │
│                                     ├──(Approved)──→ DONE ✅    │
│                                     └──(Rejected)──→ DEVELOPMENT│
│                                                      (revision   │
│                                                       loop)      │
│  State Transitions are:                                         │
│  - Atomic (all-or-nothing)                                     │
│  - Logged (complete history recorded)                          │
│  - Validated (only legal transitions allowed)                  │
│  - Immutable (cannot be undone)                                │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
            ↓ (Manages)
┌──────────────────────────────────────────────────────────────────┐
│                      DATA MODEL LAYER                            │
├──────────────────────────────────────────────────────────────────┤
│                    Ticket (models.py)                           │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │ Attributes:                                              │  │
│  │ - ticket_id: Unique identifier                           │  │
│  │ - title, description, priority                           │  │
│  │ - current_state: TicketState enum                        │  │
│  │                                                          │  │
│  │ Collections:                                             │  │
│  │ - specs: List[Artifact]         (spec history)          │  │
│  │ - plans: List[Artifact]         (plan history)          │  │
│  │ - codes: List[Artifact]         (code history)          │  │
│  │ - tests: List[Artifact]         (test history)          │  │
│  │ - state_transitions: List[StateTransition]               │  │
│  │ - messages: List[Message]       (agent comms)           │  │
│  │                                                          │  │
│  │ Metrics:                                                 │  │
│  │ - review_iterations: int        (how many reviews)      │  │
│  │ - revision_count: int           (rejections)            │  │
│  │                                                          │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
│  ┌──────────────────┐ ┌──────────────────┐ ┌────────────────┐  │
│  │   Artifact       │ │ StateTransition  │ │   Message      │  │
│  ├──────────────────┤ ├──────────────────┤ ├────────────────┤  │
│  │ - type (spec...) │ │ - from_state     │ │ - sender       │  │
│  │ - version: int   │ │ - to_state       │ │ - recipient    │  │
│  │ - content: str   │ │ - timestamp      │ │ - type: str    │  │
│  │ - created_by     │ │ - agent          │ │ - content: dict│  │
│  │ - feedback       │ │ - reason         │ │ - message_id   │  │
│  └──────────────────┘ └──────────────────┘ └────────────────┘  │
│                                                                  │
│  ┌────────────────────────┐                                     │
│  │  ReviewFeedback        │                                     │
│  ├────────────────────────┤                                     │
│  │ - approved: bool       │                                     │
│  │ - issues: List[str]    │                                     │
│  │ - suggestions: List    │                                     │
│  │ - severity_level       │                                     │
│  └────────────────────────┘                                     │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
            ↓ (Persisted to)
┌──────────────────────────────────────────────────────────────────┐
│                   PERSISTENCE LAYER                             │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  logs/                                                           │
│  ├── system.log           (continuous system logs)             │
│  ├── RUN-4F3C8B91.json    (run 1 complete JSON dump)          │
│  ├── RUN-5D4E9A2C.json    (run 2 complete JSON dump)          │
│  └── test_report.md       (batch test summary)                 │
│                                                                  │
│  Format: JSON (human-readable and machine-parseable)           │
│  Content: Complete ticket state, artifacts, transitions        │
│  Usage: Audit trail, replay, analysis                          │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

## Data Flow Diagram

```
User initiates sprint
        ↓
    [Orchestrator]
        ↓
    Create Ticket
   (BACKLOG state)
        ↓
    ┌───────────────────────────────┐
    │  STATE: BACKLOG               │
    ├───────────────────────────────┤
    │ Agent: ProductManagerAgent    │
    │ Action: Create Specification  │
    │ Input: Ticket description     │
    │ Output: spec_v1               │
    └───────────────────────────────┘
        ↓ (transition: PLANNING)
    ┌───────────────────────────────┐
    │  STATE: PLANNING              │
    ├───────────────────────────────┤
    │ Agent: PlannerAgent           │
    │ Action: Create Plan           │
    │ Input: spec_v1                │
    │ Output: plan_v1               │
    └───────────────────────────────┘
        ↓ (transition: DEVELOPMENT)
    ┌───────────────────────────────┐
    │  STATE: DEVELOPMENT           │
    ├───────────────────────────────┤
    │ Agent: DeveloperAgent         │
    │ Action: Generate Code & Tests │
    │ Input: plan_v1                │
    │ Output: code_v1, test_v1      │
    └───────────────────────────────┘
        ↓ (transition: REVIEW)
    ┌──────────────────────────────────┐
    │  STATE: REVIEW                   │
    ├──────────────────────────────────┤
    │ Agent: ReviewerAgent             │
    │ Action: Review Code              │
    │ Input: code_v1, test_v1          │
    │ Decision Logic:                  │
    │ - Calculate issue score          │
    │ - Compare with threshold (0.7)   │
    │ Output: ReviewFeedback           │
    └──────────────────────────────────┘
        ↓
    ┌─────────────────────────────────┐
    │      Decision Point              │
    ├─────────────────────────────────┤
    │  Issues > threshold?             │
    │                                  │
    │  NO  → Approved ✅               │
    │  YES → Rejected ❌               │
    └─────────────────────────────────┘
        ↙                    ↘
    approved                 rejected
      ↓                        ↓
    [DONE]                 [DEVELOPMENT]
    (Final)                (Revision)
                               ↓
                    DeveloperAgent
                    (implements feedback)
                               ↓
                    code_v2, test_v2
                               ↓
                    [REVIEW Again]
                               ↓
                    (usually approved)
                               ↓
                            [DONE]
```

## Agent Workflow Diagram

```
┌─────────────────────────────────────────────────────────┐
│           AGENT EXECUTION WORKFLOW                      │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  ProductManagerAgent                                   │
│  ├─ Read: ticket.title, ticket.description            │
│  ├─ Process: Generate specification                   │
│  ├─ Create: Artifact(type=spec, version=N)            │
│  ├─ Append: ticket.specs.append(artifact)             │
│  └─ Output: {'status': 'success', ...}                │
│                                                         │
│  PlannerAgent                                          │
│  ├─ Read: ticket.get_latest_artifact('spec')          │
│  ├─ Process: Create implementation plan               │
│  ├─ Create: Artifact(type=plan, version=N)            │
│  ├─ Append: ticket.plans.append(artifact)             │
│  └─ Output: {'status': 'success', ...}                │
│                                                         │
│  DeveloperAgent                                        │
│  ├─ Read: ticket.get_latest_artifact('plan')          │
│  ├─ Process: Generate code and tests                  │
│  ├─ Create: Artifact(type=code, version=N)            │
│  ├─ Create: Artifact(type=test, version=N)            │
│  ├─ Append: ticket.codes.append(code)                 │
│  ├─ Append: ticket.tests.append(test)                 │
│  └─ Output: {'status': 'success', ...}                │
│                                                         │
│  ReviewerAgent                                         │
│  ├─ Read: ticket.codes[-1], ticket.tests[-1]          │
│  ├─ Process: Check quality                            │
│  ├─ Calculate: Quality score                          │
│  ├─ Decide: approved = score >= threshold             │
│  ├─ Create: ReviewFeedback(...)                       │
│  ├─ Store: ticket.last_review_feedback = feedback     │
│  └─ Output: {'approved': bool, 'feedback': {...}}     │
│                                                         │
│  EvaluatorAgent                                        │
│  ├─ Read: Complete ticket                             │
│  ├─ Calculate: review_iterations, quality_score, etc. │
│  ├─ Aggregate: Total metrics                          │
│  └─ Output: {'metrics': {...}}                        │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

## Artifact Versioning Example

```
TICKET: User Login Feature
Created: 2024-01-15 10:30:00

────────────────────────────────────────────────
SPECIFICATION
────────────────────────────────────────────────

spec_v1 (ProductManagerAgent @ 10:30:05)
├─ Content: "SPECIFICATION: User Login
│  - Functional Requirements
│  - Non-Functional Requirements
│  - Acceptance Criteria"
└─ Status: Created

spec_v2 (ProductManagerAgent @ 10:30:45)
├─ Feedback: "Based on review feedback"
├─ Content: "SPECIFICATION: User Login [REVISED]
│  - Clarified requirements
│  - Added security requirements
│  - Enhanced testing criteria"
└─ Status: Revised after first rejection

────────────────────────────────────────────────
IMPLEMENTATION PLAN
────────────────────────────────────────────────

plan_v1 (PlannerAgent @ 10:30:10)
├─ Input: spec_v1
├─ Content: "IMPLEMENTATION PLAN
│  - Phase 1: Setup
│  - Phase 2: Core Implementation
│  - Phase 3: Testing"
└─ Status: Created

plan_v2 (PlannerAgent @ 10:30:50)
├─ Input: spec_v2
├─ Feedback: "Adjusted for revised spec"
├─ Content: "IMPLEMENTATION PLAN [REVISED]
│  - Extended security phase
│  - Enhanced testing strategy"
└─ Status: Updated per revised spec

────────────────────────────────────────────────
CODE (with revisions)
────────────────────────────────────────────────

code_v1 (DeveloperAgent @ 10:30:20)
├─ Input: plan_v1
├─ Content: "class UserLogin:
│  def authenticate():
│    # implementation
│    pass"
└─ Status: Initial implementation

code_v2 (DeveloperAgent @ 10:31:00)
├─ Feedback: "Add error handling, add logging"
├─ Content: "class UserLogin:
│  def authenticate():
│    try:
│      # implementation with error handling
│      logger.info('...')
│    except Exception:
│      # proper error handling"
└─ Status: Revised after first review rejection

code_v3 (DeveloperAgent @ 10:31:45)
├─ Feedback: "Minor refactoring needed"
├─ Content: "class UserLogin:
│  # refactored version with better structure"
└─ Status: Final revision

────────────────────────────────────────────────
TESTS (parallel to code)
────────────────────────────────────────────────

test_v1 (DeveloperAgent @ 10:30:20)
├─ I nput: plan_v1
└─ Content: "Basic unit tests"

test_v2 (DeveloperAgent @ 10:31:00)
├─ Feedback: "Improve test coverage"
└─ Content: "Enhanced test suite with edge cases"

test_v3 (DeveloperAgent @ 10:31:45)
├─ Feedback: "Add integration tests"
└─ Content: "Tests with integration scenarios"

────────────────────────────────────────────────
REVIEW ITERATIONS
────────────────────────────────────────────────

Iteration 1 (ReviewerAgent @ 10:30:25)
├─ Reviewed: code_v1, test_v1
├─ Issues: ["Missing error handling", "No logging"]
├─ Suggestions: ["Add input validation", "Better docs"]
├─ Severity: warning
└─ Decision: REJECTED → DEVELOPMENT ❌

Iteration 2 (ReviewerAgent @ 10:31:05)
├─ Reviewed: code_v2, test_v2
├─ Issues: ["Minor style issue"]
├─ Suggestions: ["Consider refactoring X", "Add metric Y"]
├─ Severity: info
└─ Decision: APPROVED → DONE ✅

────────────────────────────────────────────────
FINAL STATE
────────────────────────────────────────────────
Status: DONE ✅
Specs: 2 versions
Plans: 2 versions
Code: 2 versions (1 final)
Tests: 2 versions (1 final)
Review Iterations: 2
Revisions: 1
Quality Score: 85/100
Duration: 75 seconds
```

## State Transition Validation

```
Valid State Diagram:

    ┌─────────────────┐
    │    BACKLOG      │
    └────────┬────────┘
             │
             └─────→ ┌─────────────────┐
                    │    PLANNING     │
                    └────────┬────────┘
                             │
                             └─────→ ┌──────────────────┐
                                    │  DEVELOPMENT    │
                                    └────────┬────────┘
                                             │
                                             └─────→ ┌────────────┐
                                                    │   REVIEW   │
                                                    └─┬──────┬──┘
                                                      │      │
                                              APPROVED│      │REJECTED
                                                      │      │
                                                  ┌───▼──┐   │
                                                  │ DONE │   │
                                                  └──────┘   │
                                                              │
                                                    ┌─────────┘
                                                    │
                                                    ▼
                                            ┌──────────────────┐
                                            │  DEVELOPMENT    │
                                            │ (Revision Loop)  │
                                            └─────────────────┘

Invalid Transitions (NOT ALLOWED):
- BACKLOG → DEVELOPMENT (must go through PLANNING)
- PLANNING → DONE (must go through DEVELOPMENT, REVIEW)
- DONE → ANYWHERE (terminal state)
- REVIEW → BACKLOG (no backward jump)
```

## Performance Characteristics

```
Operation                      Avg Time    Notes
─────────────────────────────────────────────────────
Create Ticket                    ~0ms      Instantaneous
ProductManagerAgent.execute()    ~50ms     Spec generation
PlannerAgent.execute()          ~50ms     Plan generation
DeveloperAgent.execute()        ~100ms    Code + tests
ReviewerAgent.execute()         ~30ms     Quick review
Single State Transition         ~5ms      State update
Full Sprint (2 iterations)      ~400ms    4 agents × 2 cycles
JSON Serialization (1 run)      ~50ms     Save to disk
Dashboard Startup               ~2sec     Streamlit init

Memory Usage:
- Ticket instance                ~1KB
- Typical run with artifacts     ~50KB
- 100 saved runs                 ~5MB
```

---

This architecture supports extensibility through:
- New agent types (inherit from BaseAgent)
- New states (add to TicketState enum)
- New transitions (configure in state_machine)
- Custom approval logic (override ReviewerAgent._should_approve)
