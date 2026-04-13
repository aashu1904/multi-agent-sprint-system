# 🚀 Multi-Agent Sprint Lifecycle System

A sophisticated multi-agent system that simulates a complete software development sprint lifecycle. This system demonstrates how AI agents with distinct roles collaborate to move a ticket through various stages of development while maintaining artifact versioning and handling review loops.

## 🎯 Overview

This project implements a **role-based multi-agent system** where independent agents with specific responsibilities collaborate to complete a software development ticket. The system emphasizes:

- **Strict Role Separation**: Each agent has a specific domain (product management, planning, development, review)
- **State Machine Orchestration**: Explicit state transitions with validation
- **Artifact Versioning**: Complete tracking of specification, plan, code, and test evolution
- **Review Loops**: Reviewer can reject code, sending it back for revisions
- **Observable & Reproducible**: Every action is logged with unique run IDs and deterministic execution

## 📊 Architecture

### High-Level Flow

```
BACKLOG
  ↓ (ProductManagerAgent creates spec)
PLANNING
  ↓ (PlannerAgent creates plan)
DEVELOPMENT
  ↓ (DeveloperAgent generates code/tests)
REVIEW
  ├→ APPROVED → DONE ✅
  └→ REJECTED → DEVELOPMENT (revision loop)
```

### System Components

```
┌─────────────────────────────────────────────────────┐
│         Central Orchestrator (SpringOrchestrator)    │
│  - Manages state machine                            │
│  - Decides which agent runs next                    │
│  - Coordinates artifacts                           │
│  - Tracks run metrics                              │
└─────────────────────────────────────────────────────┘
          ↓              ↓              ↓
┌──────────────────────────────────────────────────────┐
│                   Agent Layer                        │
├──────────────┬──────────────┬──────────────┬─────────┤
│ ProductMgr   │   Planner    │  Developer   │ Reviewer│
├──────────────┼──────────────┼──────────────┼─────────┤
│ Creates      │ Creates      │  Generates   │ Reviews │
│ Spec v1,v2.. │ Plan v1,v2.. │  Code v1,v2  │  Code   │
│              │              │  Test v1,v2  │  Approves
└──────────────┴──────────────┴──────────────┴─────────┘
          ↓              ↓              ↓              ↓
┌────────────────────────────────────────────────────────┐
│              Ticket (State Machine)                    │
│  - Current State: BACKLOG→PLANNING→...→DONE           │
│  - Artifacts: specs[], plans[], codes[], tests[]      │
│  - Messages: Agent interactions                       │
│  - Transitions: State change history                  │
└────────────────────────────────────────────────────────┘
```

### Models

#### TicketState
- `BACKLOG`: Initial state
- `PLANNING`: Specification created, plan being developed
- `DEVELOPMENT`: Implementation in progress
- `REVIEW`: Code under review
- `DONE`: Approved (terminal state)

#### Key Data Structures

**Ticket**
```python
- ticket_id: Unique identifier
- current_state: TicketState
- specs: List[Artifact]  # specification versions
- plans: List[Artifact]  # plan versions
- codes: List[Artifact]  # code versions
- tests: List[Artifact]  # test versions
- state_transitions: List[StateTransition]
- messages: List[Message]  # agent communications
- review_iterations: int  # number of review cycles
- revision_count: int  # times sent back for revision
```

**Artifact**
```python
- artifact_type: str  # 'spec', 'plan', 'code', 'test'
- version: int  # incremented per revision
- content: str  # actual artifact content
- agent_created_by: str  # which agent created it
- feedback: Optional[str]
```

## 🤖 Agents

### 1. ProductManagerAgent
**Role**: Creates initial specification from ticket

**Behavior**:
- Reads ticket title and description
- Generates comprehensive specification with requirements
- On revision: Updates spec based on review feedback
- Output: `spec_v1`, `spec_v2`, etc.

**Typical Output**:
```
SPECIFICATION: User Login
- Functional Requirements
- Non-Functional Requirements
- Acceptance Criteria
- Dependencies
```

### 2. PlannerAgent
**Role**: Converts specification into implementation plan

**Behavior**:
- Reads latest specification
- Creates detailed implementation plan with phases
- On revision: Adjusts plan based on feedback
- Output: `plan_v1`, `plan_v2`, etc.

