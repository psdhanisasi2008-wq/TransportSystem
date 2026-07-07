"""
Models for data analysis
"""
import mongoengine as me


class PeakHourAnalysis(me.Document):
    """Peak hour analysis results"""
    route = me.StringField(required=True)
    city = me.StringField()
    peak_hour = me.IntField(required=True)
    peak_passengers = me.IntField()
    date = me.StringField()
    analyzed_at = me.DateTimeField(required=True)
    
    meta = {
        'collection': 'peak_hour_analysis',
        'indexes': [('route', 'date'), '-analyzed_at']
    }


class RouteAnalysis(me.Document):
    """Route usage analysis"""
    route = me.StringField(required=True, unique=True)
    city = me.StringField()
    total_passengers = me.IntField()
    average_passengers_per_hour = me.FloatField()
    max_passengers = me.IntField()
    min_passengers = me.IntField()
    standard_deviation = me.FloatField()
    analyzed_at = me.DateTimeField(required=True)
    
    meta = {
        'collection': 'route_analysis',
        'indexes': ['route', '-total_passengers']
    }


class TrendAnalysis(me.Document):
    """Time-based trend analysis"""
    route = me.StringField(required=True)
    date = me.StringField()
    hour = me.IntField()
    average_passengers = me.FloatField()
    trend_type = me.StringField(choices=['increasing', 'decreasing', 'stable'])
    analyzed_at = me.DateTimeField(required=True)
    
    meta = {
        'collection': 'trend_analysis',
        'indexes': [('route', 'date', 'hour'), '-analyzed_at']
    }
