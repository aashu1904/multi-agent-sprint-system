"""
State Machine for ticket transitions
"""

from enum import Enum
from typing import Dict, Callable, Optional, List, Tuple
from models import TicketState, Ticket, StateTransition
import logging

logger = logging.getLogger(__name__)


class StateMachine:
    """Manages ticket state transitions"""
    
    # Define valid transitions
    VALID_TRANSITIONS: Dict[TicketState, List[TicketState]] = {
        TicketState.BACKLOG: [TicketState.PLANNING],
        TicketState.PLANNING: [TicketState.DEVELOPMENT],
        TicketState.DEVELOPMENT: [TicketState.REVIEW],
        TicketState.REVIEW: [TicketState.DONE, TicketState.DEVELOPMENT],  # Can go back for revision
        TicketState.DONE: [],  # Terminal state
    }
    
    def __init__(self):
        """Initialize state machine"""
        self.transition_callbacks: Dict[Tuple[TicketState, TicketState], List[Callable]] = {}
    
    def is_valid_transition(self, from_state: TicketState, to_state: TicketState) -> bool:
        """Check if transition is valid"""
        allowed = self.VALID_TRANSITIONS.get(from_state, [])
        return to_state in allowed
    
    def transition(self, ticket: Ticket, to_state: TicketState, agent: str = "", reason: str = "") -> bool:
        """Attempt state transition"""
        from_state = ticket.current_state
        
        if not self.is_valid_transition(from_state, to_state):
            logger.error(f"Invalid transition: {from_state.value} -> {to_state.value}")
            return False
        
        # Record transition
        transition = StateTransition(
            from_state=from_state,
            to_state=to_state,
            agent=agent,
            reason=reason
        )
        
        ticket.state_transitions.append(transition)
        ticket.current_state = to_state
        ticket.updated_at = transition.timestamp
        
        logger.info(f"Ticket {ticket.ticket_id}: {from_state.value} -> {to_state.value} (Agent: {agent})")
        
        # Track revision if going back to development
        if from_state == TicketState.REVIEW and to_state == TicketState.DEVELOPMENT:
            ticket.revision_count += 1
            ticket.review_iterations += 1
        
        # Execute callbacks
        key = (from_state, to_state)
        if key in self.transition_callbacks:
            for callback in self.transition_callbacks[key]:
                callback(ticket)
        
        return True
    
    def register_callback(self, from_state: TicketState, to_state: TicketState, callback: Callable):
        """Register callback for specific transition"""
        key = (from_state, to_state)
        if key not in self.transition_callbacks:
            self.transition_callbacks[key] = []
        self.transition_callbacks[key].append(callback)
    
    def get_next_valid_states(self, current_state: TicketState) -> List[TicketState]:
        """Get all valid next states"""
        return self.VALID_TRANSITIONS.get(current_state, [])
    
    def get_transition_path(self, from_state: TicketState, to_state: TicketState) -> Optional[List[TicketState]]:
        """Find path from one state to another"""
        if from_state == to_state:
            return [from_state]
        
        visited = set()
        queue = [(from_state, [from_state])]
        
        while queue:
            current, path = queue.pop(0)
            
            if current == to_state:
                return path
            
            if current in visited:
                continue
            
            visited.add(current)
            
            for next_state in self.VALID_TRANSITIONS.get(current, []):
                if next_state not in visited:
                    queue.append((next_state, path + [next_state]))
        
        return None
