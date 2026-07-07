"""
Visualization utilities for chart generation
"""
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from apps.data_preprocessing.models import Record
from apps.data_analysis.models import RouteAnalysis


def generate_line_chart(route, date):
    """Generate line chart for hourly trend"""
    records = Record.objects.filter(route=route, date=date).order_by('hour')
    
    if not records:
        return None
    
    hours = [str(r.hour) + ':00' for r in records]
    passengers = [r.passengers for r in records]
    
    fig = go.Figure(data=go.Scatter(
        x=hours,
        y=passengers,
        mode='lines+markers',
        name='Passengers',
        line=dict(color='#1f77b4', width=2),
        marker=dict(size=8)
    ))
    
    fig.update_layout(
        title=f'Hourly Passenger Trend - {route} ({date})',
        xaxis_title='Hour of Day',
        yaxis_title='Number of Passengers',
        hovermode='x unified',
        template='plotly_white'
    )
    
    return fig.to_html(full_html=False, include_plotlyjs='cdn')


def generate_bar_chart(top_n=10):
    """Generate bar chart for busiest routes"""
    routes = RouteAnalysis.objects.order_by('-total_passengers')[:top_n]
    
    if not routes:
        return None
    
    route_names = [r.route for r in routes]
    total_passengers = [r.total_passengers for r in routes]
    
    fig = go.Figure(data=go.Bar(
        x=route_names,
        y=total_passengers,
        marker=dict(
            color=total_passengers,
            colorscale='Viridis',
            showscale=True
        ),
        text=total_passengers,
        textposition='auto'
    ))
    
    fig.update_layout(
        title=f'Top {top_n} Busiest Routes',
        xaxis_title='Route',
        yaxis_title='Total Passengers',
        hovermode='x unified',
        template='plotly_white'
    )
    
    return fig.to_html(full_html=False, include_plotlyjs='cdn')


def generate_heatmap(date):
    """Generate heatmap for route-hour congestion"""
    records = Record.objects.filter(date=date)
    
    if not records:
        return None
    
    # Build matrix of route vs hour
    routes = set(r.route for r in records)
    hours = list(range(24))
    
    data_matrix = {}
    for route in routes:
        data_matrix[route] = {}
        for hour in hours:
            hour_records = [r.passengers for r in records if r.route == route and r.hour == hour]
            data_matrix[route][hour] = sum(hour_records) / len(hour_records) if hour_records else 0
    
    # Create heatmap
    routes_list = sorted(list(routes))
    z_values = [[data_matrix[route].get(hour, 0) for hour in hours] for route in routes_list]
    
    fig = go.Figure(data=go.Heatmap(
        z=z_values,
        x=[f'{h}:00' for h in hours],
        y=routes_list,
        colorscale='YlOrRd',
        colorbar=dict(title='Avg Passengers')
    ))
    
    fig.update_layout(
        title=f'Route-Hour Congestion Heatmap ({date})',
        xaxis_title='Hour of Day',
        yaxis_title='Route',
        template='plotly_white'
    )
    
    return fig.to_html(full_html=False, include_plotlyjs='cdn')


def generate_time_distribution_pie():
    """Generate pie chart for time distribution"""
    records = Record.objects.all()
    
    if not records:
        return None
    
    time_periods = {}
    for r in records:
        period = r.time_of_day
        time_periods[period] = time_periods.get(period, 0) + r.passengers
    
    fig = go.Figure(data=go.Pie(
        labels=list(time_periods.keys()),
        values=list(time_periods.values()),
        hole=0
    ))
    
    fig.update_layout(
        title='Passenger Distribution by Time of Day',
        template='plotly_white'
    )
    
    return fig.to_html(full_html=False, include_plotlyjs='cdn')