**Typical Output**:
```
IMPLEMENTATION PLAN
- Phase 1: Setup & Structure
- Phase 2: Core Implementation
- Phase 3: Testing
- Phase 4: Documentation
- TIMELINE: 4-8 hours estimated
```

### 3. DeveloperAgent
**Role**: Generates code and test suite

**Behavior**:
- Reads implementation plan
- Generates Python implementation code
- Generates corresponding unit tests
- On revision: Improves code quality based on feedback
- Output: `code_v1`, `code_v2`, `test_v1`, `test_v2`, etc.

**Generated Artifacts**:
- Main class with implementation
- Unit tests with coverage
- Error handling and documentation

### 4. ReviewerAgent
**Role**: Reviews code and decides approval

**Behavior**:
- Reviews code quality and test coverage
- Generates structured feedback with severity levels
- Decides: APPROVE → DONE or REJECT → DEVELOPMENT
- Approval logic: Based on issues count and severity
- Output: ReviewFeedback with issues and suggestions

**Feedback Types**:
- Issues: Things that must be fixed
- Suggestions: Optional improvements
- Severity: info, warning, critical

### 5. EvaluatorAgent (Optional)
**Role**: Calculates metrics for a completed run

**Calculated Metrics**:
- `review_iterations`: Number of review cycles
- `revision_count`: Times code was rejected
- `total_artifacts`: Total generated artifacts
- `state_transitions`: Number of state changes
- `quality_score`: 0-100 quality estimate
- `total_duration_seconds`: Time from start to finish

## 📦 Project Structure

```
multi-agent-project/
├── main.py                      # Entry point (CLI + interactive)
├── models.py                    # Core data models
├── orchestrator.py              # Central orchestration logic
├── requirements.txt             # Python dependencies
│
├── agents/
│   ├── __init__.py
│   ├── base_agent.py           # Abstract base class
│   └── concrete_agents.py       # All agent implementations
│
├── state_machine/
│   ├── __init__.py
│   └── machine.py              # State machine logic
│
├── ui/
│   ├── __init__.py
│   └── dashboard.py            # Streamlit web UI
│
├── tests/
│   ├── __init__.py
│   └── test_scenarios.py        # 10 test scenarios
│
├── logs/
│   ├── system.log              # System logs
│   ├── RUN-*.json              # Individual run logs
│   └── test_report.md          # Test summary report
│
├── artifacts/                   # Generated artifacts storage
└── README.md                    # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- pip

### Installation

```bash
# Clone/navigate to project
cd multi-agent-project

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Running

#### Option 1: Interactive Mode (Recommended)
```bash
python main.py interactive
```

You'll see a menu with options:
1. Run demo with preset scenario
2. Run batch tests (5 scenarios)
3. Create custom scenario
4. Run Streamlit dashboard
5. Exit

#### Option 2: Demo Mode
```bash
python main.py demo
```

Shows the complete sprint lifecycle with detailed output.

#### Option 3: Batch Test
```bash
python main.py batch
```

Runs 5 different test scenarios and generates comparison report.

#### Option 4: Web Dashboard
```bash
python main.py ui
```

Or directly:
```bash
streamlit run ui/dashboard.py
```

Launches interactive Streamlit dashboard at `http://localhost:8501`

## 📊 Dashboard Features

### 1. State Panel
- Current ticket state
- State transition history with timestamps
- Visual flow diagram

### 2. Agent Panel
- List of all agents
- Agent execution count
- Current active agent

### 3. Interactions Panel
- Message timeline
- Agent communications
- Message types (request, response, feedback)

### 4. Artifact Viewer
- Versions of specs, plans, code, tests
- Artifact content viewer
- Version comparison

### 5. Metrics Dashboard
- Review iterations
- Revision count
- Quality score
- Total duration

### 6. Run Controls
- Start new run
- Reset system
- Set random seed
- Save run to JSON

## 📝 Test Scenarios

10 comprehensive test scenarios with varying complexity:

1. **Simple Bug Fix** (Low Complexity) - Quick fix with minimal iterations
2. **User Authentication** (High Complexity) - Full feature with security
3. **SQL Security Patch** (Medium Complexity) - Critical security fix
4. **Performance Optimization** (High Complexity) - Query optimization
5. **API Documentation** (Low Complexity) - Documentation generation
6. **Code Refactoring** (Medium Complexity) - Structural improvements
7. **Third-Party Integration** (High Complexity) - Payment gateway
8. **E2E Testing Setup** (High Complexity) - Testing infrastructure
9. **Database Migration** (High Complexity) - Schema migration
10. **Caching Implementation** (Medium Complexity) - Redis caching

