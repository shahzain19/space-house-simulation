"""
Multi-Crop Agricultural System
Supports multiple crop varieties with different yields, growth rates, and resource requirements
"""

import config
from typing import Dict, List

class CropType:
    """Definition of a crop variety"""
    
    def __init__(self, name: str, growth_days: int, yield_kcal_per_m2: float,
                 water_need_l_per_m2: float, light_hours: int, o2_production_kg_per_m2: float):
        self.name = name
        self.growth_days = growth_days
        self.yield_kcal_per_m2 = yield_kcal_per_m2
        self.water_need_l_per_m2 = water_need_l_per_m2
        self.light_hours = light_hours
        self.o2_production_kg_per_m2 = o2_production_kg_per_m2
        self.co2_consumption_kg_per_m2 = o2_production_kg_per_m2 * 1.47  # Stoichiometric ratio


# Crop database with realistic values
CROP_TYPES = {
    'wheat': CropType('Wheat', 90, 2200, 0.5, 16, 0.025),
    'lettuce': CropType('Lettuce', 30, 150, 0.3, 12, 0.015),
    'tomatoes': CropType('Tomatoes', 75, 800, 0.7, 14, 0.020),
    'potatoes': CropType('Potatoes', 120, 3500, 0.6, 14, 0.022),
    'soybeans': CropType('Soybeans', 100, 1800, 0.4, 16, 0.028),
    'sweet_potato': CropType('Sweet Potato', 110, 3200, 0.5, 14, 0.021),
}


class CropBed:
    """Individual crop bed with specific crop type"""
    
    def __init__(self, crop_type: CropType, area_m2: float):
        self.crop_type = crop_type
        self.area_m2 = area_m2
        self.days_growing = 0
        self.health = 100.0  # 0-100
        self.is_diseased = False
        
    def daily_update(self, water_available: bool, light_available: bool):
        """Update crop growth"""
        if water_available and light_available and not self.is_diseased:
            self.days_growing += 1
            self.health = min(100, self.health + 0.5)
        else:
            self.health = max(0, self.health - 2.0)
        
        # Disease chance (very low)
        if not self.is_diseased and self.health < 50:
            import random
            if random.random() < 0.001:  # 0.1% chance when unhealthy
                self.is_diseased = True
                self.health *= 0.5
    
    def is_harvestable(self) -> bool:
        """Check if crop is ready to harvest"""
        return self.days_growing >= self.crop_type.growth_days and self.health > 30
    
    def harvest(self) -> float:
        """Harvest crop and return yield in kcal"""
        if not self.is_harvestable():
            return 0.0
        
        # Yield affected by health
        health_factor = self.health / 100.0
        yield_kcal = self.crop_type.yield_kcal_per_m2 * self.area_m2 * health_factor
        
        # Reset for next cycle
        self.days_growing = 0
        self.health = 80.0  # Start next cycle slightly stressed
        self.is_diseased = False
        
        return yield_kcal
    
    def daily_o2_production(self) -> float:
        """Calculate daily O2 production in kg"""
        if self.health < 20:
            return 0.0
        health_factor = self.health / 100.0
        return self.crop_type.o2_production_kg_per_m2 * self.area_m2 * health_factor
    
    def daily_water_need(self) -> float:
        """Calculate daily water requirement in liters"""
        return self.crop_type.water_need_l_per_m2 * self.area_m2


class MultiCropSystem:
    """
    Manages multiple crop beds with different varieties
    Backward compatible with simple Plants interface
    """
    
    def __init__(self, total_area_m2: float = 25, use_multi_crop: bool = True):
        self.total_area_m2 = total_area_m2
        self.use_multi_crop = use_multi_crop
        self.crop_beds: List[CropBed] = []
        
        if use_multi_crop:
            # Diversified crop allocation (optimized for nutrition and reliability)
            allocations = {
                'potatoes': 0.30,      # 7.5 m² - staple carbs
                'wheat': 0.25,         # 6.25 m² - grains
                'soybeans': 0.20,      # 5 m² - protein
                'sweet_potato': 0.15,  # 3.75 m² - backup carbs
                'tomatoes': 0.07,      # 1.75 m² - vitamins
                'lettuce': 0.03,       # 0.75 m² - fresh greens
            }
            
            for crop_name, fraction in allocations.items():
                area = total_area_m2 * fraction
                self.crop_beds.append(CropBed(CROP_TYPES[crop_name], area))
        
        # For backward compatibility tracking
        self.total_o2_produced_today = 0.0
        self.total_food_harvested_today = 0.0
    
    def daily_update(self, water_available_liters: float, energy_available: bool):
        """Update all crops daily"""
        self.total_o2_produced_today = 0.0
        self.total_food_harvested_today = 0.0
        
        if not self.use_multi_crop:
            # Simple mode for backward compatibility
            if water_available_liters > 10 and energy_available:
                self.total_o2_produced_today = 6.048  # Default from original
                self.total_food_harvested_today = 55000  # Default from original
            return
        
        # Calculate total water needed
        total_water_needed = sum(bed.daily_water_need() for bed in self.crop_beds)
        water_sufficient = water_available_liters >= total_water_needed
        
        # Update each crop bed
        for bed in self.crop_beds:
            bed.daily_update(water_sufficient, energy_available)
            
            # Accumulate O2 production
            self.total_o2_produced_today += bed.daily_o2_production()
            
            # Check for harvest
            if bed.is_harvestable():
                self.total_food_harvested_today += bed.harvest()
    
    def get_o2_production(self) -> float:
        """Get today's O2 production (kg)"""
        return self.total_o2_produced_today
    
    def get_food_production(self) -> float:
        """Get today's food harvest (kcal)"""
        return self.total_food_harvested_today
    
    def get_crop_status(self) -> List[Dict]:
        """Get status of all crop beds"""
        return [{
            'crop': bed.crop_type.name,
            'area_m2': bed.area_m2,
            'days_growing': bed.days_growing,
            'days_to_harvest': max(0, bed.crop_type.growth_days - bed.days_growing),
            'health': bed.health,
            'is_diseased': bed.is_diseased,
            'harvestable': bed.is_harvestable()
        } for bed in self.crop_beds]
    
    def get_total_water_need(self) -> float:
        """Get total daily water requirement"""
        if not self.use_multi_crop:
            return 10.0  # Default
        return sum(bed.daily_water_need() for bed in self.crop_beds)


# Backward compatible Plants class
class Plants:
    """
    Backward compatible wrapper for multi-crop system
    """
    
    def __init__(self, use_multi_crop: bool = False):
        self.multi_crop = MultiCropSystem(config.PLANT_AREA, use_multi_crop)
        self.use_multi_crop = use_multi_crop
    
    def daily_production(self, water_available: float = 100, energy_available: bool = True):
        """Calculate daily production - backward compatible"""
        self.multi_crop.daily_update(water_available, energy_available)
        return {
            'o2_kg': self.multi_crop.get_o2_production(),
            'food_kcal': self.multi_crop.get_food_production()
        }
    
    def get_crop_details(self):
        """Get detailed crop information (new feature)"""
        if not self.use_multi_crop:
            return []
        return self.multi_crop.get_crop_status()
