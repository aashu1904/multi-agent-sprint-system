"""
Core data models for the Multi-Agent Sprint Lifecycle System
"""

from enum import Enum
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional, Any
from datetime import datetime
import json


class TicketState(Enum):
    """Explicit states for ticket lifecycle"""
    BACKLOG = "BACKLOG"
    PLANNING = "PLANNING"
    DEVELOPMENT = "DEVELOPMENT"
    REVIEW = "REVIEW"
    DONE = "DONE"


class AgentType(Enum):
    """Types of agents in the system"""
    PRODUCT_MANAGER = "ProductManagerAgent"
    PLANNER = "PlannerAgent"
    DEVELOPER = "DeveloperAgent"
    REVIEWER = "ReviewerAgent"
    EVALUATOR = "EvaluatorAgent"


@dataclass
class Artifact:
    """Versioned artifact (spec, plan, code, tests)"""
    artifact_type: str  # 'spec', 'plan', 'code', 'test'
    version: int
    content: str
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    agent_created_by: str = ""
    feedback: Optional[str] = None

    def to_dict(self) -> Dict:
        return asdict(self)


@dataclass
class StateTransition:
    """Track state transitions"""
    from_state: TicketState
    to_state: TicketState
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    agent: str = ""
    reason: str = ""

    def to_dict(self) -> Dict:
        return {
            'from_state': self.from_state.value,
            'to_state': self.to_state.value,
            'timestamp': self.timestamp,
            'agent': self.agent,
            'reason': self.reason
        }


@dataclass
class Message:
    """Structured message between agents"""
    sender: str
    recipient: str
    message_type: str  # 'request', 'response', 'feedback', 'acknowledgment'
    content: Dict[str, Any]
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    message_id: str = ""

    def to_dict(self) -> Dict:
        return {
            'sender': self.sender,
            'recipient': self.recipient,
            'message_type': self.message_type,
            'content': self.content,
            'timestamp': self.timestamp,
            'message_id': self.message_id
        }


@dataclass
class ReviewFeedback:
    """Structured feedback from reviewer"""
    approved: bool
    issues: List[str] = field(default_factory=list)
    suggestions: List[str] = field(default_factory=list)
    severity_level: str = "info"  # info, warning, critical
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self) -> Dict:
        return asdict(self)


@dataclass
class Ticket:
    """Main ticket object tracking through sprint lifecycle"""
    ticket_id: str
    title: str
    description: str
    current_state: TicketState = TicketState.BACKLOG
    priority: str = "medium"  # low, medium, high, critical
    
    # Artifacts versioning
    specs: List[Artifact] = field(default_factory=list)
    plans: List[Artifact] = field(default_factory=list)
    codes: List[Artifact] = field(default_factory=list)
    tests: List[Artifact] = field(default_factory=list)
    
    # History tracking
    state_transitions: List[StateTransition] = field(default_factory=list)
    messages: List[Message] = field(default_factory=list)
    review_iterations: int = 0
    revision_count: int = 0
    
    # Metadata
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = field(default_factory=lambda: datetime.now().isoformat())
    last_review_feedback: Optional[ReviewFeedback] = None
    
    def to_dict(self) -> Dict:
        return {
            'ticket_id': self.ticket_id,
            'title': self.title,
            'description': self.description,
            'current_state': self.current_state.value,
            'priority': self.priority,
            'specs': [s.to_dict() for s in self.specs],
            'plans': [p.to_dict() for p in self.plans],
            'codes': [c.to_dict() for c in self.codes],
            'tests': [t.to_dict() for t in self.tests],
            'state_transitions': [st.to_dict() for st in self.state_transitions],
            'messages': [m.to_dict() for m in self.messages],
            'review_iterations': self.review_iterations,
            'revision_count': self.revision_count,
            'created_at': self.created_at,
            'updated_at': self.updated_at,
            'last_review_feedback': self.last_review_feedback.to_dict() if self.last_review_feedback else None
        }

    def get_latest_artifact(self, artifact_type: str) -> Optional[Artifact]:
        """Get the latest version of an artifact"""
        if artifact_type == 'spec' and self.specs:
            return self.specs[-1]
        elif artifact_type == 'plan' and self.plans:
            return self.plans[-1]
        elif artifact_type == 'code' and self.codes:
            return self.codes[-1]
        elif artifact_type == 'test' and self.tests:
            return self.tests[-1]
        return None
    
    def spec_revision_count(self) -> int:
        """Get number of spec revisions"""
        return max(0, len(self.specs) - 1)
    
    def plan_revision_count(self) -> int:
        """Get number of plan revisions"""
        return max(0, len(self.plans) - 1)
    
    def code_revision_count(self) -> int:
        """Get number of code revisions"""
        return max(0, len(self.codes) - 1)
    
    def test_revision_count(self) -> int:
        """Get number of test revisions"""
        return max(0, len(self.tests) - 1)


@dataclass
class SprintRun:
    """Complete run information"""
    run_id: str
    ticket: Ticket
    start_time: str = field(default_factory=lambda: datetime.now().isoformat())
    end_time: Optional[str] = None
    status: str = "running"  # running, completed, failed
    metrics: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict:
        return {
            'run_id': self.run_id,
            'ticket': self.ticket.to_dict(),
            'start_time': self.start_time,
            'end_time': self.end_time,
            'status': self.status,
            'metrics': self.metrics
        }
