import config

class EnergySystem:
    """Basic energy interface - advanced features in EnergyEconomy"""
    
    def energy_balance(self):
        """Simplified balance - advanced system handles solar variance and loads."""
        return config.SOLAR_INPUT - (config.LIFE_SUPPORT_ENERGY + 
                                     config.THERMAL_REGULATION_ENERGY + 
                                     config.COMPUTING_ENERGY)
