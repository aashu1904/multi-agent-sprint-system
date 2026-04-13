"""
Main entry point for Multi-Agent Sprint System
"""

import logging
import json
import sys
from pathlib import Path
from orchestrator import SpringOrchestrator
from models import TicketState

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/system.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


def print_banner():
    """Print welcome banner"""
    banner = """
    ╔═══════════════════════════════════════════════════════════════╗
    ║     🚀 Multi-Agent Sprint Lifecycle System 🚀                 ║
    ║     Simulating Software Development with AI Agents            ║
    ╚═══════════════════════════════════════════════════════════════╝
    """
    print(banner)


def print_ticket_summary(ticket):
    """Print ticket summary"""
    print("\n📋 TICKET SUMMARY")
    print("=" * 60)
    print(f"ID: {ticket.ticket_id}")
    print(f"Title: {ticket.title}")
    print(f"Description: {ticket.description}")
    print(f"Priority: {ticket.priority}")
    print(f"Status: {ticket.current_state.value}")


def print_artifacts_summary(ticket):
    """Print artifacts summary"""
    print("\n📦 ARTIFACTS GENERATED")
    print("=" * 60)
    print(f"Specifications: {len(ticket.specs)} version(s)")
    for spec in ticket.specs:
        print(f"  - spec_v{spec.version}: Created by {spec.agent_created_by}")
    
    print(f"\nImplementation Plans: {len(ticket.plans)} version(s)")
    for plan in ticket.plans:
        print(f"  - plan_v{plan.version}: Created by {plan.agent_created_by}")
    
    print(f"\nCode Files: {len(ticket.codes)} version(s)")
    for code in ticket.codes:
        print(f"  - code_v{code.version}: Created by {code.agent_created_by}")
    
    print(f"\nTest Suites: {len(ticket.tests)} version(s)")
    for test in ticket.tests:
        print(f"  - test_v{test.version}: Created by {test.agent_created_by}")


def print_state_transitions(ticket):
    """Print state transition history"""
    print("\n🔄 STATE TRANSITIONS")
    print("=" * 60)
    for i, trans in enumerate(ticket.state_transitions, 1):
        print(f"{i}. {trans.from_state.value} → {trans.to_state.value}")
        print(f"   Agent: {trans.agent}")
        print(f"   Time: {trans.timestamp}")
        print(f"   Reason: {trans.reason}")
        print()


def print_review_iterations(ticket):
    """Print review iteration details"""
    print("\n📝 REVIEW ITERATIONS")
    print("=" * 60)
    print(f"Total Iterations: {ticket.review_iterations}")
    print(f"Revisions Required: {ticket.revision_count}")
    
    if ticket.last_review_feedback:
        feedback = ticket.last_review_feedback
        print(f"Last Review Status: {'✅ APPROVED' if feedback.approved else '❌ REJECTED'}")
        if feedback.issues:
            print(f"Issues:")
            for issue in feedback.issues:
                print(f"  - {issue}")
        if feedback.suggestions:
            print(f"Suggestions:")
            for suggestion in feedback.suggestions:
                print(f"  - {suggestion}")


def print_metrics(run):
    """Print metrics"""
    print("\n📊 METRICS")
    print("=" * 60)
    
    if run.metrics:
        for key, value in run.metrics.items():
            if isinstance(value, float):
                print(f"{key}: {value:.2f}")
            else:
                print(f"{key}: {value}")


def demo_full_lifecycle():
    """Run demonstration of full sprint lifecycle"""
    print_banner()
    
    # Initialize orchestrator with fixed seed
    print("🔧 Initializing system with seed=42...")
    orchestrator = SpringOrchestrator(seed=42)
    
    # Create ticket
    print("\n📝 Creating ticket...")
    ticket = orchestrator.create_ticket(
        title="User Authentication Module",
        description="Implement secure user authentication system with JWT tokens and role-based access control",
        priority="critical"
    )
    
    # Run sprint
    print(f"\n🚀 Starting sprint execution for {ticket.ticket_id}...\n")
    run = orchestrator.execute_sprint(ticket, max_iterations=10)
    
    # Print detailed output
    print_banner()
    print_ticket_summary(ticket)
    print_artifacts_summary(ticket)
    print_state_transitions(ticket)
    print_review_iterations(ticket)
    print_metrics(run)
    
    # Save run
    print("\n💾 Saving run...")
    filepath = orchestrator.save_run(run)
    print(f"✅ Run saved to {filepath}")
    
    print("\n" + "=" * 60)
    print(f"Sprint Status: {'✅ COMPLETED' if run.status == 'completed' else '❌ FAILED'}")
    print("=" * 60)


