"""
Utility functions for the transport analytics system
"""
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


def get_time_of_day(hour):
    """Convert hour to time period"""
    if 5 <= hour < 12:
        return 'Morning'
    elif 12 <= hour < 17:
        return 'Afternoon'
    elif 17 <= hour < 21:
        return 'Evening'
    else:
        return 'Night'


def is_weekend(date_str):
    """Check if date is weekend"""
    try:
        date = datetime.strptime(date_str, '%Y-%m-%d')
        return date.weekday() >= 5
    except:
        return False


def get_date_range(days=30):
    """Get date range for last N days"""
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    return start_date.date(), end_date.date()


def format_number(value, decimals=2):
    """Format number for display"""
    if isinstance(value, float):
        return round(value, decimals)
    return value


def calculate_percentage_change(old_value, new_value):
    """Calculate percentage change"""
    if old_value == 0:
        return 0
    return ((new_value - old_value) / old_value) * 100


def get_severity_level(deviation):
    """Get severity level based on standard deviation"""
    if deviation > 3:
        return 'critical'
    elif deviation > 2:
        return 'high'
    elif deviation > 1.5:
        return 'medium'
    else:
        return 'low'


class APIError(Exception):
    """Custom API Error"""
    def __init__(self, message, status_code=400):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)
