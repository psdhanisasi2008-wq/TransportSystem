"""
Views for chatbot
"""
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .chatbot import TransportChatbot, get_chat_history


chatbot = TransportChatbot()


@api_view(['POST'])
def chat(request):
    """Chat endpoint"""
    query = request.data.get('query', '').strip()
    
    if not query:
        return Response({'error': 'Query required'}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        result = chatbot.chat(query)
        return Response(result)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def history(request):
    """Get chat history"""
    limit = request.query_params.get('limit', 20)
    try:
        limit = int(limit)
    except ValueError:
        limit = 20
    
    chat_history = get_chat_history(limit)
    return Response({
        'message_count': len(chat_history),
        'messages': chat_history
    })


@api_view(['POST'])
def feedback(request):
    """Provide feedback on bot response"""
    message_id = request.data.get('message_id')
    helpful = request.data.get('helpful')
    
    try:
        from .models import ChatMessage
        message = ChatMessage.objects(id=message_id).first()
        if message:
            message.helpful = helpful
            message.save()
            return Response({'message': 'Feedback recorded'})
        return Response({'error': 'Message not found'}, status=404)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
