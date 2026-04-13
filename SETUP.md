# Installation & Setup Guide

## System Requirements

- **OS**: Windows, macOS, or Linux
- **Python**: 3.9 or higher
- **RAM**: Minimum 2GB (4GB recommended)
- **Disk**: 100MB free space
- **Internet**: Not required (no external APIs)

## Step-by-Step Installation

### 1. Clone/Navigate to Project

```bash
cd multi-agent-project
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Verify installation:
```bash
pip list
```

Should show:
- streamlit (1.28.1+)
- python-json-logger (2.0.7+)
- flask (3.0.0+)
- fastapi (0.104.1+)

### 4. Verify Project Structure

```bash
ls -la  # or dir on Windows
```

Should contain:
```
agents/
state_machine/
ui/
tests/
logs/
main.py
models.py
orchestrator.py
requirements.txt
README.md
QUICKSTART.md
ARCHITECTURE.md
```

### 5. Create Logs Directory

```bash
mkdir logs
```

## First Run

### Option A: Interactive Mode (Recommended)

```bash
python main.py interactive
```

Then select option 1 for demo.

### Option B: Direct Demo

```bash
python main.py demo
```

### Option C: Web UI

```bash
streamlit run ui/dashboard.py
```

## Troubleshooting Installation

### Issue: `No module named 'streamlit'`
**Solution:**
```bash
pip install streamlit==1.28.1
```

### Issue: Python not found
**Solution:**
Ensure Python 3.9+ is in your PATH:
```bash
python --version
# or
python3 --version
```

### Issue: Virtual environment not activated
**Solution:**
Windows:
```bash
venv\Scripts\activate
```

macOS/Linux:
```bash
source venv/bin/activate
```

Check: Command line should show `(venv)` at the start.

### Issue: Permission denied on Unix
**Solution:**
```bash
chmod +x venv/bin/activate
source venv/bin/activate
```

### Issue: `Can't find logs directory`
**Solution:**
```bash
mkdir logs
# or
python -c "from pathlib import Path; Path('logs').mkdir(exist_ok=True)"
```

## Verify Installation

Run verification script:

```python
# save as verify.py
import sys
print(f"Python: {sys.version}")
print(f"Version: {sys.version_info.major}.{sys.version_info.minor}")

try:
    import streamlit
    print("✓ Streamlit installed")
except:
    print("✗ Streamlit missing")

try:
    from orchestrator import SpringOrchestrator
    print("✓ Orchestrator module OK")
except:
    print("✗ Orchestrator module error")

try:
    from models import Ticket, TicketState
    print("✓ Models module OK")
except:
    print("✗ Models module error")

print("\nAll checks passed! ✅")
```

Run it:
```bash
python verify.py
```

## Directory Layout After Setup

```
multi-agent-project/
├── agents/
│   ├── __init__.py
│   ├── base_agent.py
│   └── concrete_agents.py
├── state_machine/
│   ├── __init__.py
│   └── machine.py
├── ui/
│   ├── __init__.py
│   └── dashboard.py
├── tests/
│   ├── __init__.py
│   └── test_scenarios.py
├── logs/
│   ├── system.log
│   ├── EXAMPLE_RUN.json
│   └── [new runs saved here]
├── main.py
├── models.py
├── orchestrator.py
├── requirements.txt
├── README.md
├── QUICKSTART.md
├── ARCHITECTURE.md
├── SETUP.md (this file)
└── venv/
    ├── bin/ (or Scripts on Windows)
    ├── lib/
    └── pyvenv.cfg
```

## Running Tests

### Single Test Scenario

```bash
python tests/test_scenarios.py 1  # Run scenario 1
```

### All Test Scenarios

```bash
python tests/test_scenarios.py
```

This generates `logs/test_report.md`

## Common Commands

```bash
# Start interactive menu
python main.py interactive

# Run single demo
python main.py demo

# Run batch tests
python main.py batch

# Start web UI
python main.py ui
streamlit run ui/dashboard.py

# Check logs
tail logs/system.log

# View saved run
cat logs/RUN-*.json | python -m json.tool

# Find all runs
ls -la logs/

# Clean logs
rm logs/RUN-*.json
```

## Environment Variables (Optional)

Create `.env` file (optional):

```bash
# Log level: DEBUG, INFO, WARNING, ERROR
LOG_LEVEL=INFO

# Default random seed
DEFAULT_SEED=42

# Max iterations per sprint
MAX_ITERATIONS=10

# Approval threshold (0.0-1.0)
APPROVAL_THRESHOLD=0.7
```

## Deactivating Virtual Environment

When done:

```bash
deactivate
```

Note: `(venv)` will disappear from command line.

## Reinstalling

If you need to start fresh:

```bash
# Remove virtual environment
rm -rf venv  # or rmdir venv /s on Windows

# Recreate it
python -m venv venv

# Reactivate and install
# (follow steps 2-3 above)
```

## Next Steps

1. Read [QUICKSTART.md](QUICKSTART.md)
2. Run `python main.py demo`
3. Explore [README.md](README.md)
4. Check [ARCHITECTURE.md](ARCHITECTURE.md)

## Support

For issues:
1. Check the troubleshooting section above
2. Verify Python version: `python --version`
3. Verify installation: `pip list`
4. Check logs: `cat logs/system.log`
5. Review README.md for more details

---

Installation complete! 🎉 Ready to go with `python main.py interactive`
