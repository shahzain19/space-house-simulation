"""
Research-grade metrics and analytics for habitat sustainability.
"""

import config


class HabitatSustainabilityIndex:
    """Calculate HSI - formal research metric for habitat performance."""
    
    def __init__(self):
        self.daily_hsi_values = []
        
    def calculate_hsi(self, o2_net, food_net, water_net, energy_net):
        """
        Calculate Habitat Sustainability Index.
        
        HSI > 1.0: Regenerative (producing surplus)
        HSI = 1.0: Balanced (perfect equilibrium)
        HSI < 1.0: Consumptive (depleting reserves)
        """
        # Normalize each resource to its daily requirement
        o2_ratio = 1.0 + (o2_net / (config.CREW_SIZE * config.OXYGEN_CONSUMPTION))
        food_ratio = 1.0 + (food_net / (config.CREW_SIZE * config.CALORIE_NEED))
        water_ratio = 1.0 + (water_net / (config.CREW_SIZE * config.WATER_CONSUMPTION))
        energy_ratio = 1.0 + (energy_net / config.BASE_ENERGY_USE) if config.BASE_ENERGY_USE > 0 else 1.0
        
        # Weighted average (oxygen and water are most critical)
        hsi = (o2_ratio * 0.35 + 
               food_ratio * 0.25 + 
               water_ratio * 0.30 + 
               energy_ratio * 0.10)
        
        self.daily_hsi_values.append(hsi)
        return hsi
    
    def get_average_hsi(self):
        """Get average HSI over mission."""
        if not self.daily_hsi_values:
            return 0
        return sum(self.daily_hsi_values) / len(self.daily_hsi_values)
    
    def get_stability_score(self):
        """Calculate stability (lower variance = more stable)."""
        if len(self.daily_hsi_values) < 2:
            return 0
        
        avg = self.get_average_hsi()
        variance = sum((x - avg) ** 2 for x in self.daily_hsi_values) / len(self.daily_hsi_values)
        return 1.0 / (1.0 + variance)  # Higher score = more stable


class MassAndCostModel:
    """Launch cost and mass modeling for mission feasibility."""
    
    def __init__(self, mission_days, crew_size):
        self.mission_days = mission_days
        self.crew_size = crew_size
        self.launch_cost_per_kg = 10000  # USD per kg to LEO (simplified)
        
    def calculate_stored_supplies_mass(self):
        """Calculate mass if using only stored supplies (no recycling)."""
        # Water: 3L/person/day = 3kg
        water_mass = self.crew_size * 3.0 * self.mission_days
        
        # Food: ~0.6 kg/person/day (dehydrated)
        food_mass = self.crew_size * 0.6 * self.mission_days
        
        # Oxygen: 0.84 kg/person/day
        oxygen_mass = self.crew_size * config.OXYGEN_CONSUMPTION * self.mission_days
        
        total_mass = water_mass + food_mass + oxygen_mass
        return total_mass
    
    def calculate_recycling_system_mass(self):
        """Estimate mass of recycling systems + initial supplies."""
        # Recycling hardware (simplified estimates)
        water_recycling_mass = 200  # kg
        air_recycling_mass = 150  # kg
        plant_system_mass = config.PLANT_AREA * 10  # ~10 kg per m²
        
        # Initial supplies (30 days buffer)
        buffer_days = 30
        water_buffer = self.crew_size * 3.0 * buffer_days
        food_buffer = self.crew_size * 0.6 * buffer_days
        oxygen_buffer = self.crew_size * config.OXYGEN_CONSUMPTION * buffer_days
        
        total_mass = (water_recycling_mass + air_recycling_mass + plant_system_mass +
                     water_buffer + food_buffer + oxygen_buffer)
        return total_mass
    
    def calculate_mass_savings(self):
        """Calculate mass saved by using recycling vs stored supplies."""
        stored_mass = self.calculate_stored_supplies_mass()
        recycling_mass = self.calculate_recycling_system_mass()
        return stored_mass - recycling_mass
    
    def calculate_cost_savings(self):
        """Calculate launch cost savings."""
        mass_savings = self.calculate_mass_savings()
        return mass_savings * self.launch_cost_per_kg
    
    def get_summary(self):
        """Get mass and cost summary."""
        return {
            'stored_supplies_mass_kg': self.calculate_stored_supplies_mass(),
            'recycling_system_mass_kg': self.calculate_recycling_system_mass(),
            'mass_savings_kg': self.calculate_mass_savings(),
            'cost_savings_usd': self.calculate_cost_savings(),
            'breakeven_days': self.calculate_recycling_system_mass() / (self.crew_size * 3.6)  # Simplified
        }


class SensitivityAnalyzer:
    """Sensitivity analysis for parameter sweeps."""
    
    def __init__(self):
        self.results = []
    
    def analyze_plant_area_sensitivity(self, areas, run_simulation_func):
        """Analyze how plant area affects mission success."""
        results = []
        for area in areas:
            success, final_buffers = run_simulation_func(plant_area=area)
            results.append({
                'plant_area': area,
                'success': success,
                'final_o2': final_buffers.get('oxygen', 0),
                'final_food': final_buffers.get('food', 0),
                'final_water': final_buffers.get('water', 0)
            })
        return results
    
    def analyze_recycling_efficiency_sensitivity(self, efficiencies, run_simulation_func):
        """Analyze how water recycling efficiency affects sustainability."""
        results = []
        for eff in efficiencies:
            success, final_buffers = run_simulation_func(water_recycling_eff=eff)
            results.append({
                'recycling_efficiency': eff,
                'success': success,
                'final_water': final_buffers.get('water', 0)
            })
        return results
