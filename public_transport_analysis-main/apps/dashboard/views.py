"""
Views for dashboard
"""
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from apps.data_preprocessing.models import Record
from apps.data_analysis.models import RouteAnalysis, PeakHourAnalysis


@login_required
def index(request):
    """Main dashboard page"""
    return render(request, 'dashboard/index.html')


def signup(request):
    """User signup view"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully! You can now log in.')
            return redirect('login')
        else:
            for error in form.errors.values():
                messages.error(request, error)
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})


def dashboard(request):
    """Dashboard page with filters"""
    return render(request, 'dashboard/index.html')


@api_view(['GET'])
def get_dashboard_stats(request):
    """Get overall statistics for dashboard with filters"""
    route = request.query_params.get('route')
    city = request.query_params.get('city')
    date = request.query_params.get('date')

    query = {}
    if route: query['route'] = route
    if city: query['city'] = city
    if date: query['date'] = date

    total_records = Record.objects(**query).count()
    total_routes = len(Record.objects(**query).distinct('route'))
    total_cities = len(Record.objects(**query).distinct('city'))
    
    # Get average passengers using aggregation with filtering
    pipeline = []
    if query:
        pipeline.append({"$match": query})
    pipeline.append({"$group": {"_id": None, "avg": {"$avg": "$passengers"}}})
    
    avg_result = list(Record.objects.aggregate(pipeline))
    avg_passengers = avg_result[0]['avg'] if avg_result else 0
    
    return Response({
        'total_records': total_records,
        'total_routes': total_routes,
        'total_cities': total_cities,
        'average_passengers': round(avg_passengers, 2)
    })


@api_view(['GET'])
def get_routes(request):
    """Get list of available routes"""
    routes = sorted(Record.objects.distinct('route'))
    return Response({'routes': routes})


@api_view(['GET'])
def get_cities(request):
    """Get list of available cities"""
    cities = sorted(list(set(r.city for r in Record.objects.all())))
    return Response({'cities': cities})


@api_view(['GET'])
def get_dates(request):
    """Get list of available dates"""
    route = request.query_params.get('route')
    query = Record.objects.all()
    
    if route:
        query = query.filter(route=route)
    
    dates = sorted(list(set(r.date for r in query)))
    return Response({'dates': dates})
