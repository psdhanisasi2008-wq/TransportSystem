"""
Models for anomaly detection
"""
import mongoengine as me


class Anomaly(me.Document):
    """Detected anomalies in transport data"""
    route = me.StringField(required=True)
    hour = me.IntField()
    date = me.StringField()
    passengers = me.IntField()
    expected_passengers = me.FloatField()
    deviation_percentage = me.FloatField()
    severity = me.StringField(choices=['low', 'medium', 'high'], default='medium')
    status = me.StringField(choices=['detected', 'acknowledged', 'resolved'], default='detected')
    description = me.StringField()
    detected_at = me.DateTimeField(required=True)
    
    meta = {
        'collection': 'anomalies',
        'indexes': [
            ('route', 'date'),
            'severity',
            '-detected_at',
            'status'
        ]
    }
