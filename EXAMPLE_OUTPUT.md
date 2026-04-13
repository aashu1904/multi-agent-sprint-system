# Example Run Output

## Terminal Output Example

When running `python main.py demo`, you will see output like:

```
    ╔═══════════════════════════════════════════════════════════════╗
    ║     🚀 Multi-Agent Sprint Lifecycle System 🚀                 ║
    ║     Simulating Software Development with AI Agents            ║
    ╚═══════════════════════════════════════════════════════════════╝

🔧 Initializing system with seed=42...
📝 Creating ticket...
🚀 Starting sprint execution for TICKET-ABC123...

=== ITERATION 1 ===
2024-01-15 10:30:00 - orchestrator - INFO - Executing BACKLOG state
2024-01-15 10:30:00 - agents.concrete_agents - INFO - ProductManagerAgent executed for ticket TICKET-ABC123
2024-01-15 10:30:06 - state_machine - INFO - Ticket TICKET-ABC123: BACKLOG → PLANNING (Agent: ProductManagerAgent)

=== ITERATION 2 ===
2024-01-15 10:30:11 - orchestrator - INFO - Executing PLANNING state
2024-01-15 10:30:11 - agents.concrete_agents - INFO - PlannerAgent executed for ticket TICKET-ABC123
2024-01-15 10:30:11 - state_machine - INFO - Ticket TICKET-ABC123: PLANNING → DEVELOPMENT (Agent: PlannerAgent)

=== ITERATION 3 ===
2024-01-15 10:30:22 - orchestrator - INFO - Executing DEVELOPMENT state
2024-01-15 10:30:22 - agents.concrete_agents - INFO - DeveloperAgent executed for ticket TICKET-ABC123
2024-01-15 10:30:22 - state_machine - INFO - Ticket TICKET-ABC123: DEVELOPMENT → REVIEW (Agent: DeveloperAgent)

=== ITERATION 4 ===
2024-01-15 10:30:35 - orchestrator - INFO - Executing REVIEW state
2024-01-15 10:30:35 - agents.concrete_agents - INFO - ReviewerAgent executed for ticket TICKET-ABC123
2024-01-15 10:30:35 - orchestrator - INFO - Code rejected - returning to DEVELOPMENT for revisions
2024-01-15 10:30:35 - state_machine - INFO - Ticket TICKET-ABC123: REVIEW → DEVELOPMENT (Agent: ReviewerAgent)

=== ITERATION 5 ===
2024-01-15 10:31:01 - orchestrator - INFO - Executing DEVELOPMENT state
2024-01-15 10:31:01 - agents.concrete_agents - INFO - DeveloperAgent executed for ticket TICKET-ABC123
2024-01-15 10:31:01 - state_machine - INFO - Ticket TICKET-ABC123: DEVELOPMENT → REVIEW (Agent: DeveloperAgent)

=== ITERATION 6 ===
2024-01-15 10:31:12 - orchestrator - INFO - Executing REVIEW state
2024-01-15 10:31:12 - agents.concrete_agents - INFO - ReviewerAgent executed for ticket TICKET-ABC123
2024-01-15 10:31:12 - orchestrator - INFO - Code approved - moving to DONE
2024-01-15 10:31:12 - state_machine - INFO - Ticket TICKET-ABC123: REVIEW → DONE (Agent: ReviewerAgent)
Ticket reached DONE state
Sprint completed in 6 iterations

    ╔═══════════════════════════════════════════════════════════════╗
    ║     🚀 Multi-Agent Sprint Lifecycle System 🚀                 ║
    ║     Simulating Software Development with AI Agents            ║
    ╚═══════════════════════════════════════════════════════════════╝

📋 TICKET SUMMARY
============================================================
ID: TICKET-ABC123
Title: User Authentication Module
Description: Implement secure user authentication system with JWT tokens and role-based access control
Priority: critical
Status: DONE

📦 ARTIFACTS GENERATED
============================================================
Specifications: 1 version(s)
  - spec_v1: Created by ProductManagerAgent

Implementation Plans: 1 version(s)
  - plan_v1: Created by PlannerAgent

Code Files: 2 version(s)
  - code_v1: Created by DeveloperAgent
  - code_v2: Created by DeveloperAgent

Test Suites: 2 version(s)
  - test_v1: Created by DeveloperAgent
  - test_v2: Created by DeveloperAgent

🔄 STATE TRANSITIONS
============================================================
1. BACKLOG → PLANNING
   Agent: ProductManagerAgent
   Time: 2024-01-15T10:30:06.234567
   Reason: Specification created

2. PLANNING → DEVELOPMENT
   Agent: PlannerAgent
   Time: 2024-01-15T10:30:11.345678
   Reason: Implementation plan created

3. DEVELOPMENT → REVIEW
   Agent: DeveloperAgent
   Time: 2024-01-15T10:30:22.456789
   Reason: Code and tests generated

4. REVIEW → DEVELOPMENT
   Agent: ReviewerAgent
   Time: 2024-01-15T10:30:35.567890
   Reason: Revisions required: Add error handling, Add logging

5. DEVELOPMENT → REVIEW
   Agent: DeveloperAgent
   Time: 2024-01-15T10:31:01.678901
   Reason: Code and tests generated

6. REVIEW → DONE
   Agent: ReviewerAgent
   Time: 2024-01-15T10:31:12.789012
   Reason: Code approved by reviewer

📝 REVIEW ITERATIONS
============================================================
Total Iterations: 2
Revisions Required: 1

Last Review Status: ✅ APPROVED
Issues: (none)
Suggestions:
  - Consider adding performance benchmarks
  - Enhance docstrings with examples

📊 METRICS
============================================================
review_iterations: 2
revision_count: 1
total_artifacts: 6
state_transitions: 6
messages_exchanged: 6
quality_score: 80.00
total_duration_seconds: 75.0

============================================================
Sprint Status: ✅ COMPLETED
============================================================

💾 Saving run...
✅ Run saved to logs/RUN-4F3C8B91.json
```