Run individual scenario:
```bash
python tests/test_scenarios.py 1  # Run scenario 1
```

Run all scenarios:
```bash
python tests/test_scenarios.py    # Run all
```

## 📊 Example Output

### Terminal Demo Output

```
╔═══════════════════════════════════════════════════════════════╗
║     🚀 Multi-Agent Sprint Lifecycle System 🚀                 ║
║     Simulating Software Development with AI Agents            ║
╚═══════════════════════════════════════════════════════════════╝

🔧 Initializing system with seed=42...
📝 Creating ticket...
🚀 Starting sprint execution for TICKET-ABC123...

=== ITERATION 1 ===
Current state: BACKLOG
Executing BACKLOG state
ProductManagerAgent executed for ticket TICKET-ABC123
Ticket TICKET-ABC123: BACKLOG → PLANNING (Agent: ProductManagerAgent)

=== ITERATION 2 ===
Current state: PLANNING
Executing PLANNING state
PlannerAgent executed for ticket TICKET-ABC123
Ticket TICKET-ABC123: PLANNING → DEVELOPMENT (Agent: PlannerAgent)

=== ITERATION 3 ===
Current state: DEVELOPMENT
Executing DEVELOPMENT state
DeveloperAgent executed for ticket TICKET-ABC123
Ticket TICKET-ABC123: DEVELOPMENT → REVIEW (Agent: DeveloperAgent)

=== ITERATION 4 ===
Current state: REVIEW
Executing REVIEW state
ReviewerAgent executed for ticket TICKET-ABC123
Code rejected - returning to DEVELOPMENT for revisions

=== ITERATION 5 ===
Current state: DEVELOPMENT
...
```

### JSON Log Structure

```json
{
  "run_id": "RUN-4F3C8B91",
  "ticket": {
    "ticket_id": "TICKET-ABC123",
    "title": "User Authentication",
    "current_state": "DONE",
    "specs": [
      {
        "artifact_type": "spec",
        "version": 1,
        "content": "SPECIFICATION: ...",
        "created_at": "2024-01-15T10:30:45",
        "agent_created_by": "ProductManagerAgent"
      }
    ],
    "plans": [...],
    "codes": [...],
    "tests": [...],
    "state_transitions": [
      {
        "from_state": "BACKLOG",
        "to_state": "PLANNING",
        "agent": "ProductManagerAgent",
        "reason": "Specification created"
      }
    ],
    "review_iterations": 2,
    "revision_count": 1
  },
  "metrics": {
    "review_iterations": 2,
    "revision_count": 1,
    "quality_score": 85.0,
    "total_duration_seconds": 0.45
  }
}
```

## 🔄 Review Loop Example

Typical flow with revisions:

```
1. Developer generates code → REVIEW state
2. Reviewer checks code:
   - Issue: "Missing error handling"
   - Suggestion: "Add logging"
   - Decision: REJECT
3. Code sent back to DEVELOPMENT
4. Developer improves code:
   - Adds error handling
   - Adds logging
   - Creates code_v2
5. Second review:
   - Issue: "Minor documentation"
   - Decision: APPROVE (threshold crossed)
6. Ticket moves to DONE

Result: 2 review iterations, 1 revision, 2 code versions
```

## 📊 Metrics & Evaluation

### Tracked Metrics

1. **Review Iterations**: How many times code went to review
2. **Revision Count**: How many times code was sent back
3. **Quality Score**: Calculated based on revisions
4. **Total Artifacts**: Versions across all types
5. **State Transitions**: Total state changes
6. **Total Duration**: Time from start to DONE

### Quality Score Formula

```
Quality Score = 100 - (revisions × 10) + (low_iterations × 10)
Max: 100, Min: 0
```

### Success Metrics

- **Success Rate**: % of tickets that reached DONE state
- **Average Iterations**: Average review cycles
- **Avg Time to Done**: Average duration

## 🎯 Key Features

✅ **Strict Role Separation**
- Each agent has distinct responsibilities
- No single agent performs everything
- Clear input/output contracts

✅ **State Machine**
- Explicit states and transitions
- Validation of legal transitions
- State history logging

✅ **Artifact Versioning**
- Complete version history
- Tracks who created each version
- Preserves feedback

