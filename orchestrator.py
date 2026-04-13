"""
Central orchestrator managing sprint lifecycle
"""

from typing import Dict, Any, Optional, List
from models import Ticket, TicketState, SprintRun, Message
from state_machine.machine import StateMachine
from agents.base_agent import BaseAgent
from agents.concrete_agents import (
    ProductManagerAgent, PlannerAgent, DeveloperAgent, 
    ReviewerAgent, EvaluatorAgent
)
import logging
import json
from datetime import datetime
from pathlib import Path
import uuid
import random

logger = logging.getLogger(__name__)


class SpringOrchestrator:
    """Central orchestrator for sprint lifecycle"""
    
    def __init__(self, seed: Optional[int] = None):
        """Initialize orchestrator"""
        self.state_machine = StateMachine()
        
        # Initialize agents
        self.agents: Dict[str, BaseAgent] = {
            'ProductManagerAgent': ProductManagerAgent(),
            'PlannerAgent': PlannerAgent(),
            'DeveloperAgent': DeveloperAgent(),
            'ReviewerAgent': ReviewerAgent(),
            'EvaluatorAgent': EvaluatorAgent()
        }
        
        # Agent sequence for normal flow
        self.agent_sequence = {
            TicketState.BACKLOG: 'ProductManagerAgent',
            TicketState.PLANNING: 'PlannerAgent',
            TicketState.DEVELOPMENT: 'DeveloperAgent',
            TicketState.REVIEW: 'ReviewerAgent'
        }
        
        self.runs: Dict[str, SprintRun] = {}
        
        if seed is not None:
            random.seed(seed)
            logger.info(f"Orchestrator initialized with seed: {seed}")
    
    def create_ticket(self, title: str, description: str, priority: str = "medium") -> Ticket:
        """Create new ticket"""
        ticket_id = f"TICKET-{uuid.uuid4().hex[:8].upper()}"
        ticket = Ticket(
            ticket_id=ticket_id,
            title=title,
            description=description,
            priority=priority
        )
        logger.info(f"Created ticket: {ticket_id}")
        return ticket
    
    def start_run(self, ticket: Ticket) -> SprintRun:
        """Start a new sprint run"""
        run_id = f"RUN-{uuid.uuid4().hex[:8].upper()}"
        run = SprintRun(run_id=run_id, ticket=ticket)
        self.runs[run_id] = run
        logger.info(f"Started run: {run_id} for ticket: {ticket.ticket_id}")
        return run
    
    def execute_sprint(self, ticket: Ticket, max_iterations: int = 10) -> SprintRun:
        """Execute complete sprint for a ticket"""
        run = self.start_run(ticket)
        iteration = 0
        
        try:
            while ticket.current_state != TicketState.DONE and iteration < max_iterations:
                iteration += 1
                logger.info(f"=== ITERATION {iteration} ===")
                logger.info(f"Current state: {ticket.current_state.value}")
                
                # Execute current state
                success = self._execute_state(ticket, run)
                
                if not success:
                    logger.error("State execution failed")
                    break
                
                # Check for terminal state
                if ticket.current_state == TicketState.DONE:
                    logger.info("Ticket reached DONE state")
                    break
            
            # Finalize run
            run.end_time = datetime.now().isoformat()
            run.status = "completed"
            run.metrics = self._calculate_metrics(ticket)
            
            logger.info(f"Sprint completed in {iteration} iterations")
            
        except Exception as e:
            logger.error(f"Sprint execution failed: {str(e)}", exc_info=True)
            run.status = "failed"
        
        return run
    
    def _execute_state(self, ticket: Ticket, run: SprintRun) -> bool:
        """Execute actions for current state"""
        current_state = ticket.current_state
        
        if current_state == TicketState.BACKLOG:
            return self._execute_backlog(ticket, run)
        elif current_state == TicketState.PLANNING:
            return self._execute_planning(ticket, run)
        elif current_state == TicketState.DEVELOPMENT:
            return self._execute_development(ticket, run)
        elif current_state == TicketState.REVIEW:
            return self._execute_review(ticket, run)
        elif current_state == TicketState.DONE:
            return True
        
        return False
    
    def _execute_backlog(self, ticket: Ticket, run: SprintRun) -> bool:
        """Execute BACKLOG state"""
        logger.info("Executing BACKLOG state")
        
        # Product Manager creates specification
        agent = self.agents['ProductManagerAgent']
        result = agent.execute(ticket)
        
        if result.get('status') != 'success':
            logger.error("ProductManager execution failed")
            return False
        
        # Record interaction
        msg = self._record_interaction(ticket, agent.agent_name, result)
        
        # Transition to PLANNING
        self.state_machine.transition(
            ticket,
            TicketState.PLANNING,
            agent=agent.agent_name,
            reason="Specification created"
        )
        
        return True
    
    def _execute_planning(self, ticket: Ticket, run: SprintRun) -> bool:
        """Execute PLANNING state"""
        logger.info("Executing PLANNING state")
        
        # Planner creates plan
        agent = self.agents['PlannerAgent']
        result = agent.execute(ticket)
        
        if result.get('status') != 'success':
            logger.error("Planner execution failed")
            return False
        
        # Record interaction
        self._record_interaction(ticket, agent.agent_name, result)
        
        # Transition to DEVELOPMENT
        self.state_machine.transition(
            ticket,
            TicketState.DEVELOPMENT,
            agent=agent.agent_name,
            reason="Implementation plan created"
        )
        
        return True
    
    def _execute_development(self, ticket: Ticket, run: SprintRun) -> bool:
        """Execute DEVELOPMENT state"""
        logger.info("Executing DEVELOPMENT state")
        
        # Developer generates code and tests
        agent = self.agents['DeveloperAgent']
        result = agent.execute(ticket)
        
        if result.get('status') != 'success':
            logger.error("Developer execution failed")
            return False
        
        # Record interaction
        self._record_interaction(ticket, agent.agent_name, result)
        
        # Transition to REVIEW
        self.state_machine.transition(
            ticket,
            TicketState.REVIEW,
            agent=agent.agent_name,
            reason="Code and tests generated"
        )
        
        return True
    
    def _execute_review(self, ticket: Ticket, run: SprintRun) -> bool:
        """Execute REVIEW state"""
        logger.info("Executing REVIEW state")
        
        # Reviewer reviews code
        agent = self.agents['ReviewerAgent']
        result = agent.execute(ticket)
        
        if result.get('status') != 'success':
            logger.error("Reviewer execution failed")
            return False
        
        # Record interaction
        self._record_interaction(ticket, agent.agent_name, result)
        
        # Determine next state based on approval
        approved = result.get('approved', False)
        
        if approved:
            logger.info("Code approved - moving to DONE")
            next_state = TicketState.DONE
            reason = "Code approved by reviewer"
        else:
            logger.info("Code rejected - returning to DEVELOPMENT for revisions")
            next_state = TicketState.DEVELOPMENT
            reason = f"Revisions required: {', '.join(result.get('feedback', {}).get('issues', []))}"
        
        # Transition
        self.state_machine.transition(
            ticket,
            next_state,
            agent=agent.agent_name,
            reason=reason
        )
        
        return True
    
    def _record_interaction(self, ticket: Ticket, agent_name: str, result: Dict[str, Any]) -> Message:
        """Record agent interaction as message"""
        message = Message(
            sender=agent_name,
            recipient="Orchestrator",
            message_type="result",
            content={
                'status': result.get('status'),
                'message': result.get('message'),
                'details': {k: v for k, v in result.items() if k not in ['status', 'message']}
            }
        )
        ticket.messages.append(message)
        return message
    
    def _calculate_metrics(self, ticket: Ticket) -> Dict[str, Any]:
        """Calculate run metrics"""
        evaluator = self.agents['EvaluatorAgent']
        result = evaluator.execute(ticket)
        
        metrics = result.get('metrics', {})
        
        # Add timing metrics
        if ticket.state_transitions:
            start_time = datetime.fromisoformat(ticket.created_at)
            end_time = datetime.fromisoformat(ticket.state_transitions[-1].timestamp)
            duration = (end_time - start_time).total_seconds()
            metrics['total_duration_seconds'] = duration
        
        return metrics
    
    def get_run(self, run_id: str) -> Optional[SprintRun]:
        """Retrieve run information"""
        return self.runs.get(run_id)
    
    def save_run(self, run: SprintRun, output_dir: str = "logs") -> str:
        """Save run to JSON file"""
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        filename = f"{output_dir}/{run.run_id}.json"
        with open(filename, 'w') as f:
            json.dump(run.to_dict(), f, indent=2)
        
        logger.info(f"Run saved to {filename}")
        return filename
    
    def load_run(self, filename: str) -> Optional[SprintRun]:
        """Load run from JSON file"""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            logger.info(f"Run loaded from {filename}")
            # TODO: Reconstruct SprintRun from data
            return None
        except Exception as e:
            logger.error(f"Failed to load run: {str(e)}")
            return None
    
    def get_agent(self, agent_name: str) -> Optional[BaseAgent]:
        """Get agent by name"""
        return self.agents.get(agent_name)
    
    def list_agents(self) -> List[str]:
        """List all available agents"""
        return list(self.agents.keys())
