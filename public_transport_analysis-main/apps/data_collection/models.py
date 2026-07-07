"""
Models for data collection app
"""
import mongoengine as me


class UploadedFile(me.Document):
    """Stores information about uploaded CSV files"""
    filename = me.StringField(required=True)
    file_path = me.StringField(required=True)
    uploaded_at = me.DateTimeField(required=True)
    total_records = me.IntField(default=0)
    status = me.StringField(choices=['pending', 'processed', 'error'], default='pending')
    error_message = me.StringField()
    
    meta = {
        'collection': 'uploaded_files',
        'indexes': ['-uploaded_at', 'status']
    }
