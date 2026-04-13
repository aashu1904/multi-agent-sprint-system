"""
Streamlit UI Dashboard for Multi-Agent Sprint System
"""

import streamlit as st
import json
import sys
from pathlib import Path
from datetime import datetime
import time

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from orchestrator import SpringOrchestrator
from models import TicketState


def initialize_session():
    """Initialize Streamlit session state"""
    if 'orchestrator' not in st.session_state:
        st.session_state.orchestrator = SpringOrchestrator(seed=42)
        st.session_state.current_run = None
        st.session_state.tickets = {}


def render_agent_panel(run):
    """Render agent activity panel"""
    st.subheader("🤖 Active Agents")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    agents = st.session_state.orchestrator.list_agents()
    
    with col1:
        st.metric("Total Agents", len(agents))
    
    with col2:
        st.metric("Current State", run.ticket.current_state.value)
    
    with col3:
        total_messages = len(run.ticket.messages)
        st.metric("Messages", total_messages)
    
    with col4:
        st.metric("Transitions", len(run.ticket.state_transitions))
    
    with col5:
        st.metric("Iterations", run.ticket.review_iterations)
    
    st.divider()
    
    # Agent list
    st.write("**Available Agents:**")
    for agent_name in agents:
        agent = st.session_state.orchestrator.get_agent(agent_name)
        agent_type = agent.agent_type.value if agent else "Unknown"
        st.write(f"- **{agent_name}** ({agent_type}) - Executions: {agent.execution_count}")


def render_state_panel(run):
    """Render state panel"""
    st.subheader("📊 State & Transitions")
    
    ticket = run.ticket
    
    # Current state display
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Current State:** ", )
        state_color = {
            TicketState.BACKLOG: "🟦",
            TicketState.PLANNING: "🟪",
            TicketState.DEVELOPMENT: "🟨",
            TicketState.REVIEW: "🟧",
            TicketState.DONE: "🟩"
        }
        st.write(f"{state_color.get(ticket.current_state, '')} {ticket.current_state.value}")
    
    with col2:
        st.write("**Created At:**")
        st.write(ticket.created_at[:19])
    
    st.divider()
    
    # Transition history
    st.write("**Transition History:**")
    
    if ticket.state_transitions:
        transition_data = []
        for i, trans in enumerate(ticket.state_transitions, 1):
            transition_data.append({
                'Step': i,
                'From': trans.from_state.value,
                'To': trans.to_state.value,
                'Agent': trans.agent,
                'Time': trans.timestamp[:19],
                'Reason': trans.reason[:50] + "..." if len(trans.reason) > 50 else trans.reason
            })
        st.dataframe(transition_data, use_container_width=True)
    else:
        st.info("No transitions yet")


def render_interaction_panel(run):
    """Render interaction panel"""
    st.subheader("💬 Agent Interactions")
    
    messages = run.ticket.messages
    
    if not messages:
        st.info("No interactions yet")
        return
    
    # Message summary
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Messages", len(messages))
    with col2:
        unique_senders = len(set(m.sender for m in messages))
        st.metric("Agents Involved", unique_senders)
    with col3:
        st.metric("Message Types", len(set(m.message_type for m in messages)))
    
    st.divider()
    
    # Message timeline
    st.write("**Message Timeline:**")
    for msg in messages[-10:]:  # Show last 10 messages
        with st.container(border=True):
            col1, col2 = st.columns([3, 1])
            with col1:
                st.write(f"**{msg.sender}** → {msg.recipient}")
                st.write(f"*{msg.message_type}*: {msg.content.get('message', 'N/A')}")
            with col2:
                st.write(f"📅 {msg.timestamp[:19]}")


