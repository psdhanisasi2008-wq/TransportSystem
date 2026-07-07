"""
Views for simulation
"""
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .simulation import run_capacity_simulation, run_demand_simulation, get_simulation_results


@api_view(['POST'])
def run_simulation(request):
    """Run what-if simulation"""
    route = request.data.get('route')
    factor = request.data.get('factor')
    scenario_type = request.data.get('type', 'capacity')  # capacity or demand
    scenario_name = request.data.get('scenario_name', '')
    
    if not route or not factor:
        return Response({'error': 'Route and factor required'}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        factor = float(factor)
        
        if scenario_type == 'demand':
            result = run_demand_simulation(route, factor, scenario_name)
        else:
            result = run_capacity_simulation(route, factor, scenario_name)
        
        return Response(result)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_results(request):
    """Get simulation results"""
    route = request.query_params.get('route')
    
    if not route:
        return Response({'error': 'Route parameter required'}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        results = get_simulation_results(route)
        return Response({
            'route': route,
            'results': results
        })
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
