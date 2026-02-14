import config

class Plants:
    """Basic plant interface - actual control handled by AdaptiveBiosphere in systems.py"""
    
    def __init__(self):
        self.active_area = config.PLANT_AREA
    
    def oxygen_generated(self):
        return self.active_area * config.OXYGEN_PRODUCTION_PER_M2

    def food_generated(self):
        return self.active_area * config.FOOD_PRODUCTION_PER_M2
    
    def transpiration(self):
        """Water transpired by plants."""
        return self.active_area * config.PLANT_TRANSPIRATION_RATE
