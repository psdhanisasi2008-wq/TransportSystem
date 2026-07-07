"""
Central API views
"""
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['GET'])
def api_root(request):
    """API root - list all available endpoints"""
    return Response({
        'message': 'Public Transport Analytics API',
        'version': '1.0.0',
        'endpoints': {
            'data': {
                'upload': '/api/data/upload/',
                'records': '/api/data/records/',
                'quality': '/api/data/quality/',
            },
            'analysis': {
                'peak_hours': '/api/analysis/peak-hours/',
                'route': '/api/analysis/route/',
                'trends': '/api/analysis/trends/',
                'busiest_routes': '/api/analysis/busiest-routes/',
            },
            'charts': {
                'line': '/api/charts/line/',
                'bar': '/api/charts/bar/',
                'heatmap': '/api/charts/heatmap/',
                'time_distribution': '/api/charts/time-distribution/',
            },
            'simulation': {
                'run': '/api/simulation/run/',
                'results': '/api/simulation/results/',
            },
            'anomalies': {
                'detect': '/api/anomalies/detect/',
                'active': '/api/anomalies/active/',
                'statistics': '/api/anomalies/statistics/',
            },
            'chat': {
                'send': '/api/chat/',
                'history': '/api/chat/history/',
            }
        }
    })