def render_artifact_viewer(run):
    """Render artifact version viewer"""
    st.subheader("📦 Artifact Evolution")
    
    ticket = run.ticket
    
    # Artifact summary
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Specs", len(ticket.specs))
    with col2:
        st.metric("Plans", len(ticket.plans))
    with col3:
        st.metric("Code", len(ticket.codes))
    with col4:
        st.metric("Tests", len(ticket.tests))
    
    st.divider()
    
    # Select artifact type to view
    artifact_type = st.selectbox(
        "Select artifact type:",
        options=["spec", "plan", "code", "test"]
    )
    
    artifacts_map = {
        "spec": ticket.specs,
        "plan": ticket.plans,
        "code": ticket.codes,
        "test": ticket.tests
    }
    
    artifacts = artifacts_map[artifact_type]
    
    if not artifacts:
        st.info(f"No {artifact_type} artifacts yet")
        return
    
    # Version selector
    versions = [f"v{a.version}" for a in artifacts]
    selected_version = st.selectbox("Select version:", versions)
    version_num = int(selected_version[1:])
    artifact = artifacts[version_num - 1]
    
    # Display artifact
    col1, col2 = st.columns([3, 1])
    with col1:
        st.write(f"**{artifact_type.upper()} {artifact.version}**")
    with col2:
        st.write(f"*by {artifact.agent_created_by}*")
    
    with st.expander("View Full Content"):
        st.code(artifact.content, language="python")
    
    # Metadata
    st.write(f"📅 Created: {artifact.created_at}")
    if artifact.feedback:
        st.write(f"📝 Feedback: {artifact.feedback}")


def render_metrics_dashboard(run):
    """Render metrics dashboard"""
    st.subheader("📈 Metrics Dashboard")
    
    ticket = run.ticket
    
    # Key metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            "Review Iterations",
            ticket.review_iterations,
            delta=None,
            help="Number of review cycles"
        )
    
    with col2:
        st.metric(
            "Revision Count",
            ticket.revision_count,
            delta=None,
            help="Times code was sent back for revision"
        )
    
    with col3:
        success_status = "✅ APPROVED" if ticket.current_state == TicketState.DONE else "⏳ IN PROGRESS"
        st.write(success_status)
    
    st.divider()
    
    # Detailed metrics
    if run.metrics:
        st.write("**Computed Metrics:**")
        metrics = run.metrics
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            total_artifacts = metrics.get('total_artifacts', 0)
            st.metric("Total Artifacts", total_artifacts)
        
        with col2:
            state_trans = metrics.get('state_transitions', 0)
            st.metric("State Transitions", state_trans)
        
        with col3:
            quality_score = metrics.get('quality_score', 0)
            st.metric("Quality Score", f"{quality_score:.0f}/100")
        
        # Duration
        if 'total_duration_seconds' in metrics:
            duration = metrics['total_duration_seconds']
            st.write(f"⏱️ Total Duration: {duration:.2f} seconds")
    
    st.divider()
    
    # Process diagram
    st.write("**Process Flow:**")
    states = [trans.to_state.value for trans in ticket.state_transitions]
    if states:
        flow_text = " → ".join(states)
        st.write(f"`{flow_text}`")


def render_run_controls():
    """Render run control panel"""
    st.subheader("🎮 Run Controls")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("▶️ Start New Run", use_container_width=True):
            st.session_state.start_run = True
    
    with col2:
        if st.button("⏸️ Reset", use_container_width=True):
            st.session_state.current_run = None
            st.rerun()
    
    with col3:
        seed_input = st.number_input("Seed (for reproducibility):", value=42, step=1)
        if st.button("🔄 Set Seed", use_container_width=True):
            st.session_state.orchestrator = SpringOrchestrator(seed=int(seed_input))
    
    with col4:
        if st.button("💾 Save Run", use_container_width=True):
            if st.session_state.current_run:
                filepath = st.session_state.orchestrator.save_run(
                    st.session_state.current_run,
                    output_dir="logs"
                )
                st.success(f"Run saved to {filepath}")


