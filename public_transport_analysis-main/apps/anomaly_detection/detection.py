"""
Anomaly detection utilities
"""
import statistics
from datetime import datetime
from apps.data_preprocessing.models import Record
from apps.data_analysis.models import RouteAnalysis
from .models import Anomaly


def detect_anomalies(route=None, threshold=2.0):
    """
    Detect anomalies using statistical method
    
    Args:
        route: Specific route or None for all routes
        threshold: Standard deviation threshold (default: 2.0 std)
    """
    query = Record.objects.all()
    if route:
        query = query.filter(route=route)
    
    records = list(query)
    
    if not records:
        return {'anomalies': []}
    
    # Calculate mean and std dev
    passengers_list = [r.passengers for r in records]
    mean = statistics.mean(passengers_list)
    std_dev = statistics.stdev(passengers_list) if len(passengers_list) > 1 else 0
    
    anomalies = []
    
    for record in records:
        if record.passengers == 0:
            continue
        
        deviation = abs((record.passengers - mean) / std_dev) if std_dev > 0 else 0
        
        if deviation > threshold:
            # Determine severity
            if deviation > 3:
                severity = 'high'
            elif deviation > 2:
                severity = 'medium'
            else:
                severity = 'low'
            
            # Check if anomaly already exists
            existing = Anomaly.objects.filter(
                route=record.route,
                date=record.date,
                hour=record.hour
            ).first()
            
            if not existing:
                anomaly = Anomaly(
                    route=record.route,
                    hour=record.hour,
                    date=record.date,
                    passengers=record.passengers,
                    expected_passengers=mean,
                    deviation_percentage=((record.passengers - mean) / mean * 100) if mean > 0 else 0,
                    severity=severity,
                    detected_at=datetime.now()
                )
                anomaly.save()
            
            anomalies.append({
                'route': record.route,
                'date': record.date,
                'hour': record.hour,
                'passengers': record.passengers,
                'expected': round(mean, 2),
                'deviation_std': round(deviation, 2),
                'severity': severity
            })
    
    return {
        'total_anomalies': len(anomalies),
        'threshold': threshold,
        'anomalies': anomalies
    }


def get_active_anomalies():
    """Get all active (detected/acknowledged) anomalies"""
    anomalies = Anomaly.objects.filter(status__in=['detected', 'acknowledged']).order_by('-detected_at')[:50]
    
    data = [
        {
            'id': str(a.id),
            'route': a.route,
            'date': a.date,
            'hour': a.hour,
            'passengers': a.passengers,
            'expected': a.expected_passengers,
            'deviation': a.deviation_percentage,
            'severity': a.severity,
            'status': a.status,
            'detected_at': a.detected_at.isoformat()
        }
        for a in anomalies
    ]
    
    return data


def update_anomaly_status(anomaly_id, status):
    """Update anomaly status"""
    try:
        anomaly = Anomaly.objects(id=anomaly_id).first()
        if anomaly:
            anomaly.status = status
            anomaly.save()
            return True
        return False
    except Exception as e:
        print(f"Error updating anomaly: {e}")
        return False


def get_anomaly_statistics():
    """Get overall anomaly statistics"""
    total = Anomaly.objects.count()
    high_severity = Anomaly.objects.filter(severity='high').count()
    unresolved = Anomaly.objects.filter(status__in=['detected', 'acknowledged']).count()
    
    return {
        'total_anomalies': total,
        'high_severity': high_severity,
        'unresolved': unresolved,
        'resolution_rate': round((total - unresolved) / total * 100, 2) if total > 0 else 0
    }