## Batch Test Output

Running `python main.py batch` produces:

```
============================================================
Running: Scenario 1: Simple Bug Fix
============================================================

Executing BACKLOG state
Executing PLANNING state
Executing DEVELOPMENT state
Executing REVIEW state
Code approved - moving to DONE

RESULTS:
  Status: completed
  Final State: DONE
  Iterations: 1
  Completed: ✅
  Log File: logs/RUN-1A2B3C4D.json

... [scenarios 2-5] ...

======================================================================
SUMMARY TABLE
======================================================================
#   Scenario                                Status       Iterations
----------------------------------------------------------------------
1   Scenario 1: Simple Bug Fix              completed    1
2   Scenario 2: Add Feature - Login         completed    2
3   Scenario 3: Security Patch              completed    2
4   Scenario 4: Performance Optimization    completed    3
5   Scenario 5: API Documentation           completed    1

======================================================================
STATISTICS
======================================================================
Total Scenarios: 5
Completed Successfully: 5
Success Rate: 100.0%
Average Iterations: 1.8

✅ Report saved to logs/test_report.md
```

## Dashboard Screenshots (Text Description)

### State Panel
```
📊 State & Transitions

Current State: 🟩 DONE

Transition History:
┌─────┬──────────────┬──────────────┬───────────────────┬─────────────────┐
│Step │From          │To            │Agent              │Time             │
├─────┼──────────────┼──────────────┼───────────────────┼─────────────────┤
│1    │BACKLOG       │PLANNING      │ProductManagerAgent│2024-01-15 10:30 │
│2    │PLANNING      │DEVELOPMENT   │PlannerAgent       │2024-01-15 10:30 │
│3    │DEVELOPMENT   │REVIEW        │DeveloperAgent     │2024-01-15 10:30 │
│4    │REVIEW        │DEVELOPMENT   │ReviewerAgent      │2024-01-15 10:30 │
│5    │DEVELOPMENT   │REVIEW        │DeveloperAgent     │2024-01-15 10:31 │
│6    │REVIEW        │DONE          │ReviewerAgent      │2024-01-15 10:31 │
└─────┴──────────────┴──────────────┴───────────────────┴─────────────────┘
```

