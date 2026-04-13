"""
Test scenarios for Multi-Agent Sprint System
"""

from orchestrator import SpringOrchestrator
import json
from pathlib import Path


# Define 10 test scenarios with varying complexity
TEST_SCENARIOS = [
    {
        "name": "Scenario 1: Simple Bug Fix",
        "priority": "high",
        "ticket": {
            "title": "Fix Null Pointer in UserService",
            "description": "NullPointerException occurring in user profile retrieval when optional field is missing"
        },
        "expected_iterations": 2,
        "complexity": "low"
    },
    {
        "name": "Scenario 2: Add Feature - Login",
        "priority": "critical",
        "ticket": {
            "title": "Implement User Login",
            "description": "Add secure user login with JWT token authentication and role-based access"
        },
        "expected_iterations": 3,
        "complexity": "high"
    },
    {
        "name": "Scenario 3: Security Patch",
        "priority": "critical",
        "ticket": {
            "title": "Fix SQL Injection Vulnerability",
            "description": "Patch SQL injection vulnerability in user search functionality"
        },
        "expected_iterations": 2,
        "complexity": "medium"
    },
    {
        "name": "Scenario 4: Performance Optimization",
        "priority": "medium",
        "ticket": {
            "title": "Optimize Database Queries",
            "description": "Reduce N+1 query problem and add appropriate database indexes"
        },
        "expected_iterations": 2,
        "complexity": "high"
    },
    {
        "name": "Scenario 5: API Documentation",
        "priority": "low",
        "ticket": {
            "title": "Generate API Documentation",
            "description": "Create comprehensive OpenAPI documentation for all REST endpoints"
        },
        "expected_iterations": 1,
        "complexity": "low"
    },
    {
        "name": "Scenario 6: Code Refactoring",
        "priority": "medium",
        "ticket": {
            "title": "Refactor Authentication Module",
            "description": "Improve code structure, add unit tests, improve maintainability"
        },
        "expected_iterations": 2,
        "complexity": "medium"
    },
    {
        "name": "Scenario 7: Third-party Integration",
        "priority": "high",
        "ticket": {
            "title": "Integrate Payment Gateway",
            "description": "Integrate Stripe payment processing with webhook handling"
        },
        "expected_iterations": 3,
        "complexity": "high"
    },
    {
        "name": "Scenario 8: Testing Framework Setup",
        "priority": "high",
        "ticket": {
            "title": "Implement E2E Testing Framework",
            "description": "Set up end-to-end testing using Selenium with CI/CD integration"
        },
        "expected_iterations": 3,
        "complexity": "high"
    },
    {
        "name": "Scenario 9: Database Migration",
        "priority": "medium",
        "ticket": {
            "title": "Migrate from PostgreSQL to MongoDB",
            "description": "Migrate existing relational schema to NoSQL document model"
        },
        "expected_iterations": 3,
        "complexity": "high"
    },
    {
        "name": "Scenario 10: Caching Layer Implementation",
        "priority": "medium",
        "ticket": {
            "title": "Implement Redis Caching",
            "description": "Add distributed caching with Redis for performance improvement"
        },
        "expected_iterations": 2,
        "complexity": "medium"
    }
]


def run_test_scenario(scenario_index: int, seed: int = 42) -> dict:
    """
    Run a single test scenario
    
    Args:
        scenario_index: Index in TEST_SCENARIOS (0-9)
        seed: Random seed for reproducibility
    
    Returns:
        Dictionary with scenario results
    """
    if scenario_index < 0 or scenario_index >= len(TEST_SCENARIOS):
        raise ValueError(f"Invalid scenario index: {scenario_index}")
    
    scenario = TEST_SCENARIOS[scenario_index]
    print(f"\n{'='*70}")
    print(f"Running: {scenario['name']}")
    print(f"Complexity: {scenario['complexity']}")
    print(f"Priority: {scenario['priority']}")
    print(f"{'='*70}\n")
    
    # Create orchestrator
    orchestrator = SpringOrchestrator(seed=seed)
    
    # Create and run ticket
    ticket = orchestrator.create_ticket(
        title=scenario['ticket']['title'],
        description=scenario['ticket']['description'],
        priority=scenario['priority']
    )
    
    run = orchestrator.execute_sprint(ticket, max_iterations=10)
    
    # Compile results
    result = {
        'scenario_index': scenario_index,
        'scenario_name': scenario['name'],
        'run_id': run.run_id,
        'ticket_id': ticket.ticket_id,
        'status': run.status,
        'final_state': ticket.current_state.value,
        'review_iterations': ticket.review_iterations,
        'revision_count': ticket.revision_count,
        'metrics': run.metrics,
        'completed': ticket.current_state.value == 'DONE'
    }
    
    # Print summary
    print(f"\nRESULTS:")
    print(f"  Status: {result['status']}")
    print(f"  Final State: {result['final_state']}")
    print(f"  Iterations: {result['review_iterations']}")
    print(f"  Completed: {'✅' if result['completed'] else '❌'}")
    
    # Save run
    filepath = orchestrator.save_run(run)
    result['log_file'] = filepath
    print(f"  Log File: {filepath}")
    
    return result


