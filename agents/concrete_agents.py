"""
Concrete agent implementations
"""

from typing import Dict, Any
from models import Ticket, AgentType, ReviewFeedback
from agents.base_agent import BaseAgent
import random
import logging

logger = logging.getLogger(__name__)


class ProductManagerAgent(BaseAgent):
    """Creates and updates specifications"""
    
    def __init__(self):
        super().__init__("ProductManagerAgent", AgentType.PRODUCT_MANAGER)
    
    def execute(self, ticket: Ticket) -> Dict[str, Any]:
        """Create or update specification"""
        self.log_execution(ticket, {})
        
        latest_spec = self.get_latest_artifact(ticket, 'spec')
        
        if ticket.last_review_feedback and not ticket.last_review_feedback.approved:
            spec_content = self._revise_specification(ticket, latest_spec)
            revision_type = "revision"
        else:
            spec_content = self._create_specification(ticket)
            revision_type = "creation"
        
        spec = self.create_artifact(
            ticket, 'spec', spec_content,
            feedback=f"Spec {revision_type} for: {ticket.title}"
        )
        
        return {
            'status': 'success',
            'artifact_id': f'spec_v{spec.version}',
            'message': f'Created specification version {spec.version}'
        }
    
    def _create_specification(self, ticket: Ticket) -> str:
        spec = f"""
SPECIFICATION: {ticket.title}
Priority: {ticket.priority}
Description: {ticket.description}

REQUIREMENTS:
1. Functional Requirements:
   - Must implement core functionality for: {ticket.title}
   - Should handle edge cases
   - Performance: < 100ms response time

2. Non-Functional Requirements:
   - Maintainability: Code must be well-documented
   - Testability: Minimum 80% code coverage
   - Reliability: No unhandled exceptions

3. Acceptance Criteria:
   - All unit tests pass
   - Code review approved
   - Documentation complete
   - No critical bugs

4. Dependencies:
   - Python 3.9+
"""
        return spec.strip()
    
    def _revise_specification(self, ticket: Ticket, latest_spec: Any) -> str:
        feedback = ticket.last_review_feedback

        issues_text = "\n".join([f"- {issue}" for issue in (feedback.issues or [])])

        revision = f"""
{latest_spec.content if latest_spec else ''}

REVISION #{ticket.spec_revision_count() + 1}:
Based on review feedback:
{issues_text}

UPDATES:
- Clarified requirements
- Added additional edge cases
- Removed ambiguous criteria
- Enhanced testing requirements
"""
        return revision.strip()


class PlannerAgent(BaseAgent):
    """Converts specification into implementation plan"""
    
    def __init__(self):
        super().__init__("PlannerAgent", AgentType.PLANNER)
    
    def execute(self, ticket: Ticket) -> Dict[str, Any]:
        self.log_execution(ticket, {})
        
        spec = self.get_latest_artifact(ticket, 'spec')
        if not spec:
            return {'status': 'error', 'message': 'No specification available'}
        
        if ticket.last_review_feedback and not ticket.last_review_feedback.approved:
            plan_content = self._revise_plan(ticket, spec)
        else:
            plan_content = self._create_plan(ticket, spec)
        
        plan = self.create_artifact(
            ticket, 'plan', plan_content,
            feedback=f"Plan for spec v{spec.version}"
        )
        
        return {
            'status': 'success',
            'artifact_id': f'plan_v{plan.version}',
            'message': f'Created implementation plan version {plan.version}'
        }
    
    def _create_plan(self, ticket: Ticket, spec: Any) -> str:
        plan = f"""
IMPLEMENTATION PLAN: {ticket.title}
Based on: spec_v{spec.version}

PHASES:
1. Setup
2. Implementation
3. Testing
4. Documentation

TIMELINE: 4-8 hours
"""
        return plan.strip()
    
    def _revise_plan(self, ticket: Ticket, spec: Any) -> str:
        feedback = ticket.last_review_feedback

        issues_text = "\n".join([f"- {issue}" for issue in (feedback.issues or [])])

        revision = f"""
{self._create_plan(ticket, spec)}

REVISION #{ticket.plan_revision_count() + 1}:
Feedback items addressed:
{issues_text}

ADJUSTMENTS:
- Improved testing
- Better error handling
"""
        return revision.strip()


class DeveloperAgent(BaseAgent):
    """Generates code and tests"""
    
    def __init__(self):
        super().__init__("DeveloperAgent", AgentType.DEVELOPER)
    
    def execute(self, ticket: Ticket) -> Dict[str, Any]:
        self.log_execution(ticket, {})
        
        plan = self.get_latest_artifact(ticket, 'plan')
        if not plan:
            return {'status': 'error', 'message': 'No plan available'}
        
        code = self.create_artifact(
            ticket, 'code',
            f"# Code for {ticket.title}",
            feedback="Generated code"
        )
        
        tests = self.create_artifact(
            ticket, 'test',
            f"# Tests for {ticket.title}",
            feedback="Generated tests"
        )
        
        return {
            'status': 'success',
            'message': 'Code and tests generated'
        }


class ReviewerAgent(BaseAgent):
    """Reviews output and provides feedback"""
    
    def __init__(self):
        super().__init__("ReviewerAgent", AgentType.REVIEWER)
    
    def execute(self, ticket: Ticket) -> Dict[str, Any]:
        self.log_execution(ticket, {})
        
        issues = ["Minor bug", "Improve naming"]
        
        feedback = ReviewFeedback(
            approved=random.choice([True, False]),
            issues=issues,
            suggestions=["Improve performance"],
            severity_level="medium"
        )
        
        ticket.last_review_feedback = feedback
        
        return {
            'status': 'success',
            'approved': feedback.approved,
            'issues': feedback.issues
        }
class EvaluatorAgent(BaseAgent):
    """Calculates metrics for the run"""
    
    def __init__(self):
        super().__init__("EvaluatorAgent", AgentType.EVALUATOR)
    
    def execute(self, ticket: Ticket) -> Dict[str, Any]:
        self.log_execution(ticket, {})
        
        metrics = {
            "review_iterations": getattr(ticket, "review_iterations", 0),
            "revision_count": getattr(ticket, "revision_count", 0),
            "status": "completed"
        }
        
        return {
            "status": "success",
            "metrics": metrics,
            "message": "Evaluation completed"
        }