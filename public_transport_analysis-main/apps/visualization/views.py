"""
Views for visualization with MongoDB Aggregation support
"""
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from apps.data_preprocessing.models import Record

def get_filter_query(request):
    """Utility to build filter query from request params"""
    query = {}
    route = request.query_params.get('route')
    city = request.query_params.get('city')
    date = request.query_params.get('date')
    
    if route: query['route'] = route
    if city: query['city'] = city
    if date: query['date'] = date
    return query

@api_view(['GET'])
def line_chart(request):
    """Get line chart for hourly trend using MongoDB Aggregation"""
    query = get_filter_query(request)
    
    pipeline = []
    if query:
        pipeline.append({"$match": query})
    
    pipeline.append({
        "$group": {
            "_id": "$hour",
            "avg_passengers": {"$avg": "$passengers"}
        }
    })
    pipeline.append({"$sort": {"_id": 1}})
    
    results = list(Record.objects.aggregate(pipeline))
    
    hours = [f"{r['_id']}:00" for r in results]
    passengers = [round(r['avg_passengers'], 2) for r in results]
    
    return Response({
        'hours': hours,
        'passengers': passengers
    })

@api_view(['GET'])
def bar_chart(request):
    """Get bar chart for busiest routes using MongoDB Aggregation"""
    query = get_filter_query(request)
    
    pipeline = []
    if query:
        pipeline.append({"$match": query})
        
    pipeline.append({
        "$group": {
            "_id": "$route",
            "total_passengers": {"$sum": "$passengers"}
        }
    })
    pipeline.append({"$sort": {"total_passengers": -1}})
    pipeline.append({"$limit": 10})
    
    results = list(Record.objects.aggregate(pipeline))
    
    routes = [r['_id'] for r in results]
    passengers = [r['total_passengers'] for r in results]
    
    return Response({
        'routes': routes,
        'passengers': passengers
    })

@api_view(['GET'])
def heatmap(request):
    """Get heatmap for route-hour congestion using MongoDB Aggregation"""
    query = get_filter_query(request)
    
    # We need a matrix of Route vs Hour
    pipeline = []
    if query:
        pipeline.append({"$match": query})
        
    pipeline.append({
        "$group": {
            "_id": {"route": "$route", "hour": "$hour"},
            "avg_passengers": {"$avg": "$passengers"}
        }
    })
    
    results = list(Record.objects.aggregate(pipeline))
    
    # Process into matrix
    routes = sorted(list(set(r['_id']['route'] for r in results)))
    hours = sorted(list(set(r['_id']['hour'] for r in results)))
    
    z_matrix = []
    for route in routes:
        row = []
        for hour in hours:
            # Find matching result
            match = next((r for r in results if r['_id']['route'] == route and r['_id']['hour'] == hour), None)
            row.append(round(match['avg_passengers'], 2) if match else 0)
        z_matrix.append(row)
        
    return Response({
        'z': z_matrix,
        'x': [f"{h}:00" for h in hours],
        'y': routes
    })

@api_view(['GET'])
def time_distribution(request):
    """Get pie chart for time distribution using MongoDB Aggregation"""
    query = get_filter_query(request)
    
    pipeline = []
    if query:
        pipeline.append({"$match": query})
        
    pipeline.append({
        "$group": {
            "_id": "$time_of_day",
            "total_passengers": {"$sum": "$passengers"}
        }
    })
    
    results = list(Record.objects.aggregate(pipeline))
    
    time_order = ['Morning', 'Afternoon', 'Evening', 'Night']
    labels = []
    values = []
    
    # Sort results by time_order
    res_dict = {r['_id']: r['total_passengers'] for r in results}
    for t in time_order:
        if t in res_dict:
            labels.append(t)
            values.append(res_dict[t])
            
    return Response({
        'labels': labels,
        'values': values
    })