def run_all_scenarios(seed: int = 42) -> list:
    """
    Run all test scenarios
    
    Args:
        seed: Random seed for reproducibility
    
    Returns:
        List of results for each scenario
    """
    print("\n" + "="*70)
    print("RUNNING ALL TEST SCENARIOS")
    print("="*70)
    
    results = []
    
    for i in range(len(TEST_SCENARIOS)):
        try:
            result = run_test_scenario(i, seed)
            results.append(result)
        except Exception as e:
            print(f"❌ Error running scenario {i}: {str(e)}")
            results.append({
                'scenario_index': i,
                'status': 'error',
                'error': str(e)
            })
    
    # Print summary table
    print("\n\n" + "="*70)
    print("SUMMARY TABLE")
    print("="*70)
    print(f"{'#':<3} {'Scenario':<40} {'Status':<10} {'Iterations':<12}")
    print("-"*70)
    
    for result in results:
        if result.get('status') != 'error':
            print(f"{result['scenario_index']+1:<3} {result['scenario_name'][:40]:<40} "
                  f"{result['status']:<10} {result['review_iterations']:<12}")
        else:
            print(f"{result['scenario_index']+1:<3} {'ERROR':<40} {'failed':<10}")
    
    # Calculate statistics
    completed = sum(1 for r in results if r.get('completed'))
    avg_iterations = sum(r.get('review_iterations', 0) for r in results if 'review_iterations' in r) / len([r for r in results if 'review_iterations' in r]) if any('review_iterations' in r for r in results) else 0
    
    print("\n" + "="*70)
    print("STATISTICS")
    print("="*70)
    print(f"Total Scenarios: {len(results)}")
    print(f"Completed Successfully: {completed}")
    print(f"Success Rate: {(completed/len(results)*100):.1f}%")
    print(f"Average Iterations: {avg_iterations:.1f}")
    
    return results


def generate_comparison_report(results: list) -> str:
    """Generate comparison report"""
    report = "# Test Scenarios Comparison Report\n\n"
    
    report += "## Overview\n"
    report += f"- Total Scenarios: {len(results)}\n"
    report += f"- Successful: {sum(1 for r in results if r.get('completed'))}\n"
    report += f"- Failed: {sum(1 for r in results if not r.get('completed'))}\n\n"
    
    report += "## Detailed Results\n\n"
    
    for result in results:
        report += f"### {result.get('scenario_name', 'Unknown')}\n"
        report += f"- Status: {result.get('status')}\n"
        report += f"- Iterations: {result.get('review_iterations', 'N/A')}\n"
        report += f"- Revisions: {result.get('revision_count', 'N/A')}\n"
        report += f"- Completed: {'✅' if result.get('completed') else '❌'}\n\n"
    
    return report


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        scenario_num = int(sys.argv[1]) - 1
        if 0 <= scenario_num < len(TEST_SCENARIOS):
            run_test_scenario(scenario_num)
        else:
            print(f"Invalid scenario number. Choose 1-{len(TEST_SCENARIOS)}")
    else:
        # Run all scenarios
        results = run_all_scenarios(seed=42)
        
        # Save report
        report = generate_comparison_report(results)
        with open("logs/test_report.md", "w") as f:
            f.write(report)
        
        print("\n✅ Report saved to logs/test_report.md")
