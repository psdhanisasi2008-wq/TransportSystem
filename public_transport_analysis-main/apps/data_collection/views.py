"""
Views for data collection app
"""
import os
import csv
from datetime import datetime
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import UploadedFile
from apps.data_preprocessing.models import Record
from apps.data_preprocessing.processing import process_csv_data


@csrf_exempt
@require_http_methods(["POST"])
def upload_csv(request):
    """Handle CSV file upload"""
    if 'file' not in request.FILES:
        return JsonResponse({'error': 'No file provided'}, status=400)
    
    file = request.FILES['file']
    
    # Validate file
    if not file.name.endswith('.csv'):
        return JsonResponse({'error': 'Only CSV files are allowed'}, status=400)
    
    try:
        # Save file
        upload_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'uploads')
        os.makedirs(upload_dir, exist_ok=True)
        
        file_path = os.path.join(upload_dir, file.name)
        with open(file_path, 'wb') as f:
            for chunk in file.chunks():
                f.write(chunk)
        
        # Create upload record
        uploaded_file = UploadedFile(
            filename=file.name,
            file_path=file_path,
            uploaded_at=datetime.now(),
            status='pending'
        )
        uploaded_file.save()
        
        # Process CSV data
        result = process_csv_data(file_path)
        
        uploaded_file.total_records = result['total_records']
        uploaded_file.status = 'processed'
        uploaded_file.save()
        
        return JsonResponse({
            'message': 'File uploaded successfully',
            'file_id': str(uploaded_file.id),
            'total_records': result['total_records'],
            'preview': result.get('preview', [])
        })
    
    except Exception as e:
        uploaded_file.status = 'error'
        uploaded_file.error_message = str(e)
        uploaded_file.save()
        return JsonResponse({'error': str(e)}, status=500)


@api_view(['GET'])
def get_upload_history(request):
    """Get history of uploaded files"""
    uploads = UploadedFile.objects.order_by('-uploaded_at')[:20]
    data = [
        {
            'id': str(u.id),
            'filename': u.filename,
            'uploaded_at': u.uploaded_at.isoformat(),
            'total_records': u.total_records,
            'status': u.status
        }
        for u in uploads
    ]
    return Response(data)