def render_test_scenarios():
    """Render test scenario selector"""
    st.subheader("🧪 Test Scenarios")
    
    scenarios = {
        "Simple Feature": {
            "title": "Add User Login",
            "description": "Implement basic user login functionality",
            "priority": "high"
        },
        "Bug Fix": {
            "title": "Fix SQL Injection Vulnerability",
            "description": "Patch security vulnerability in query handling",
            "priority": "critical"
        },
        "Documentation": {
            "title": "API Documentation",
            "description": "Generate comprehensive API documentation",
            "priority": "medium"
        },
        "Refactoring": {
            "title": "Refactor Authentication Module",
            "description": "Improve code structure and maintainability",
            "priority": "low"
        },
        "Integration": {
            "title": "Integrate Third-party Payment API",
            "description": "Add payment processing capability",
            "priority": "high"
        },
        "Performance Optimization": {
            "title": "Optimize Database Queries",
            "description": "Reduce query execution time by 50%",
            "priority": "medium"
        },
        "New Module": {
            "title": "Analytics Dashboard",
            "description": "Build comprehensive analytics dashboard",
            "priority": "medium"
        },
        "Testing Framework": {
            "title": "Implement E2E Testing Framework",
            "description": "Set up end-to-end testing infrastructure",
            "priority": "high"
        },
        "Migration": {
            "title": "Migrate from v2 to v3 API",
            "description": "Update all endpoints to new API version",
            "priority": "high"
        },
        "Scaling": {
            "title": "Implement Caching Layer",
            "description": "Add Redis caching for performance",
            "priority": "medium"
        }
    }
    
    selector = st.selectbox("Select a scenario:", list(scenarios.keys()))
    scenario = scenarios[selector]
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.write(f"**Title:** {scenario['title']}")
    with col2:
        st.write(f"**Priority:** {scenario['priority']}")
    with col3:
        if st.button("▶️ Run This Scenario", use_container_width=True):
            run_scenario(scenario)


def run_scenario(scenario):
    """Run a specific test scenario"""
    orchestrator = st.session_state.orchestrator
    
    # Create ticket
    ticket = orchestrator.create_ticket(
        title=scenario['title'],
        description=scenario['description'],
        priority=scenario['priority']
    )
    
    # Run sprint
    st.session_state.current_run = orchestrator.execute_sprint(ticket, max_iterations=10)
    st.success("Run completed!")
    st.rerun()


def main():
    """Main Streamlit app"""
    st.set_page_config(
        page_title="Multi-Agent Sprint System",
        page_icon="🚀",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize session
    initialize_session()
    
    # Header
    st.title("🚀 Multi-Agent Sprint Lifecycle System")
    st.markdown("*Simulating software development sprint with AI agents*")
    
    # Sidebar
    with st.sidebar:
        st.header("Navigation")
        page = st.radio(
            "Select View:",
            options=["Dashboard", "Run New Sprint", "View Runs"],
            index=0
        )
    
    # Main content
    if page == "Dashboard":
        if not st.session_state.current_run:
            st.info("👉 No active run. Start a new sprint from the 'Run New Sprint' tab.")
        else:
            run = st.session_state.current_run
            
            tab1, tab2, tab3, tab4, tab5 = st.tabs(
                ["📊 State", "🤖 Agents", "💬 Interactions", "📦 Artifacts", "📈 Metrics"]
            )
            
            with tab1:
                render_state_panel(run)
            
            with tab2:
                render_agent_panel(run)
            
            with tab3:
                render_interaction_panel(run)
            
            with tab4:
                render_artifact_viewer(run)
            
            with tab5:
                render_metrics_dashboard(run)
    
    elif page == "Run New Sprint":
        render_test_scenarios()
        st.divider()
        render_run_controls()
    
    elif page == "View Runs":
        st.write("**Saved Runs:**")
        
        logs_path = Path("logs")
        if logs_path.exists():
            runs = list(logs_path.glob("*.json"))
            if runs:
                for run_file in sorted(runs, reverse=True):
                    with open(run_file, 'r') as f:
                        run_data = json.load(f)
                    
                    with st.expander(f"{run_file.stem} - {run_data.get('status')}"):
                        col1, col2 = st.columns(2)
                        with col1:
                            st.write(f"**Ticket:** {run_data['ticket']['ticket_id']}")
                            st.write(f"**State:** {run_data['ticket']['current_state']}")
                        with col2:
                            st.write(f"**Iterations:** {run_data['ticket']['review_iterations']}")
                            st.write(f"**Status:** {run_data['status']}")
                        
                        st.json(run_data)
            else:
                st.info("No runs saved yet")
        else:
            st.info("Logs directory not found")


if __name__ == "__main__":
    main()
