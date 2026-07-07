"""
Simulation utilities for what-if analysis
"""
import statistics
from datetime import datetime
from apps.data_preprocessing.models import Record
from .models import SimulationResult


def run_capacity_simulation(route, factor, scenario_name=''):
    """
    Simulate capacity change scenario
    
    Args:
        route: Route to simulate
        factor: Capacity multiplication factor (e.g., 1.3 for 30% increase)
        scenario_name: Description of scenario
    """
    records = Record.objects.filter(route=route)
    
    if not records:
        return {'error': 'No data for this route'}
    
    original_passengers = list(records)
    original_total = sum(r.passengers for r in original_passengers)
    original_avg = statistics.mean(r.passengers for r in original_passengers)
    
    # Calculate simulated values
    simulated_total = int(original_total * factor)
    simulated_avg = original_avg * factor
    
    # Calculate improvement (reduction in congestion if factor < 1)
    improvement = ((original_avg - simulated_avg) / original_avg * 100) if factor < 1 else 0
    
    # Save result
    result = SimulationResult(
        route=route,
        scenario_name=scenario_name or f'Capacity {factor}x',
        original_passengers=original_total,
        simulated_passengers=simulated_total,
        factor=factor,
        original_avg=round(original_avg, 2),
        simulated_avg=round(simulated_avg, 2),
        improvement_percentage=round(improvement, 2),
        created_at=datetime.now()
    )
    result.save()
    
    return {
        'route': route,
        'scenario_name': result.scenario_name,
        'original_total': original_total,
        'simulated_total': simulated_total,
        'original_avg': round(original_avg, 2),
        'simulated_avg': round(simulated_avg, 2),
        'factor': factor,
        'improvement_percentage': round(improvement, 2),
        'recommendation': f"With {factor}x capacity, average load becomes {round(simulated_avg, 2)} passengers"
    }


def run_demand_simulation(route, factor, scenario_name=''):
    """
    Simulate demand change scenario
    
    Args:
        route: Route to simulate
        factor: Demand multiplication factor
        scenario_name: Description of scenario
    """
    records = Record.objects.filter(route=route)
    
    if not records:
        return {'error': 'No data for this route'}
    
    original_passengers = list(records)
    original_total = sum(r.passengers for r in original_passengers)
    original_avg = statistics.mean(r.passengers for r in original_passengers)
    
    # Calculate simulated values (higher demand)
    simulated_total = int(original_total * factor)
    simulated_avg = original_avg * factor
    
    # Calculate stress (increase in congestion)
    stress = ((simulated_avg - original_avg) / original_avg * 100)
    
    # Save result
    result = SimulationResult(
        route=route,
        scenario_name=scenario_name or f'Demand +{(factor-1)*100:.0f}%',
        original_passengers=original_total,
        simulated_passengers=simulated_total,
        factor=factor,
        original_avg=round(original_avg, 2),
        simulated_avg=round(simulated_avg, 2),
        improvement_percentage=-stress,  # Negative for stress
        created_at=datetime.now()
    )
    result.save()
    
    return {
        'route': route,
        'scenario_name': result.scenario_name,
        'original_total': original_total,
        'simulated_total': simulated_total,
        'original_avg': round(original_avg, 2),
        'simulated_avg': round(simulated_avg, 2),
        'factor': factor,
        'stress_percentage': round(stress, 2),
        'recommendation': f"If demand increases by {(factor-1)*100:.0f}%, average load becomes {round(simulated_avg, 2)} passengers"
    }


def get_simulation_results(route):
    """Get all simulation results for a route"""
    results = SimulationResult.objects.filter(route=route).order_by('-created_at')
    
    data = [
        {
            'scenario': r.scenario_name,
            'original_avg': r.original_avg,
            'simulated_avg': r.simulated_avg,
            'improvement': r.improvement_percentage,
            'created_at': r.created_at.isoformat()
        }
        for r in results
    ]
    
    return data
