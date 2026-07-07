"""
Chatbot utilities with rule-based and API-based responses
"""
import os
import re
from datetime import datetime
from apps.data_preprocessing.models import Record
from apps.data_analysis.analysis import analyze_peak_hours, get_busiest_routes
from apps.anomaly_detection.detection import get_anomaly_statistics
from .models import ChatMessage


class TransportChatbot:
    """Rule-based chatbot for transport queries"""
    
    def __init__(self):
        self.responses = {
            'peak_hours': 'Peak hours depend on which route. Generally, morning (8-10 AM) and evening (5-7 PM) are busiest.',
            'busiest_route': 'Let me check the busiest routes for you.',
            'congestion': 'Congestion varies by route and time. Would you like information about a specific route?',
            'passengers': 'I can help with passenger statistics. Which route or time period?',
            'anomaly': 'Anomalies are unusual patterns in passenger numbers.',
            'simulation': 'I can simulate scenarios like capacity increases or demand changes.',
        }
    
    def identify_intent(self, query):
        """Identify what the user is asking about"""
        query_lower = query.lower()
        
        if any(word in query_lower for word in ['peak', 'busy', 'crowded']):
            return 'peak_hours'
        elif any(word in query_lower for word in ['busiest', 'most crowded']):
            return 'busiest_route'
        elif any(word in query_lower for word in ['congestion', 'congested']):
            return 'congestion'
        elif any(word in query_lower for word in ['passenger', 'passenger count']):
            return 'passengers'
        elif any(word in query_lower for word in ['anomaly', 'unusual']):
            return 'anomaly'
        elif any(word in query_lower for word in ['simulate', 'what if']):
            return 'simulation'
        else:
            return 'general'
    
    def generate_response(self, query):
        """Generate response based on query"""
        intent = self.identify_intent(query)
        
        try:
            if intent == 'busiest_route':
                try:
                    routes = get_busiest_routes(5)
                    if routes:
                        route_str = ', '.join([r['route'] for r in routes])
                        return f"The busiest routes are: {route_str}. Would you like details about any specific route?"
                    else:
                        return "I couldn't find any busiest routes. Please upload some data and wait for the analysis to complete."
                except Exception as e:
                    return "I had trouble checking the busiest routes. Make sure data is uploaded and analyzed."
            
            elif intent == 'peak_hours':
                try:
                    # Try to get general peak hours if no route specified
                    analysis = analyze_peak_hours()
                    if 'peak_hour' in analysis:
                        return f"Generally, the peak hour is {analysis['peak_hour']}:00 with {analysis['peak_passengers']} passengers. Morning (8-10 AM) and evening (5-7 PM) are typically busiest."
                    return "Peak hours are typically 8-10 AM and 5-7 PM. Upload data for specific insights."
                except:
                    return "Peak hours are typically 8-10 AM and 5-7 PM. For specific route details, ask me about a particular route."
            
            elif intent == 'anomaly':
                try:
                    stats = get_anomaly_statistics()
                    if stats['total_anomalies'] > 0:
                        return f"I've detected {stats['total_anomalies']} anomalies with {stats['high_severity']} high severity cases. Would you like details?"
                    return "No anomalies have been detected in the current data."
                except:
                    return "I couldn't check for anomalies right now. Please ensure the data analysis is complete."
            
            else:
                return self.responses.get(intent, 
                    "I'm a transport analytics chatbot. I can help with peak hours, busiest routes, congestion analysis, and simulations. What would you like to know?")
        
        except Exception as e:
            return f"I encountered an error: {str(e)}. Please try again."
    
    def save_chat(self, query, response, intent):
        """Save chat message to database"""
        try:
            message = ChatMessage(
                user_query=query,
                bot_response=response,
                intent=intent,
                created_at=datetime.now()
            )
            message.save()
        except Exception as e:
            print(f"Error saving chat: {e}")
    
    def chat(self, query):
        """Main chat method"""
        intent = self.identify_intent(query)
        response = self.generate_response(query)
        self.save_chat(query, response, intent)
        
        return {
            'response': response,
            'intent': intent
        }


def extract_route_from_query(query):
    """Extract route name from query"""
    # Simple regex to find route patterns like "Route 1", "Route A", etc.
    match = re.search(r'[Rr]oute\s+([A-Z0-9]+)', query)
    if match:
        return f"Route {match.group(1)}"
    return None


def extract_number_from_query(query):
    """Extract number from query"""
    match = re.search(r'\d+', query)
    if match:
        return int(match.group())
    return None


def get_chat_history(limit=20):
    """Get recent chat conversation history"""
    messages = ChatMessage.objects.order_by('-created_at')[:limit]
    
    history = [
        {
            'query': m.user_query,
            'response': m.bot_response,
            'intent': m.intent,
            'timestamp': m.created_at.isoformat()
        }
        for m in reversed(messages)
    ]
    
    return history
