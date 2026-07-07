"""
Analysis utilities for data analysis
"""
import statistics
from datetime import datetime
from apps.data_preprocessing.models import Record
from .models import PeakHourAnalysis, RouteAnalysis, TrendAnalysis


def analyze_peak_hours(route=None, date=None):
    """Analyze peak hours for a route"""
    query = Record.objects.all()
    
    if route:
        query = query.filter(route=route)
    if date:
        query = query.filter(date=date)
    
    # Group by hour and calculate total passengers
    hour_data = {}
    for record in query:
        hour = record.hour
        if hour not in hour_data:
            hour_data[hour] = []
        hour_data[hour].append(record.passengers)
    
    # Find peak hour
    if hour_data:
        peak_hour = max(hour_data.keys(), key=lambda h: sum(hour_data[h]))
        peak_passengers = sum(hour_data[peak_hour])
        
        analysis = PeakHourAnalysis(
            route=route or 'all',
            peak_hour=peak_hour,
            peak_passengers=peak_passengers,
            date=date,
            analyzed_at=datetime.now()
        )
        analysis.save()
        
        return {
            'peak_hour': peak_hour,
            'peak_passengers': peak_passengers,
            'hour_distribution': {str(h): sum(hour_data[h]) for h in hour_data}
        }
    
    return {'error': 'No data available'}


def analyze_route_usage(route):
    """Comprehensive route usage analysis"""
    records = Record.objects.filter(route=route)
    
    if not records:
        return {'error': 'No data for this route'}
    
    passengers_list = [r.passengers for r in records]
    
    analysis = RouteAnalysis(
        route=route,
        total_passengers=sum(passengers_list),
        average_passengers_per_hour=sum(passengers_list) / len(passengers_list),
        max_passengers=max(passengers_list),
        min_passengers=min(passengers_list),
        standard_deviation=statistics.stdev(passengers_list) if len(passengers_list) > 1 else 0,
        analyzed_at=datetime.now()
    )
    analysis.save()
    
    return {
        'route': route,
        'total_passengers': sum(passengers_list),
        'average_per_hour': round(sum(passengers_list) / len(passengers_list), 2),
        'max': max(passengers_list),
        'min': min(passengers_list),
        'std_dev': round(analysis.standard_deviation, 2)
    }


def analyze_trends(route, date):
    """Analyze hourly trends for a route"""
    records = Record.objects.filter(route=route, date=date).order_by('hour')
    
    if not records:
        return {'error': 'No data available'}
    
    trends = {}
    for i, record in enumerate(records):
        trends[record.hour] = {
            'passengers': record.passengers,
            'time_of_day': record.time_of_day
        }
    
    return {
        'route': route,
        'date': date,
        'hourly_data': trends
    }


def get_busiest_routes(limit=10):
    """Get busiest routes by total passengers"""
    routes = RouteAnalysis.objects.order_by('-total_passengers')[:limit]
    
    data = [
        {
            'route': r.route,
            'total_passengers': r.total_passengers,
            'average_per_hour': round(r.average_passengers_per_hour, 2),
            'max': r.max_passengers
        }
        for r in routes
    ]
    
    return data


def get_hourly_statistics(hour):
    """Get statistics for a specific hour"""
    records = Record.objects.filter(hour=hour)
    
    if not records:
        return {'error': 'No data for this hour'}
    
    passengers_list = [r.passengers for r in records]
    
    return {
        'hour': hour,
        'total_records': len(passengers_list),
        'average_passengers': round(sum(passengers_list) / len(passengers_list), 2),
        'max': max(passengers_list),
        'min': min(passengers_list)
    }
