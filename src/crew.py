"""
Enhanced Crew Module with Individual Tracking
Maintains backward compatibility while adding individual crew member modeling
"""

import random
from typing import List, Dict

class CrewMember:
    """Individual crew member with health, fitness, and psychological state"""
    
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
        
        # Physical health
        self.fitness = 100.0  # 0-100 scale
        self.health = 100.0   # 0-100 scale
        self.muscle_mass = 100.0  # Percentage of baseline
        self.bone_density = 100.0  # Percentage of baseline
        
        # Psychological state
        self.morale = 100.0
        self.stress = 0.0
        self.fatigue = 0.0
        
        # Medical
        self.is_injured = False
        self.is_sick = False
        self.days_since_exercise = 0
        
        # Radiation exposure (cumulative)
        self.radiation_dose_msv = 0.0
        
    def daily_update(self, exercise_available: bool, workload: float, 
                     isolation_days: int, resource_stress: float):
        """Update crew member status daily"""
        
        # Exercise effects
        if exercise_available and random.random() < 0.9:  # 90% compliance
            self.days_since_exercise = 0
            self.fitness = min(100, self.fitness + 0.1)
        else:
            self.days_since_exercise += 1
            # Muscle atrophy in microgravity
            self.fitness = max(0, self.fitness - 0.15)
            self.muscle_mass = max(60, self.muscle_mass - 0.05)
            self.bone_density = max(70, self.bone_density - 0.03)
        
        # Workload effects
        self.fatigue = min(100, workload * 10)
        
        # Isolation effects (increases over time)
        isolation_stress = min(50, isolation_days * 0.02)
        
        # Resource stress
        self.stress = min(100, isolation_stress + resource_stress + self.fatigue * 0.3)
        
        # Morale degradation from stress
        if self.stress > 70:
            self.morale = max(0, self.morale - 0.5)
        elif self.stress < 30:
            self.morale = min(100, self.morale + 0.2)
        
        # Health impacts
        if self.fitness < 50:
            self.health = max(0, self.health - 0.1)
        if self.stress > 80:
            self.health = max(0, self.health - 0.05)
        
        # Random illness (low probability)
        if not self.is_sick and random.random() < 0.0005:  # 0.05% per day
            self.is_sick = True
            self.health -= 20
        elif self.is_sick:
            # Recovery
            if random.random() < 0.1:  # 10% recovery chance per day
                self.is_sick = False
                self.health = min(100, self.health + 10)
    
    def get_work_capacity(self) -> float:
        """Return work capacity (0-1) based on health and fatigue"""
        if self.is_injured or self.is_sick:
            return 0.3
        return (self.health / 100) * (1 - self.fatigue / 100) * 0.7 + 0.3
    
    def get_status_dict(self) -> Dict:
        """Return status as dictionary for logging"""
        return {
            'name': self.name,
            'role': self.role,
            'fitness': self.fitness,
            'health': self.health,
            'morale': self.morale,
            'stress': self.stress,
            'muscle_mass': self.muscle_mass,
            'bone_density': self.bone_density,
            'is_sick': self.is_sick,
            'is_injured': self.is_injured,
            'work_capacity': self.get_work_capacity()
        }


class Crew:
    """
    Enhanced crew management with individual tracking
    Maintains backward compatibility with aggregate methods
    """
    
    def __init__(self, size: int = 6, individual_tracking: bool = True):
        self.size = size
        self.individual_tracking = individual_tracking
        
        # Aggregate stress (for backward compatibility)
        self.stress = 0
        
        # Individual crew members
        self.members: List[CrewMember] = []
        
        if individual_tracking:
            # Create individual crew members with roles
            roles = ['Commander', 'Pilot', 'Engineer', 'Scientist', 'Medical', 'Specialist']
            for i in range(size):
                role = roles[i] if i < len(roles) else f'Crew{i+1}'
                name = f"Crew_{i+1}"
                self.members.append(CrewMember(name, role))
        
        # Mission day counter
        self.mission_day = 0
    
    def daily_oxygen_use(self) -> float:
        """Oxygen consumption per day (kg)"""
        # 0.84 kg per person per day (NASA standard)
        return 0.84 * self.size
    
    def daily_water_use(self) -> float:
        """Water consumption per day (liters)"""
        # 3 liters drinking + drinking water for food prep per person
        return 3.0 * self.size
    
    def daily_food_need(self) -> float:
        """Food requirement per day (kcal)"""
        # 2500 kcal per person per day
        return 2500 * self.size
    
    def update_stress(self, oxygen_buffer: float, food_buffer: float, 
                     water_buffer: float, energy_available: float) -> float:
        """
        Update crew stress based on resource availability
        Returns aggregate stress level (0-100)
        """
        self.mission_day += 1
        
        # Calculate resource stress
        resource_stress = 0
        
        # Oxygen stress
        if oxygen_buffer < 0:
            resource_stress += 40
        elif oxygen_buffer < 50:
            resource_stress += 20
        
        # Food stress
        food_days = food_buffer / (self.daily_food_need() + 0.01)
        if food_days < 7:
            resource_stress += 30
        elif food_days < 30:
            resource_stress += 10
        
        # Water stress
        water_days = water_buffer / (self.daily_water_use() + 0.01)
        if water_days < 3:
            resource_stress += 30
        elif water_days < 10:
            resource_stress += 10
        
        # Energy stress
        if energy_available < 50:
            resource_stress += 20
        
        # Update individual crew members
        if self.individual_tracking:
            workload = 1.0  # Normal workload
            exercise_available = energy_available > 100  # Need surplus energy for exercise
            
            for member in self.members:
                member.daily_update(
                    exercise_available=exercise_available,
                    workload=workload,
                    isolation_days=self.mission_day,
                    resource_stress=resource_stress
                )
            
            # Aggregate stress is average of individual stress
            self.stress = sum(m.stress for m in self.members) / len(self.members)
        else:
            # Simple aggregate model (backward compatible)
            self.stress = min(100, resource_stress + self.mission_day * 0.01)
        
        return self.stress
    
    def get_average_health(self) -> float:
        """Get average crew health (0-100)"""
        if not self.individual_tracking or not self.members:
            return 100.0
        return sum(m.health for m in self.members) / len(self.members)
    
    def get_average_fitness(self) -> float:
        """Get average crew fitness (0-100)"""
        if not self.individual_tracking or not self.members:
            return 100.0
        return sum(m.fitness for m in self.members) / len(self.members)
    
    def get_average_morale(self) -> float:
        """Get average crew morale (0-100)"""
        if not self.individual_tracking or not self.members:
            return 100.0
        return sum(m.morale for m in self.members) / len(self.members)
    
    def get_total_work_capacity(self) -> float:
        """Get total crew work capacity (0-1 per person)"""
        if not self.individual_tracking or not self.members:
            return 1.0
        return sum(m.get_work_capacity() for m in self.members) / len(self.members)
    
    def get_crew_status(self) -> List[Dict]:
        """Get detailed status of all crew members"""
        if not self.individual_tracking:
            return []
        return [member.get_status_dict() for member in self.members]
    
    def count_sick(self) -> int:
        """Count number of sick crew members"""
        if not self.individual_tracking:
            return 0
        return sum(1 for m in self.members if m.is_sick)
    
    def count_injured(self) -> int:
        """Count number of injured crew members"""
        if not self.individual_tracking:
            return 0
        return sum(1 for m in self.members if m.is_injured)
