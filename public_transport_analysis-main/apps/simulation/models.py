"""
Models for simulation
"""
import mongoengine as me


class SimulationResult(me.Document):
    """What-if simulation results"""
    route = me.StringField(required=True)
    scenario_name = me.StringField()
    original_passengers = me.IntField()
    simulated_passengers = me.IntField()
    factor = me.FloatField(required=True)
    original_avg = me.FloatField()
    simulated_avg = me.FloatField()
    improvement_percentage = me.FloatField()
    description = me.StringField()
    created_at = me.DateTimeField(required=True)
    
    meta = {
        'collection': 'simulation_results',
        'indexes': [('route', '-created_at'), '-improvement_percentage']
    }