def run_custom_scenario(title: str, description: str, priority: str = "medium"):
    """Run a custom ticket scenario"""
    print_banner()
    
    print(f"🔧 Initializing system...")
    orchestrator = SpringOrchestrator(seed=42)
    
    print(f"\n📝 Creating ticket: {title}")
    ticket = orchestrator.create_ticket(
        title=title,
        description=description,
        priority=priority
    )
    
    print(f"\n🚀 Starting sprint execution...\n")
    run = orchestrator.execute_sprint(ticket, max_iterations=10)
    
    # Print results
    print_banner()
    print_ticket_summary(ticket)
    print_artifacts_summary(ticket)
    print_state_transitions(ticket)
    print_review_iterations(ticket)
    print_metrics(run)
    
    # Save
    filepath = orchestrator.save_run(run)
    print(f"\n✅ Run saved to {filepath}")


def run_batch_test():
    """Run batch of test scenarios"""
    print_banner()
    
    test_scenarios = [
        ("Simple Bug Fix", "Fix null pointer exception in user service", "high"),
        ("Add Feature", "Implement PDF export functionality", "medium"),
        ("Refactor Code", "Improve performance of authentication module", "low"),
        ("Security Patch", "Address SQL injection vulnerability", "critical"),
        ("Documentation", "Create API reference documentation", "medium"),
    ]
    
    results = []
    
    for title, description, priority in test_scenarios:
        print(f"\n{'='*60}")
        print(f"Running: {title}")
        print(f"{'='*60}")
        
        orchestrator = SpringOrchestrator(seed=42)
        ticket = orchestrator.create_ticket(title, description, priority)
        run = orchestrator.execute_sprint(ticket, max_iterations=10)
        
        results.append({
            'scenario': title,
            'status': run.status,
            'iterations': ticket.review_iterations,
            'revisions': ticket.revision_count,
            'quality_score': run.metrics.get('quality_score', 0)
        })
        
        print(f"Result: {run.status}")
        print(f"Iterations: {ticket.review_iterations}")
        print(f"Quality Score: {run.metrics.get('quality_score', 0):.0f}/100")
        
        filepath = orchestrator.save_run(run)
        print(f"Saved: {filepath}")
    
    # Print summary
    print(f"\n{'='*60}")
    print("BATCH TEST SUMMARY")
    print(f"{'='*60}")
    
    for result in results:
        print(f"{result['scenario']}: {result['status']} (Q-Score: {result['quality_score']:.0f}/100)")


def interactive_mode():
    """Interactive mode for custom scenarios"""
    print_banner()
    
    print("\n🎯 INTERACTIVE MODE")
    print("=" * 60)
    
    while True:
        print("\nOptions:")
        print("1. Run demo with preset scenario")
        print("2. Run batch tests (5 scenarios)")
        print("3. Create custom scenario")
        print("4. Run Streamlit dashboard")
        print("5. Exit")
        
        choice = input("\nSelect option (1-5): ").strip()
        
        if choice == "1":
            demo_full_lifecycle()
        elif choice == "2":
            run_batch_test()
        elif choice == "3":
            title = input("Ticket title: ").strip()
            description = input("Description: ").strip()
            priority = input("Priority (low/medium/high/critical) [medium]: ").strip() or "medium"
            run_custom_scenario(title, description, priority)
        elif choice == "4":
            print("🌐 Launching Streamlit dashboard...")
            print("Run: streamlit run ui/dashboard.py")
            break
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid option. Try again.")


if __name__ == "__main__":
    # Ensure logs directory exists
    Path("logs").mkdir(exist_ok=True)
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "demo":
            demo_full_lifecycle()
        elif command == "batch":
            run_batch_test()
        elif command == "ui":
            print("🌐 Launching Streamlit dashboard...")
            import subprocess
            subprocess.run(["streamlit", "run", "ui/dashboard.py"])
        elif command == "interactive":
            interactive_mode()
        else:
            print("Usage: python main.py [demo|batch|ui|interactive]")
            print("  demo       - Run demo with preset scenario")
            print("  batch      - Run batch of 5 test scenarios")
            print("  ui         - Launch Streamlit dashboard")
            print("  interactive - Interactive mode")
    else:
        # Default: interactive mode
        interactive_mode()
