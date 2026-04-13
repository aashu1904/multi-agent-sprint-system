# Project Manifest & File Guide

Complete file structure and purpose of the Multi-Agent Sprint System project.

## 📋 File Directory

### 📄 Root Level Documentation

| File | Purpose |
|------|---------|
| `README.md` | **START HERE** - Comprehensive overview, architecture, usage guide |
| `QUICKSTART.md` | Quick 5-minute setup and first run guide |
| `SETUP.md` | Detailed installation and troubleshooting |
| `ARCHITECTURE.md` | System design, data flow, components diagram |
| `EXAMPLE_OUTPUT.md` | Example terminal output, dashboard, JSON formats |
| `PROJECT_MANIFEST.md` | This file - complete file guide |

### 🔧 Core Application Files

| File | Lines | Purpose |
|------|-------|---------|
| `main.py` | 200+ | **Entry point** - CLI with interactive mode, demo, batch tests |
| `models.py` | 150+ | Core data models (Ticket, Artifact, StateTransition, Message, etc.) |
| `orchestrator.py` | 300+ | Central orchestration - manages flow and agent execution |

### 🤖 Agent Implementation

| File | Purpose |
|------|---------|
| `agents/__init__.py` | Package marker |
| `agents/base_agent.py` | Abstract base class for all agents |
| `agents/concrete_agents.py` | 5 agent implementations (PM, Planner, Dev, Reviewer, Evaluator) |

### 🔄 State Management

| File | Purpose |
|------|---------|
| `state_machine/__init__.py` | Package marker |
| `state_machine/machine.py` | State machine with validation and transitions |

### 🎨 User Interface

| File | Purpose |
|------|---------|
| `ui/__init__.py` | Package marker |
| `ui/dashboard.py` | **Streamlit web dashboard** with 5 tabs and real-time monitoring |

### 🧪 Testing & Scenarios

| File | Purpose |
|------|---------|
| `tests/__init__.py` | Package marker |
| `tests/test_scenarios.py` | 10 test scenarios with batch runner |
| `logs/EXAMPLE_RUN.json` | Example complete JSON run output |
| `logs/` | Directory where all run logs are saved |

### 📦 Dependencies

| File | Purpose |
|------|---------|
| `requirements.txt` | Python package dependencies |

---

## 🚀 Quick Navigation

### Getting Started
1. Read: `README.md` (overview)
2. Read: `QUICKSTART.md` (5-minute setup)
3. Run: `python main.py demo`

### Understanding the System
1. Read: `ARCHITECTURE.md` (design)
2. Read: `models.py` (data structures)
3. Explore: `orchestrator.py` (orchestration logic)

### Running the System
- **Interactive:** `python main.py interactive`
- **Demo:** `python main.py demo`
- **Batch Tests:** `python main.py batch`
- **Dashboard:** `python main.py ui`

### Viewing Results
- Check `logs/` directory for JSON runs
- Review `EXAMPLE_OUTPUT.md` for expected output
- View `logs/EXAMPLE_RUN.json` for JSON structure

---

## 📊 Component Breakdown

### Data Models (models.py)
- `TicketState` - Enum for 5 states
- `AgentType` - Enum for 5 agent types
- `Artifact` - Versioned artifact (spec/plan/code/test)
- `StateTransition` - State change record
- `Message` - Inter-agent communication
- `ReviewFeedback` - Review decision and feedback
- `Ticket` - Main ticket object with all collections
- `SprintRun` - Complete run information

### Agents (agents/concrete_agents.py)
- `ProductManagerAgent` - Creates specs
- `PlannerAgent` - Creates implementation plans
- `DeveloperAgent` - Generates code and tests
- `ReviewerAgent` - Reviews and approves/rejects
- `EvaluatorAgent` - Calculates metrics

### State Machine (state_machine/machine.py)
- `StateMachine` class - Manages transitions and validation
- Valid transitions between 5 states
- Callback system for state changes
- Path finding between states

### Orchestrator (orchestrator.py)
- `SpringOrchestrator` class - Main conductor
- Manages agent execution
- Controls state transitions
- Handles review loops
- Calculates metrics
- Saves/loads runs

### Dashboard (ui/dashboard.py)
- Streamlit multi-page UI
- 5 main tabs (State, Agents, Interactions, Artifacts, Metrics)
- Real-time monitoring
- Run controls
- Test scenario selector

