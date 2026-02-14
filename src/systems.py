"""
Advanced subsystem models for closed-loop life support simulation.
"""

import config
import math


class WaterRecoverySystem:
    """Multi-channel water recovery with realistic efficiency modeling."""
    
    def __init__(self):
        self.wastewater_eff = config.WASTEWATER_PURIFICATION_EFF
        self.humidity_eff = config.HUMIDITY_CAPTURE_EFF
        self.transpiration_eff = config.TRANSPIRATION_RECOVERY_EFF
        self.leak_rate = config.WATER_LEAK_RATE
        self.total_leaked = 0
        
    def recover_water(self, crew_water_used, plant_transpiration):
        """Calculate water recovery from multiple channels."""
        # Channel 1: Wastewater purification (urine + hygiene)
        wastewater_recovered = crew_water_used * self.wastewater_eff
        
        # Channel 2: Atmospheric humidity capture (breath + sweat)
        humidity_recovered = crew_water_used * 0.3 * self.humidity_eff
        
        # Channel 3: Plant transpiration recovery
        transpiration_recovered = plant_transpiration * self.transpiration_eff
        
        # Total recovered
        total_recovered = wastewater_recovered + humidity_recovered + transpiration_recovered
        
        # Apply leak losses
        leak_loss = total_recovered * self.leak_rate
        self.total_leaked += leak_loss
        
        return total_recovered - leak_loss
    
    def get_overall_efficiency(self, crew_water_used, plant_transpiration):
        """Calculate overall water recovery efficiency."""
        if crew_water_used == 0:
            return 0
        recovered = self.recover_water(crew_water_used, plant_transpiration)
        return recovered / crew_water_used


class AdaptiveBiosphere:
    """Smart farming system with dynamic scaling and feedback control."""
    
    def __init__(self, max_area):
        self.max_area = max_area
        self.active_area = max_area
        self.growth_rate = 1.0
        self.emergency_mode = False
        
    def adjust_production(self, oxygen_buffer, food_buffer, energy_available):
        """Dynamically scale crop production based on demand and resources."""
        # Emergency overdrive if reserves are critically low
        if oxygen_buffer < 50 or food_buffer < 10000:
            self.emergency_mode = True
            self.active_area = self.max_area
            self.growth_rate = 1.2  # Overdrive
            return
        
        self.emergency_mode = False
        
        # Throttle growth if buffers are excessive (prevent waste)
        if oxygen_buffer > 1000 and food_buffer > 500000:
            self.growth_rate = 0.5  # Reduce to maintenance level
        elif oxygen_buffer > 500 and food_buffer > 200000:
            self.growth_rate = 0.7
        else:
            self.growth_rate = 1.0
        
        # Energy-aware agriculture: reduce if energy is tight
        if energy_available < 10:
            self.growth_rate *= 0.6
        
        # Scale active area based on growth rate
        self.active_area = self.max_area * self.growth_rate
    
    def oxygen_production(self, crew_metabolic_load):
        """Calculate oxygen production tied to metabolic demand."""
        base_production = self.active_area * config.OXYGEN_PRODUCTION_PER_M2
        # Scale to crew metabolic load with some buffer
        target_production = crew_metabolic_load * 1.2
        return min(base_production, target_production)
    
    def food_production(self):
        """Calculate food production from active crop area."""
        return self.active_area * config.FOOD_PRODUCTION_PER_M2
    
    def transpiration(self):
        """Calculate water transpired by plants."""
        return self.active_area * config.PLANT_TRANSPIRATION_RATE
    
    def energy_consumption(self):
        """Calculate energy needed for lighting and climate control."""
        return self.active_area * config.PLANT_ENERGY_PER_M2


class EnergyEconomy:
    """Real energy economy with solar variance and load modeling."""
    
    def __init__(self, battery_capacity):
        self.battery_capacity = battery_capacity
        self.battery_level = battery_capacity * 0.8  # Start at 80%
        self.solar_distance_factor = 1.0  # 1.0 = Earth orbit
        self.day_cycle_position = 0  # 0-1, where 0.5 is peak sun
        
    def solar_generation(self, day):
        """Calculate solar power with distance and day/night variance."""
        # Day/night cycling (simplified sinusoidal)
        self.day_cycle_position = (day % 1) 
        cycle_factor = (math.cos(2 * math.pi * self.day_cycle_position) + 1) / 2
        
        # Base solar with distance factor
        base_solar = config.SOLAR_INPUT * self.solar_distance_factor
        
        # Apply day/night cycle
        return base_solar * cycle_factor
    
    def calculate_loads(self, biosphere, crew_size):
        """Calculate total energy consumption from all systems."""
        life_support_load = config.LIFE_SUPPORT_ENERGY
        lighting_load = biosphere.energy_consumption()
        thermal_load = config.THERMAL_REGULATION_ENERGY
        computing_load = config.COMPUTING_ENERGY
        
        total_load = life_support_load + lighting_load + thermal_load + computing_load
        return total_load
    
    def update(self, day, biosphere, crew_size):
        """Update energy system for the day."""
        generated = self.solar_generation(day)
        consumed = self.calculate_loads(biosphere, crew_size)
        
        net_energy = generated - consumed
        
        # Update battery
        self.battery_level += net_energy
        self.battery_level = max(0, min(self.battery_capacity, self.battery_level))
        
        return net_energy
    
    def is_brownout(self):
        """Check if energy system is in brownout."""
        return self.battery_level < self.battery_capacity * 0.1
    
    def available_surplus(self):
        """Calculate available energy surplus."""
        return max(0, self.battery_level - self.battery_capacity * 0.2)


