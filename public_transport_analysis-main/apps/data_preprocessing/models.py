"""
Models for data preprocessing app
"""
import mongoengine as me


class Record(me.Document):
    """Raw transport data records"""
    city = me.StringField(required=True, db_field='city')
    route = me.StringField(required=True, db_field='route')
    passengers = me.IntField(required=True, db_field='passengers')
    date = me.StringField(required=True, db_field='date')
    time = me.StringField(required=True, db_field='time')
    hour = me.IntField(db_field='hour')
    time_of_day = me.StringField(db_field='time_of_day')  # Morning, Afternoon, Evening, Night
    created_at = me.DateTimeField(required=True)
    
    meta = {
        'collection': 'records',
        'indexes': [
            ('route', 'date'),
            ('city', 'hour'),
            'passengers',
            '-created_at'
        ]
    }


class ProcessingLog(me.Document):
    """Tracks data preprocessing operations"""
    operation = me.StringField(required=True)
    status = me.StringField(choices=['success', 'failed', 'pending'], default='pending')
    records_processed = me.IntField(default=0)
    records_cleaned = me.IntField(default=0)
    records_skipped = me.IntField(default=0)
    error_message = me.StringField()
    started_at = me.DateTimeField(required=True)
    completed_at = me.DateTimeField()
    
    meta = {
        'collection': 'processing_logs',
        'indexes': ['-started_at', 'status']
    }