### CLI (main.py)
- Interactive mode with menu
- Demo mode with detailed output
- Batch test runner
- Streamlit launcher

---

## 🔄 Data Flow Example

```
User runs: python main.py demo

main.py
  └─→ SpringOrchestrator.create_ticket()
    └─→ Creates Ticket object
      └─→ SpringOrchestrator.execute_sprint()
        ├─→ ProductManagerAgent.execute()
        │   └─→ Creates spec_v1 artifact
        │   └─→ State: BACKLOG → PLANNING
        ├─→ PlannerAgent.execute()
        │   └─→ Creates plan_v1 artifact
        │   └─→ State: PLANNING → DEVELOPMENT
        ├─→ DeveloperAgent.execute()
        │   └─→ Creates code_v1, test_v1 artifacts
        │   └─→ State: DEVELOPMENT → REVIEW
        ├─→ ReviewerAgent.execute()
        │   ├─→ If approved: State REVIEW → DONE
        │   └─→ If rejected: State REVIEW → DEVELOPMENT
        │       └─→ Loop back to DeveloperAgent
        │       └─→ Creates code_v2, test_v2
        │       └─→ Second review usually approves
        └─→ Returns SprintRun object
          └─→ save_run() → logs/RUN-*.json
            └─→ Print summary and metrics
```

---

## 📁 Directory Structure

```
multi-agent-project/
│
├── agents/
│   ├── __init__.py
│   ├── base_agent.py           (150 lines)
│   └── concrete_agents.py       (450+ lines)
│
├── state_machine/
│   ├── __init__.py
│   └── machine.py              (100+ lines)
│
├── ui/
│   ├── __init__.py
│   └── dashboard.py            (600+ lines)
│
├── tests/
│   ├── __init__.py
│   └── test_scenarios.py        (200+ lines)
│
├── logs/                        (auto-created)
│   ├── system.log
│   ├── EXAMPLE_RUN.json
│   └── [RUN-*.json generated]
│
├── artifacts/                   (repo storage)
│
├── main.py                      (200+ lines)
├── models.py                    (150+ lines)
├── orchestrator.py              (300+ lines)
├── requirements.txt
│
├── README.md                    (400+ lines)
├── QUICKSTART.md                (200+ lines)
├── SETUP.md                     (200+ lines)
├── ARCHITECTURE.md              (400+ lines)
├── EXAMPLE_OUTPUT.md            (300+ lines)
└── PROJECT_MANIFEST.md          (this file)
```

---

## 🎯 Key Classes & Their Relationships

```
BaseAgent (abstract)
├── ProductManagerAgent
├── PlannerAgent
├── DeveloperAgent
├── ReviewerAgent
└── EvaluatorAgent

StateMachine
└── VALID_TRANSITIONS: Dict[TicketState, List[TicketState]]

Ticket
├── specs: List[Artifact]
├── plans: List[Artifact]
├── codes: List[Artifact]
├── tests: List[Artifact]
├── state_transitions: List[StateTransition]
├── messages: List[Message]
└── last_review_feedback: ReviewFeedback

SpringOrchestrator
├── agents: Dict[str, BaseAgent]
├── state_machine: StateMachine
└── runs: Dict[str, SprintRun]

SprintRun
├── ticket: Ticket
├── run_id: str
├── metrics: Dict
└── status: str
```

---

## 💾 File Sizes (Approximate)

| File | Size | Lines |
|------|------|-------|
| models.py | 8KB | 200+ |
| orchestrator.py | 12KB | 300+ |
| agents/concrete_agents.py | 15KB | 400+ |
| ui/dashboard.py | 18KB | 600+ |
| main.py | 8KB | 250+ |
| agents/base_agent.py | 4KB | 80+ |
| state_machine/machine.py | 4KB | 100+ |
| tests/test_scenarios.py | 6KB | 200+ |
| README.md | 15KB | 400+ |
| ARCHITECTURE.md | 18KB | 500+ |
| QUICKSTART.md | 8KB | 250+ |
| SETUP.md | 8KB | 250+ |
| EXAMPLE_OUTPUT.md | 12KB | 300+ |
| **Total project** | **~140KB** | **3500+ lines** |

---

