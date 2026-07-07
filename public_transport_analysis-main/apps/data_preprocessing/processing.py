"""
Data processing utilities for preprocessing app
"""
import csv
import os
from datetime import datetime
from dateutil import parser as date_parser
from .models import Record, ProcessingLog


def process_csv_data(file_path):
    """
    Process and load CSV data into MongoDB
    
    Expected CSV columns: city, route, passengers, date, time
    """
    
    log = ProcessingLog(
        operation='csv_load',
        started_at=datetime.now()
    )
    log.save()
    
    try:
        total_records = 0
        cleaned_records = 0
        skipped_records = 0
        preview = []
        
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            # Header mapping for flexibility
            HEADER_MAP = {
                'city': ['city', 'City', 'location', 'Location'],
                'route': ['route', 'Route', 'route_name', 'Route Name'],
                'passengers': ['passengers', 'Passengers', 'count', 'Count', 'passenger_count'],
                'date': ['date', 'Date', 'entry_date'],
                'time': ['time', 'Time', 'entry_time', 'hour']
            }
            
            # Map headers
            fieldnames = reader.fieldnames
            mapped_headers = {}
            for target, aliases in HEADER_MAP.items():
                for alias in aliases:
                    if alias in fieldnames:
                        mapped_headers[target] = alias
                        break
            
            # Check for missing required headers
            required = ['city', 'route', 'passengers', 'date', 'time']
            missing = [h for h in required if h not in mapped_headers]
            
            if missing:
                log.status = 'failed'
                log.error_message = f"Missing required CSV columns: {', '.join(missing)}"
                log.completed_at = datetime.now()
                log.save()
                return {
                    'total_records': 0,
                    'skipped': 0,
                    'error': f"Missing columns: {', '.join(missing)}"
                }

            for row in reader:
                try:
                    total_records += 1
                    
                    # Clean and transform data using mapped headers
                    try:
                        city = row[mapped_headers['city']].strip()
                        route = row[mapped_headers['route']].strip()
                        passengers = int(row[mapped_headers['passengers']])
                        date_str = row[mapped_headers['date']].strip()
                        time_str = row[mapped_headers['time']].strip()
                        
                        # Extract hour from time
                        try:
                            time_obj = datetime.strptime(time_str, '%H:%M')
                            hour = time_obj.hour
                        except ValueError:
                            hour = 0
                        
                        # Determine time of day
                        if 5 <= hour < 12:
                            time_of_day = 'Morning'
                        elif 12 <= hour < 17:
                            time_of_day = 'Afternoon'
                        elif 17 <= hour < 21:
                            time_of_day = 'Evening'
                        else:
                            time_of_day = 'Night'
                        
                        # Create record
                        record = Record(
                            city=row['city'].strip(),
                            route=row['route'].strip(),
                            passengers=passengers,
                            date=date_str,
                            time=time_str,
                            hour=hour,
                            time_of_day=time_of_day,
                            created_at=datetime.now()
                        )
                        record.save()
                        cleaned_records += 1
                        
                        if len(preview) < 5:
                            preview.append({
                                'city': record.city,
                                'route': record.route,
                                'passengers': record.passengers,
                                'hour': record.hour,
                                'time_of_day': record.time_of_day
                            })
                    
                    except (ValueError, KeyError) as e:
                        skipped_records += 1
                        continue
                
                except Exception as e:
                    skipped_records += 1
                    continue
        
        # Update log
        log.status = 'success'
        log.records_processed = total_records
        log.records_cleaned = cleaned_records
        log.records_skipped = skipped_records
        log.completed_at = datetime.now()
        log.save()
        
        return {
            'total_records': cleaned_records,
            'skipped': skipped_records,
            'preview': preview
        }
    
    except Exception as e:
        log.status = 'failed'
        log.error_message = str(e)
        log.completed_at = datetime.now()
        log.save()
        raise e


def get_data_quality_report():
    """Generate data quality report"""
    total = Record.objects.count()
    records_with_null = Record.objects(passengers__isnull=True).count()
    
    return {
        'total_records': total,
        'records_with_null_passengers': records_with_null,
        'data_quality_percentage': ((total - records_with_null) / total * 100) if total > 0 else 0
    }
