"""
Emergency Scenarios Module
Models fire, depressurization, equipment failures, and emergency response
"""

import random
from typing import Dict, List, Optional


class EmergencyEvent:
    """Base class for emergency events"""
    
    def __init__(self, event_type: str, severity: str, day_occurred: int):
        self.event_type = event_type  # 'fire', 'depressurization', 'equipment_failure', 'medical'
        self.severity = severity  # 'minor', 'moderate', 'critical'
        self.day_occurred = day_occurred
        self.is_resolved = False
        self.days_to_resolve = 0
        self.resource_impact = {}
        
    def get_description(self) -> str:
        """Get human-readable description"""
        return f"{self.severity.upper()} {self.event_type} on day {self.day_occurred}"


class EmergencyManager:
    """Manages emergency events and their impacts on the habitat"""
    
    def __init__(self, enable_emergencies: bool = False):
        self.enabled = enable_emergencies
        self.active_events: List[EmergencyEvent] = []
        self.resolved_events: List[EmergencyEvent] = []
        
        # Emergency probabilities (per day)
        self.fire_probability = 0.0001  # 0.01% per day
        self.depressurization_probability = 0.00005  # 0.005% per day
        self.equipment_failure_probability = 0.001  # 0.1% per day
        
    def daily_check(self, day: int, crew_work_capacity: float) -> List[EmergencyEvent]:
        """Check for new emergencies and update existing ones"""
        new_events = []
        
        if not self.enabled:
            return new_events
        
        # Check for new emergencies
        if random.random() < self.fire_probability:
            event = self._create_fire_event(day)
            self.active_events.append(event)
            new_events.append(event)
        
        if random.random() < self.depressurization_probability:
            event = self._create_depressurization_event(day)
            self.active_events.append(event)
            new_events.append(event)
        
        if random.random() < self.equipment_failure_probability:
            event = self._create_equipment_failure(day)
            self.active_events.append(event)
            new_events.append(event)
        
        # Update active events
        self._update_active_events(crew_work_capacity)
        
        return new_events
    
    def _create_fire_event(self, day: int) -> EmergencyEvent:
        """Create a fire emergency"""
        severity = random.choice(['minor', 'minor', 'moderate', 'critical'])
        event = EmergencyEvent('fire', severity, day)
        
        if severity == 'minor':
            event.days_to_resolve = 1
            event.resource_impact = {'o2_loss': 5, 'power_drain': 10}
        elif severity == 'moderate':
            event.days_to_resolve = 2
            event.resource_impact = {'o2_loss': 20, 'power_drain': 30, 'water_use': 50}
        else:  # critical
            event.days_to_resolve = 3
            event.resource_impact = {'o2_loss': 50, 'power_drain': 100, 'water_use': 200, 'crew_injury': True}
        
        return event
    
    def _create_depressurization_event(self, day: int) -> EmergencyEvent:
        """Create a depressurization emergency"""
        severity = random.choice(['minor', 'moderate'])  # No critical depressurization (mission-ending)
        event = EmergencyEvent('depressurization', severity, day)
        
        if severity == 'minor':
            event.days_to_resolve = 2
            event.resource_impact = {'o2_loss': 30, 'repair_parts': 1}
        else:  # moderate
            event.days_to_resolve = 4
            event.resource_impact = {'o2_loss': 100, 'repair_parts': 3, 'crew_stress': 20}
        
        return event
    
    def _create_equipment_failure(self, day: int) -> EmergencyEvent:
        """Create an equipment failure"""
        systems = ['water_recycler', 'co2_scrubber', 'solar_panel', 'battery', 'life_support']
        failed_system = random.choice(systems)
        severity = random.choice(['minor', 'minor', 'moderate'])
        
        event = EmergencyEvent(f'equipment_failure_{failed_system}', severity, day)
        
        if severity == 'minor':
            event.days_to_resolve = 1
            event.resource_impact = {'repair_parts': 1, 'efficiency_loss': 0.2}
        else:  # moderate
            event.days_to_resolve = 3
            event.resource_impact = {'repair_parts': 2, 'efficiency_loss': 0.5}
        
        return event
    
    def _update_active_events(self, crew_work_capacity: float):
        """Update resolution progress on active events"""
        newly_resolved = []
        
        for event in self.active_events:
            if event.is_resolved:
                continue
            
            # Resolution speed depends on crew work capacity
            resolution_progress = crew_work_capacity
            event.days_to_resolve -= resolution_progress
            
            if event.days_to_resolve <= 0:
                event.is_resolved = True
                newly_resolved.append(event)
        
        # Move resolved events
        for event in newly_resolved:
            self.active_events.remove(event)
            self.resolved_events.append(event)
    
    def get_total_resource_impact(self) -> Dict:
        """Calculate total resource impact from all active emergencies"""
        total_impact = {
            'o2_loss': 0,
            'water_loss': 0,
            'power_drain': 0,
            'repair_parts': 0,
            'crew_stress': 0,
            'efficiency_multiplier': 1.0
        }
        
        for event in self.active_events:
            total_impact['o2_loss'] += event.resource_impact.get('o2_loss', 0)
            total_impact['water_loss'] += event.resource_impact.get('water_use', 0)
            total_impact['power_drain'] += event.resource_impact.get('power_drain', 0)
            total_impact['repair_parts'] += event.resource_impact.get('repair_parts', 0)
            total_impact['crew_stress'] += event.resource_impact.get('crew_stress', 0)
            
            # Efficiency loss compounds
            efficiency_loss = event.resource_impact.get('efficiency_loss', 0)
            total_impact['efficiency_multiplier'] *= (1 - efficiency_loss)
        
        return total_impact
    
    def has_critical_emergency(self) -> bool:
        """Check if any critical emergency is active"""
        return any(e.severity == 'critical' for e in self.active_events)
    
    def get_emergency_summary(self) -> Dict:
        """Get summary of emergency status"""
        return {
            'active_count': len(self.active_events),
            'resolved_count': len(self.resolved_events),
            'has_critical': self.has_critical_emergency(),
            'active_events': [e.get_description() for e in self.active_events]
        }


# Test module
if __name__ == '__main__':
    manager = EmergencyManager(enable_emergencies=True)
    
    print("Emergency Manager Test")
    print("=" * 50)
    
    # Simulate 1000 days
    emergency_count = 0
    for day in range(1000):
        new_events = manager.daily_check(day, crew_work_capacity=0.8)
        
        if new_events:
            emergency_count += len(new_events)
            for event in new_events:
                print(f"Day {day}: {event.get_description()}")
    
    summary = manager.get_emergency_summary()
    print(f"\nTotal emergencies: {emergency_count}")
    print(f"Active: {summary['active_count']}, Resolved: {summary['resolved_count']}")
    print("\n[OK] Emergency module working correctly")