✅ **Review Loops**
- Reviewer can reject code
- Automatic send-back to development
- Multiple revision cycles supported

✅ **Observable & Reproducible**
- Unique run IDs
- JSON logging of all events
- Deterministic with seed
- Replay capability

✅ **Web Dashboard**
- Real-time monitoring
- Artifact viewer
- Metrics display
- Run controls

✅ **Extensible Design**
- Easy to add new agents
- Pluggable state transitions
- Customizable feedback logic

## 🔧 Customization

### Adding New Agents

1. Create new class inheriting from `BaseAgent`:
```python
from agents.base_agent import BaseAgent

class MyCustomAgent(BaseAgent):
    def __init__(self):
        super().__init__("MyCustomAgent", AgentType.CUSTOM)
    
    def execute(self, ticket):
        # Implementation
        return {'status': 'success', ...}
```

2. Register in orchestrator:
```python
self.agents['MyCustomAgent'] = MyCustomAgent()
self.agent_sequence[TicketState.CUSTOM] = 'MyCustomAgent'
```

### Modifying Approval Logic

Edit `ReviewerAgent._should_approve()` in `agents/concrete_agents.py`.

### Adding New States

1. Add to `TicketState` enum in `models.py`
2. Add transitions in `StateMachine.VALID_TRANSITIONS` in `state_machine/machine.py`
3. Add handler in `SpringOrchestrator._execute_*()` in `orchestrator.py`

## 📚 Code Examples

### Running a Single Ticket

```python
from orchestrator import SpringOrchestrator

# Create orchestrator
orchestrator = SpringOrchestrator(seed=42)

# Create ticket
ticket = orchestrator.create_ticket(
    title="Add Login Feature",
    description="Implement JWT-based user authentication",
    priority="critical"
)

# Run complete sprint
run = orchestrator.execute_sprint(ticket)

# Save results
orchestrator.save_run(run)

# Access results
print(f"Status: {run.status}")
print(f"Iterations: {ticket.review_iterations}")
print(f"Quality: {run.metrics['quality_score']}/100")
```

### Accessing Artifacts

```python
# Get latest spec
latest_spec = ticket.get_latest_artifact('spec')
print(f"Spec v{latest_spec.version}")
print(latest_spec.content)

# Get all specs
for spec in ticket.specs:
    print(f"spec_v{spec.version} by {spec.agent_created_by}")

# Check revision history
print(f"Total code revisions: {len(ticket.codes) - 1}")
```

### Custom Scenario

```python
from orchestrator import SpringOrchestrator

orchestrator = SpringOrchestrator(seed=123)

# Create custom ticket
ticket = orchestrator.create_ticket(
    title="Custom Task",
    description="Task description...",
    priority="high"
)

# Run with custom iterations
run = orchestrator.execute_sprint(ticket, max_iterations=15)

# Manually access ticket state
print(f"Final state: {ticket.current_state.value}")
print(f"Messages: {len(ticket.messages)}")
```

## 🐛 Troubleshooting

### Import Errors
Ensure you're running from project root and have activated virtual environment:
```bash
cd multi-agent-project
source venv/bin/activate  # macOS/Linux or venv\Scripts\activate on Windows
```

### Streamlit Connection Issues
```bash
streamlit run ui/dashboard.py --logger.level=debug
```

### Reproducibility
Remember to set fixed seed:
```python
orchestrator = SpringOrchestrator(seed=42)
```

## 📈 Performance Notes

- Typical single run: < 1 second
- Batch of 5 scenarios: 1-2 seconds
- Dashboard startup: 2-3 seconds
- JSON serialization: < 100ms per run

## 🔮 Future Enhancements

1. **FastAPI Backend** - Async execution, API endpoints
2. **Database Storage** - PostgreSQL/MongoDB for run history
3. **Advanced Metrics** - Burndown charts, velocity tracking
4. **Custom Agent Logic** - JSON-based agent configuration
5. **Multi-Ticket Sprints** - Parallel ticket processing
6. **Team Simulation** - Multiple developers/reviewers
7. **Adaptive Approval** - Machine learning-based reviewer
8. **Artifact Diff Viewer** - Compare versions visually

## 📄 License

MIT License - See LICENSE file

## 👥 Contributing

This is a demonstration project. Feel free to fork and extend!

## 📞 Support

For issues or questions, refer to the documentation sections above or review the source code comments.

---

**Happy Multi-Agent Development! 🚀**
