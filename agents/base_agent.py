"""
Base agent class - all agents inherit from this
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, List
from models import Ticket, Message, AgentType, Artifact
from datetime import datetime
import json
import logging

logger = logging.getLogger(__name__)


class BaseAgent(ABC):
    """Abstract base class for all agents"""
    
    def __init__(self, agent_name: str, agent_type: AgentType):
        """Initialize agent"""
        self.agent_name = agent_name
        self.agent_type = agent_type
        self.message_history: List[Message] = []
        self.execution_count = 0
    
    @abstractmethod
    def execute(self, ticket: Ticket) -> Dict[str, Any]:
        """Execute agent logic - must be implemented by subclasses"""
        pass
    
    def send_message(self, recipient: str, message_type: str, content: Dict[str, Any]) -> Message:
        """Send structured message"""
        message = Message(
            sender=self.agent_name,
            recipient=recipient,
            message_type=message_type,
            content=content,
            message_id=f"{self.agent_name}_{datetime.now().timestamp()}"
        )
        self.message_history.append(message)
        logger.debug(f"Message sent from {self.agent_name} to {recipient}: {message_type}")
        return message
    
    def log_execution(self, ticket: Ticket, output: Dict[str, Any]):
        """Log agent execution"""
        self.execution_count += 1
        logger.info(f"{self.agent_name} executed for ticket {ticket.ticket_id}")
    
    def create_artifact(self, ticket: Ticket, artifact_type: str, content: str, feedback: Optional[str] = None) -> Artifact:
        """Create versioned artifact"""
        artifacts_list = {
            'spec': ticket.specs,
            'plan': ticket.plans,
            'code': ticket.codes,
            'test': ticket.tests
        }
        
        artifacts = artifacts_list.get(artifact_type, [])
        version = len(artifacts) + 1
        
        artifact = Artifact(
            artifact_type=artifact_type,
            version=version,
            content=content,
            agent_created_by=self.agent_name,
            feedback=feedback
        )
        
        artifacts.append(artifact)
        logger.info(f"Created {artifact_type}_v{version} in ticket {ticket.ticket_id}")
        return artifact
    
    def get_latest_artifact(self, ticket: Ticket, artifact_type: str) -> Optional[Artifact]:
        """Retrieve latest artifact"""
        return ticket.get_latest_artifact(artifact_type)
