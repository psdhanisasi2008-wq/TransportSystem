"""
Views for anomaly detection
"""
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .detection import (
    detect_anomalies, get_active_anomalies,
    update_anomaly_status, get_anomaly_statistics
)


@api_view(['POST'])
def detect(request):
    """Run anomaly detection"""
    route = request.data.get('route')
    threshold = request.data.get('threshold', 2.0)
    
    try:
        threshold = float(threshold)
        result = detect_anomalies(route=route, threshold=threshold)
        return Response(result)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def active_anomalies(request):
    """Get active anomalies with filters"""
    route = request.query_params.get('route')
    date = request.query_params.get('date')

    query = {'status__in': ['detected', 'acknowledged']}
    if route: query['route'] = route
    if date: query['date'] = date

    try:
        anomalies = Anomaly.objects(**query).order_by('-detected_at')[:50]
        data = [
            {
                'id': str(a.id),
                'route': a.route,
                'date': a.date,
                'hour': a.hour,
                'passengers': a.passengers,
                'expected': round(a.expected_passengers, 2),
                'deviation': round(a.deviation_percentage, 2),
                'severity': a.severity,
                'status': a.status,
                'detected_at': a.detected_at.isoformat()
            }
            for a in anomalies
        ]
        return Response({
            'total': len(data),
            'anomalies': data
        })
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
def update_status(request, anomaly_id):
    """Update anomaly status"""
    new_status = request.data.get('status')
    
    if not new_status:
        return Response({'error': 'Status required'}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        success = update_anomaly_status(anomaly_id, new_status)
        if success:
            return Response({'message': 'Status updated'})
        else:
            return Response({'error': 'Anomaly not found'}, status=404)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def statistics(request):
    """Get anomaly statistics"""
    try:
        stats = get_anomaly_statistics()
        return Response(stats)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