### Agents Panel
```
🤖 Active Agents

Total Agents: 5    Current State: DONE    Messages: 6
Transitions: 6     Iterations: 2

Available Agents:
- ProductManagerAgent (PRODUCT_MANAGER) - Executions: 1
- PlannerAgent (PLANNER) - Executions: 1
- DeveloperAgent (DEVELOPER) - Executions: 2
- ReviewerAgent (REVIEWER) - Executions: 2
- EvaluatorAgent (EVALUATOR) - Executions: 0
```

### Artifact Viewer
```
📦 Artifact Evolution

Specs: 1    Plans: 1    Code: 2    Tests: 2

[Select artifact type: code]

VERSION: code_v2
By: DeveloperAgent @ 2024-01-15 10:31:00

Feedback: Improved implementation with error handling and logging

View Full Content:
---
"""
Implementation: User Authentication Module
Auto-generated based on plan v1
REVISION: With improved error handling and logging
"""

import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class UserAuthenticationModule:
    """Main implementation class with enhanced robustness"""
    
    def __init__(self):
        self.data = {}
        self.status = "initialized"
        logger.info("UserAuthenticationModule initialized")
    # ... (more code)
---
```

### Metrics Dashboard
```
📈 Metrics Dashboard

Review Iterations: 2    Revision Count: 1    Status: ✅ APPROVED

Computed Metrics:
Total Artifacts: 6    State Transitions: 6    Quality Score: 80/100

⏱️ Total Duration: 75.00 seconds

Process Flow:
`BACKLOG → PLANNING → DEVELOPMENT → REVIEW → DEVELOPMENT → REVIEW → DONE`
```

## JSON Run Format

See [logs/EXAMPLE_RUN.json](logs/EXAMPLE_RUN.json) for complete structure.

Key sections:
```json
{
  "run_id": "RUN-4F3C8B91",
  "ticket": {
    "ticket_id": "TICKET-ABC123",
    "title": "User Authentication Module",
    "current_state": "DONE",
    "specs": [
      {
        "artifact_type": "spec",
        "version": 1,
        "content": "SPECIFICATION: ..."
      }
    ],
    "review_iterations": 2,
    "revision_count": 1
  },
  "metrics": {
    "quality_score": 80.0,
    "total_duration_seconds": 75.0
  }
}
```

## Interactive Menu Output

```
    ╔═══════════════════════════════════════════════════════════════╗
    ║     🚀 Multi-Agent Sprint Lifecycle System 🚀                 ║
    ║     Simulating Software Development with AI Agents            ║
    ╚═══════════════════════════════════════════════════════════════╝


🎯 INTERACTIVE MODE
======================================================================

Options:
1. Run demo with preset scenario
2. Run batch tests (5 scenarios)
3. Create custom scenario
4. Run Streamlit dashboard
5. Exit

Select option (1-5): 3

Ticket title: Add Admin Dashboard
Description: Create comprehensive admin dashboard with user management and analytics
Priority (low/medium/high/critical) [medium]: high

======================================================================
Running: Add Admin Dashboard
======================================================================

[... execution output ...]

✅ Run saved to logs/RUN-5E6F7G8H.json
```

## Streamlit Web UI

Launching `streamlit run ui/dashboard.py` shows:

```
🚀 Multi-Agent Sprint Lifecycle System
*Simulating software development sprint with AI agents*

[Navigation Sidebar]
- Dashboard (selected)
- Run New Sprint
- View Runs

[Main Content - Five Tabs]

TAB 1: 📊 State
- Shows state transitions in table format
- Current state with color coding

TAB 2: 🤖 Agents
- Lists all agents and their execution counts
- Shows active agent

TAB 3: 💬 Interactions  
- Message timeline
- Agent communications

TAB 4: 📦 Artifacts
- Version selector
- Full content viewer

TAB 5: 📈 Metrics
- Key metrics displayed
- Quality score
```

---

This gives you a complete picture of what the system outputs! 🎉
