"""
Views for data analysis
"""
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .analysis import (
    analyze_peak_hours, analyze_route_usage, analyze_trends,
    get_busiest_routes, get_hourly_statistics
)


@api_view(['GET'])
def peak_hours(request):
    """Get peak hour analysis"""
    route = request.query_params.get('route')
    date = request.query_params.get('date')
    
    try:
        result = analyze_peak_hours(route=route, date=date)
        return Response(result)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def route_analysis(request):
    """Get route usage analysis"""
    route = request.query_params.get('route')
    
    if not route:
        return Response({'error': 'Route parameter required'}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        result = analyze_route_usage(route)
        return Response(result)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def trends(request):
    """Get trend analysis"""
    route = request.query_params.get('route')
    date = request.query_params.get('date')
    
    if not route or not date:
        return Response({'error': 'Route and date parameters required'}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        result = analyze_trends(route, date)
        return Response(result)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def busiest_routes(request):
    """Get busiest routes"""
    limit = request.query_params.get('limit', 10)
    try:
        limit = int(limit)
    except ValueError:
        limit = 10
    
    result = get_busiest_routes(limit)
    return Response(result)


@api_view(['GET'])
def hourly_stats(request):
    """Get statistics for specific hour"""
    hour = request.query_params.get('hour')
    
    if not hour:
        return Response({'error': 'Hour parameter required'}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        hour = int(hour)
        result = get_hourly_statistics(hour)
        return Response(result)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
