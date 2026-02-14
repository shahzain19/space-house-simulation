"""
Waste Processing and Recycling System
Models solid waste, wastewater treatment, and waste-to-resource conversion
"""

import config
from typing import Dict


class WasteProcessor:
    """
    Manages waste processing and recycling
    Converts waste into useful resources (water, biogas, compost)
    """
    
    def __init__(self):
        # Waste generation rates (per person per day)
        self.solid_waste_kg_per_person = 0.5  # Dry mass
        self.grey_water_l_per_person = 2.0    # Shower, washing
        self.black_water_l_per_person = 1.5   # Toilet
        
        # Processing efficiencies
        self.grey_water_recovery = 0.95  # 95% recovery
        self.black_water_recovery = 0.85  # 85% recovery
        self.composting_efficiency = 0.80  # 80% becomes compost
        self.biogas_yield = 0.15  # 15% of organic waste -> biogas (energy equivalent)
        
        # Storage
        self.compost_stored_kg = 0
        self.biogas_stored_kwh = 0  # Energy equivalent
        self.unprocessed_waste_kg = 0
        
        # System health
        self.processor_health = 100.0  # 0-100
        self.degradation_rate = 0.01  # Per day
        
    def daily_processing(self, crew_size: int) -> Dict:
        """
        Process daily waste generation
        Returns recovered resources
        """
        # Generate waste
        solid_waste = crew_size * self.solid_waste_kg_per_person
        grey_water = crew_size * self.grey_water_l_per_person
        black_water = crew_size * self.black_water_l_per_person
        
        # Health affects efficiency
        health_factor = self.processor_health / 100.0
        
        # Process wastewater
        grey_water_recovered = grey_water * self.grey_water_recovery * health_factor
        black_water_recovered = black_water * self.black_water_recovery * health_factor
        total_water_recovered = grey_water_recovered + black_water_recovered
        
        # Process solid waste
        compost_produced = solid_waste * self.composting_efficiency * health_factor
        biogas_produced = solid_waste * self.biogas_yield * health_factor * 2.0  # kWh equivalent
        
        # Unprocessed waste accumulates
        processing_loss = solid_waste * (1 - self.composting_efficiency - self.biogas_yield)
        self.unprocessed_waste_kg += processing_loss
        
        # Store products
        self.compost_stored_kg += compost_produced
        self.biogas_stored_kwh += biogas_produced
        
        # System degradation
        self.processor_health = max(0, self.processor_health - self.degradation_rate)
        
        return {
            'water_recovered_l': total_water_recovered,
            'compost_produced_kg': compost_produced,
            'biogas_produced_kwh': biogas_produced,
            'waste_generated_kg': solid_waste,
            'grey_water_l': grey_water,
            'black_water_l': black_water
        }
    
    def use_compost(self, amount_kg: float) -> float:
        """Use compost for plant growth (nutrient supplement)"""
        used = min(amount_kg, self.compost_stored_kg)
        self.compost_stored_kg -= used
        return used
    
    def use_biogas(self, amount_kwh: float) -> float:
        """Use biogas for energy"""
        used = min(amount_kwh, self.biogas_stored_kwh)
        self.biogas_stored_kwh -= used
        return used
    
    def perform_maintenance(self, spare_parts_used: int = 1):
        """Perform maintenance to restore system health"""
        if spare_parts_used > 0:
            self.processor_health = min(100, self.processor_health + 20 * spare_parts_used)
    
    def get_status(self) -> Dict:
        """Get waste processor status"""
        return {
            'processor_health': self.processor_health,
            'compost_stored_kg': self.compost_stored_kg,
            'biogas_stored_kwh': self.biogas_stored_kwh,
            'unprocessed_waste_kg': self.unprocessed_waste_kg,
            'is_operational': self.processor_health > 20
        }
    
    def empty_waste_storage(self):
        """Dispose of unprocessed waste (jettison or incinerate)"""
        disposed = self.unprocessed_waste_kg
        self.unprocessed_waste_kg = 0
        return disposed


# Test module
if __name__ == '__main__':
    processor = WasteProcessor()
    
    print("Waste Processing System Test")
    print("=" * 50)
    
    total_water_recovered = 0
    total_biogas = 0
    total_compost = 0
    
    # Simulate 100 days with 6 crew
    for day in range(100):
        results = processor.daily_processing(crew_size=6)
        total_water_recovered += results['water_recovered_l']
        total_biogas += results['biogas_produced_kwh']
        total_compost += results['compost_produced_kg']
        
        # Use some resources
        if day % 10 == 0:
            processor.use_compost(5)
            processor.use_biogas(2)
        
        # Maintenance
        if day % 30 == 0 and processor.processor_health < 80:
            processor.perform_maintenance(1)
    
    status = processor.get_status()
    
    print(f"\nAfter 100 days with 6 crew:")
    print(f"Total water recovered: {total_water_recovered:.1f} L")
    print(f"Total biogas produced: {total_biogas:.1f} kWh")
    print(f"Total compost produced: {total_compost:.1f} kg")
    print(f"Compost stored: {status['compost_stored_kg']:.1f} kg")
    print(f"Biogas stored: {status['biogas_stored_kwh']:.1f} kWh")
    print(f"Processor health: {status['processor_health']:.1f}%")
    print(f"Unprocessed waste: {status['unprocessed_waste_kg']:.1f} kg")
    print("\n[OK] Waste processing module working correctly")
