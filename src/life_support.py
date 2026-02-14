import config

class LifeSupport:
    """Basic life support interface - advanced features in WaterRecoverySystem"""
    
    def recycle_water(self, used_water):
        """Simple recycling - advanced system handles multi-channel recovery."""
        return used_water * config.WASTEWATER_PURIFICATION_EFF

    def recycle_air_loss(self, oxygen_used):
        return oxygen_used * 0.90  # Simplified air recycling