class AtmosphericSystem:
    """O2/CO2 exchange and atmospheric balance dynamics."""
    
    def __init__(self):
        self.co2_level = 400  # ppm
        self.o2_percentage = 21.0  # percent
        self.scrubber_efficiency = config.CO2_SCRUBBER_EFF
        self.scrubber_age = 0
        self.trace_gas_accumulation = 0
        
    def update(self, crew_o2_consumed, plant_o2_produced, day):
        """Update atmospheric composition."""
        # O2/CO2 exchange
        co2_produced = crew_o2_consumed * 0.8  # Metabolic ratio
        co2_consumed_by_plants = plant_o2_produced * 0.9
        
        # Scrubber removes CO2
        self.scrubber_age = day
        degradation_factor = 1.0 - (self.scrubber_age / 10000) * 0.2  # 20% decay over 10k days
        effective_scrubber_eff = self.scrubber_efficiency * degradation_factor
        
        co2_scrubbed = (co2_produced - co2_consumed_by_plants) * effective_scrubber_eff
        
        # Net CO2 change
        net_co2 = co2_produced - co2_consumed_by_plants - co2_scrubbed
        self.co2_level += net_co2 * 0.1  # Simplified ppm conversion
        
        # O2 balance
        net_o2 = plant_o2_produced - crew_o2_consumed
        self.o2_percentage += net_o2 * 0.001  # Simplified percentage change
        
        # Trace gas accumulation (simplified)
        self.trace_gas_accumulation += 0.01
        
    def is_breathable(self):
        """Check if atmosphere is safe to breathe."""
        return (18.0 <= self.o2_percentage <= 23.5 and 
                self.co2_level < 5000 and 
                self.trace_gas_accumulation < 100)


class StorageSystem:
    """Finite storage with capacity limits and overflow handling."""
    
    def __init__(self):
        self.o2_capacity = config.O2_TANK_CAPACITY
        self.water_capacity = config.WATER_TANK_CAPACITY
        self.food_capacity = config.FOOD_STORAGE_CAPACITY
        
        self.o2_vented = 0
        self.water_vented = 0
        self.food_spoiled = 0
        
    def store_resource(self, current_level, delta, capacity, resource_name):
        """Store resource with overflow handling."""
        new_level = current_level + delta
        
        if new_level > capacity:
            overflow = new_level - capacity
            if resource_name == "oxygen":
                self.o2_vented += overflow
            elif resource_name == "water":
                self.water_vented += overflow
            elif resource_name == "food":
                self.food_spoiled += overflow
            return capacity
        
        return new_level
    
    def check_rationing_needed(self, current_level, capacity):
        """Check if rationing is needed."""
        return current_level < capacity * 0.15


class MaintenanceSystem:
    """System degradation and maintenance cycle modeling."""
    
    def __init__(self):
        self.water_system_health = 1.0
        self.scrubber_health = 1.0
        self.solar_panel_health = 1.0
        
        self.days_since_water_maintenance = 0
        self.days_since_scrubber_maintenance = 0
        self.days_since_solar_maintenance = 0
        
        self.spare_parts_used = 0
        
    def update(self, day):
        """Update component health based on wear."""
        self.days_since_water_maintenance += 1
        self.days_since_scrubber_maintenance += 1
        self.days_since_solar_maintenance += 1
        
        # Degradation rates
        self.water_system_health -= config.WATER_SYSTEM_DEGRADATION_RATE
        self.scrubber_health -= config.SCRUBBER_DEGRADATION_RATE
        self.solar_panel_health -= config.SOLAR_DEGRADATION_RATE
        
        # Clamp to minimum
        self.water_system_health = max(0.5, self.water_system_health)
        self.scrubber_health = max(0.5, self.scrubber_health)
        self.solar_panel_health = max(0.7, self.solar_panel_health)
    
    def perform_maintenance(self, system_name):
        """Perform maintenance on a system."""
        self.spare_parts_used += 1
        
        if system_name == "water":
            self.water_system_health = 1.0
            self.days_since_water_maintenance = 0
        elif system_name == "scrubber":
            self.scrubber_health = 1.0
            self.days_since_scrubber_maintenance = 0
        elif system_name == "solar":
            self.solar_panel_health = 1.0
            self.days_since_solar_maintenance = 0
    
    def needs_maintenance(self, system_name):
        """Check if system needs maintenance."""
        if system_name == "water":
            return self.water_system_health < 0.8 or self.days_since_water_maintenance > config.WATER_MAINTENANCE_INTERVAL
        elif system_name == "scrubber":
            return self.scrubber_health < 0.8 or self.days_since_scrubber_maintenance > config.SCRUBBER_MAINTENANCE_INTERVAL
        elif system_name == "solar":
            return self.solar_panel_health < 0.85 or self.days_since_solar_maintenance > config.SOLAR_MAINTENANCE_INTERVAL
        return False
    
    def get_failure_probability(self, system_name):
        """Calculate failure probability if maintenance is skipped."""
        if system_name == "water":
            return max(0, (1.0 - self.water_system_health) * 0.5)
        elif system_name == "scrubber":
            return max(0, (1.0 - self.scrubber_health) * 0.3)
        elif system_name == "solar":
            return max(0, (1.0 - self.solar_panel_health) * 0.2)
        return 0
