"""
Views for data preprocessing
"""
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Record, ProcessingLog
from .processing import get_data_quality_report


@api_view(['GET'])
def get_records(request):
    """Get all processed records with optional filters"""
    route = request.query_params.get('route')
    city = request.query_params.get('city')
    
    query = Record.objects.all()
    
    if route:
        query = query.filter(route=route)
    if city:
        query = query.filter(city=city)
    
    records = query[:100]
    data = [
        {
            'id': str(r.id),
            'city': r.city,
            'route': r.route,
            'passengers': r.passengers,
            'date': r.date,
            'time': r.time,
            'hour': r.hour,
            'time_of_day': r.time_of_day
        }
        for r in records
    ]
    
    return Response(data)


@api_view(['GET'])
def get_data_quality(request):
    """Get data quality report"""
    report = get_data_quality_report()
    return Response(report)


@api_view(['GET'])
def get_processing_logs(request):
    """Get processing logs"""
    logs = ProcessingLog.objects.order_by('-started_at')[:10]
    data = [
        {
            'id': str(l.id),
            'operation': l.operation,
            'status': l.status,
            'records_processed': l.records_processed,
            'records_cleaned': l.records_cleaned,
            'records_skipped': l.records_skipped,
            'started_at': l.started_at.isoformat(),
            'completed_at': l.completed_at.isoformat() if l.completed_at else None
        }
        for l in logs
    ]
    return Response(data)
