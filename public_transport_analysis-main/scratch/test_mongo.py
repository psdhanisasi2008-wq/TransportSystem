import os
import django
from pathlib import Path

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.data_preprocessing.models import Record
import mongoengine as me
from django.conf import settings

def test_connection():
    print("Testing MongoDB connection...")
    try:
        # Check counts
        count = Record.objects.count()
        print(f"Record count in MongoDB: {count}")
        
        if count > 0:
            routes = Record.objects.distinct('route')
            print(f"Unique routes: {routes}")
        else:
            print("Database is empty.")
            
    except Exception as e:
        print(f"Error connecting to MongoDB: {e}")

if __name__ == "__main__":
    test_connection()
