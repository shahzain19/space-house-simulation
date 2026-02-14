import config

class Crew:
    def __init__(self):
        self.stress_level = 0  # 0-100
        
    def daily_oxygen_use(self):
        """Calculate oxygen consumption (metabolic load)."""
        return config.CREW_SIZE * config.OXYGEN_CONSUMPTION

    def daily_water_use(self):
        return config.CREW_SIZE * config.WATER_CONSUMPTION

    def daily_food_need(self):
        return config.CREW_SIZE * config.CALORIE_NEED
    
    def update_stress(self, o2_buffer, food_buffer, water_buffer, energy_available):
        """Update crew stress based on resource availability."""
        stress = 0
        
        # Oxygen stress
        if o2_buffer < 20:
            stress += 30
        elif o2_buffer < 50:
            stress += 10
        
        # Food stress
        if food_buffer < 5000:
            stress += 25
        elif food_buffer < 20000:
            stress += 10
        
        # Water stress
        if water_buffer < 10:
            stress += 35
        elif water_buffer < 50:
            stress += 15
        
        # Energy stress
        if energy_available < 5:
            stress += 20
        
        self.stress_level = min(100, stress)
        return self.stress_level
