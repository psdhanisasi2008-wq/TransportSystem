"""
Models for chatbot
"""
import mongoengine as me


class ChatMessage(me.Document):
    """Stores chat messages"""
    user_query = me.StringField(required=True)
    bot_response = me.StringField(required=True)
    intent = me.StringField()  # what the user is asking
    created_at = me.DateTimeField(required=True)
    helpful = me.BooleanField()  # User feedback
    
    meta = {
        'collection': 'chat_messages',
        'indexes': ['-created_at', 'intent']
    }
