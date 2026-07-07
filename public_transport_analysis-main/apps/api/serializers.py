"""
Central API endpoints and serializers
"""
from rest_framework import serializers


class DataUploadSerializer(serializers.Serializer):
    """Serializer for file upload"""
    file = serializers.FileField()


class SimulationRequestSerializer(serializers.Serializer):
    """Serializer for simulation requests"""
    route = serializers.CharField(max_length=100)
    factor = serializers.FloatField()
    scenario_type = serializers.ChoiceField(choices=['capacity', 'demand'])
    scenario_name = serializers.CharField(max_length=255, required=False)


class AnomalyDetectionSerializer(serializers.Serializer):
    """Serializer for anomaly detection requests"""
    route = serializers.CharField(max_length=100, required=False)
    threshold = serializers.FloatField(default=2.0)


class ChatQuerySerializer(serializers.Serializer):
    """Serializer for chat queries"""
    query = serializers.CharField(max_length=500)