## 🔍 What Each File Does

### models.py
- Defines all data structures
- Implements `to_dict()` methods for JSON serialization
- Provides helper methods (get_latest_artifact, revision_count, etc.)
- **Critical for:** Data model understanding

### orchestrator.py
- Main orchestration logic
- Manages state transitions
- Decomposes states into execution steps
- Handles agent coordination
- Implements review loop logic
- **Critical for:** Understanding system flow

### agents/concrete_agents.py
- 5 complete agent implementations
- Each has specific execute() method
- Simulate realistic behavior
- Generate versioned artifacts
- **Critical for:** Understanding agent behavior

### ui/dashboard.py
- Complete Streamlit dashboard
- 5 information tabs
- Real-time run selection
- Test scenario runner
- **Critical for:** Visualization and testing UI

### main.py
- CLI entry point
- Interactive menu for all functionality
- Demo execution with detailed output
- Batch test execution
- **Critical for:** User interaction

---

## 🎓 Learning Path

**Beginner (5 min):**
1. Run `python main.py demo`
2. View output
3. Check `logs/EXAMPLE_RUN.json`

**Intermediate (30 min):**
1. Read `ARCHITECTURE.md`
2. Review `models.py` structure
3. Run `python main.py batch`
4. Check test report

**Advanced (1-2 hours):**
1. Study `orchestrator.py` flow
2. Review agent implementations
3. Understand state machine
4. Modify agents or add new ones

**Expert:**
1. Extend with custom agents
2. Add new states/transitions
3. Implement FastAPI backend
4. Add to database storage

---

## 📊 Metrics & Stats

### Code Statistics
- **Total Lines:** 3500+
- **Python Files:** 12
- **Documentation:** 5 markdown files
- **Test Scenarios:** 10
- **Agent Types:** 5
- **States:** 5
- **Messages Types:** Multiple

### Performance
- Average sprint: < 500ms
- Batch of 5: 1-2 seconds
- Dashboard startup: 2-3 seconds
- JSON save: < 100ms

### Complexity
- Agents: 5 independent, no god object
- States: 5 with strict transitions
- Artifacts: Versioned with history
- Review Loops: 1-3 iterations typical

---

## ✅ Verification Checklist

After setup, verify:
- [ ] All directories exist
- [ ] All Python files present
- [ ] `requirements.txt` installed
- [ ] `logs/` directory writable
- [ ] `python main.py demo` works
- [ ] `python main.py batch` completes
- [ ] `streamlit run ui/dashboard.py` launches
- [ ] Example run saved as JSON

---

## 🔗 File Dependencies

```
main.py
├── orchestrator.py
│   ├── state_machine/machine.py
│   ├── agents/base_agent.py
│   │   └── models.py
│   └── agents/concrete_agents.py
│       └── models.py
└── models.py

ui/dashboard.py
├── orchestrator.py
│   └── models.py
└── models.py

tests/test_scenarios.py
└── orchestrator.py
    └── models.py
```

---

## 🚀 Quick Commands

```bash
# Setup
pip install -r requirements.txt
mkdir logs

# Run
python main.py demo           # Quick demo
python main.py interactive    # Menu
python main.py batch          # 5 scenarios
python main.py ui             # Web dashboard
streamlit run ui/dashboard.py # Direct UI

# Test
python tests/test_scenarios.py 1    # Scenario 1
python tests/test_scenarios.py      # All scenarios

# View results
cat logs/EXAMPLE_RUN.json | python -m json.tool
ls -la logs/
```

---

## ❓ FAQ

**Q: Where are runs saved?**
A: `logs/RUN-*.json`

**Q: How to make runs reproducible?**
A: Use fixed seed in orchestrator: `SpringOrchestrator(seed=42)`

**Q: How to add a new agent?**
A: Create class in `agents/concrete_agents.py`, inherit from `BaseAgent`

**Q: Where is the state machine?**
A: `state_machine/machine.py`

**Q: How to modify approval threshold?**
A: Edit `ReviewerAgent.__init__()` approval_threshold parameter

**Q: What's the JSON run format?**
A: See `logs/EXAMPLE_RUN.json`

---

**Last Updated:** 2024-01-15
**Project Version:** 1.0
**Status:** Complete & Ready

For questions, refer to README.md or specific .md documentation files!
