# ⚡ Quick Start Guide

Get the Multi-Agent Sprint System running in 5 minutes.

## 1️⃣ Clone & Setup

```bash
# Navigate to project
cd multi-agent-project

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## 2️⃣ Run Demo (Recommended First Time)

```bash
python main.py demo
```

You'll see:
- ✅ Ticket created
- 🚀 Sprint execution with state transitions
- 📦 Generated artifacts (spec, plan, code, tests)
- 📝 Review iterations
- 📊 Final metrics
- 💾 Log saved to `logs/RUN-*.json`

Expected output:
```
🚀 Multi-Agent Sprint Lifecycle System 🚀

📋 TICKET SUMMARY
ID: TICKET-ABC123
Title: User Authentication Module
Status: DONE

📦 ARTIFACTS GENERATED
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
1. BACKLOG → PLANNING
2. PLANNING → DEVELOPMENT
3. DEVELOPMENT → REVIEW (rejected)
4. DEVELOPMENT → REVIEW (approved)
5. REVIEW → DONE

📝 REVIEW ITERATIONS
Total Iterations: 2
Revisions Required: 1

📊 METRICS
review_iterations: 2
revision_count: 1
quality_score: 80.00
total_duration_seconds: 0.34
```

## 3️⃣ Try Interactive Mode

```bash
python main.py interactive
```

Menu options:
```
Options:
1. Run demo with preset scenario
2. Run batch tests (5 scenarios)
3. Create custom scenario
4. Run Streamlit dashboard
5. Exit
```

### Example: Create Custom Scenario

```
Select option (1-5): 3
Ticket title: Fix Login Bug
Description: Session not persisting across page reloads
Priority (low/medium/high/critical) [medium]: high

[System runs the custom ticket]
```

## 4️⃣ Launch Web Dashboard

```bash
python main.py ui
```

Then open: `http://localhost:8501`

Dashboard features:
- **State Tab** - View state transitions
- **Agents Tab** - Monitor agent execution
- **Interactions Tab** - See agent messages
- **Artifacts Tab** - Browse versions
- **Metrics Tab** - View performance metrics
- **Run Controls** - Start/stop/seed

## 5️⃣ Run Batch Tests

```bash
python main.py batch
```

Tests 5 different scenarios:
1. Simple Bug Fix
2. Add Feature
3. Refactor Code
4. Security Patch
5. Documentation

Generates comparison report in `logs/test_report.md`

## 📊 View Results

All runs saved to `logs/` as JSON:

```bash
logs/
├── RUN-4F3C8B91.json
├── RUN-5D4E9A2C.json
└── test_report.md
```

View a run:
```bash
cat logs/RUN-4F3C8B91.json | python -m json.tool
```

## 🎯 Test Different Scenarios

From interactive menu, select "Run batch tests" to see:
- Simple tickets (low complexity)
- Complex features (high complexity)  
- How approval works
- Revision loop behavior

## 🔧 Customization

### Change Approval Threshold

Edit `agents/concrete_agents.py`:
```python
class ReviewerAgent(BaseAgent):
    def __init__(self, approval_threshold: float = 0.5):  # More lenient
        super().__init__("ReviewerAgent", AgentType.REVIEWER)
        self.approval_threshold = approval_threshold
```

### Adjust Max Iterations

```python
run = orchestrator.execute_sprint(ticket, max_iterations=20)  # More iterations
```

### Use Fixed Seed for Reproducibility

```python
orchestrator = SpringOrchestrator(seed=12345)  # Any number

# Same seed = same results every time
```

## 📚 Understanding the Flow

```
STEP 1: ProductManager
└─ Reads ticket
└─ Generates spec_v1
└─ → PLANNING

STEP 2: Planner  
└─ Reads spec_v1
└─ Generates plan_v1
└─ → DEVELOPMENT

STEP 3: Developer
└─ Reads plan_v1
└─ Generates code_v1 + test_v1
└─ → REVIEW

STEP 4: Reviewer
├─ Option A: APPROVED ✅
│  └─ → DONE (SUCCESS)
│
└─ Option B: REJECTED ❌
   └─ Provides feedback
   └─ → DEVELOPMENT (back for revision)

STEP 5 (if revision): Developer
└─ Reads feedback
└─ Generates code_v2 + test_v2
└─ → REVIEW (second review)

STEP 6: Reviewer (again)
└─ Usually approves after improvement
└─ → DONE ✅
```

## ⚙️ Configuration

Available configurations in code:

| Component | Config | Location |
|-----------|--------|----------|
| Approval Threshold | `0.7` | `agents/concrete_agents.py` line 215 |
| Max Iterations | `10` | `orchestrator.py` line 91 |
| Random Seed | `42` | `main.py` or your code |
| Log Level | `INFO` | `main.py` line 12 |

## 🧪 Pro Tips

1. **For reproducibility**: Always specify seed
   ```python
   orchestrator = SpringOrchestrator(seed=42)
   ```

2. **For debugging**: Check logs
   ```bash
   tail -f logs/system.log
   ```

3. **For analysis**: Load JSON and parse
   ```python
   import json
   with open('logs/RUN-*.json') as f:
       data = json.load(f)
   print(data['metrics'])
   ```

4. **For multiple runs**: Use test_scenarios.py
   ```bash
   python tests/test_scenarios.py
   ```

## 🆘 Quick Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Ensure running from project root |
| Streamlit not found | `pip install streamlit` |
| Logs directory error | `mkdir logs` |
| State transitions wrong | Check seed is same |
| Need 100% reproducibility | Use fixed seed |

## 🎓 Learning Path

1. **Start**: Run `python main.py demo`
2. **Explore**: Try `python main.py interactive`
3. **Dashboard**: Run `python main.py ui`
4. **Analyze**: Review JSON in `logs/`
5. **Extend**: Modify agents in `agents/concrete_agents.py`

## 📖 Full Documentation

See [README.md](README.md) for comprehensive documentation.

## 🚀 Quick Reference

```bash
# Run demo
python main.py demo

# Interactive menu
python main.py interactive

# Web dashboard
python main.py ui

# Batch tests
python main.py batch

# Single test scenario
python tests/test_scenarios.py 1

# All test scenarios
python tests/test_scenarios.py
```

---

**Ready to go! Have fun exploring multi-agent orchestration! 🎉**
