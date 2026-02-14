# Mission Parameters

DAYS = 1000
CREW_SIZE = 6

# Daily human needs (per person)
OXYGEN_CONSUMPTION = 0.84      # kg/day
WATER_CONSUMPTION = 3.0        # liters/day
CALORIE_NEED = 2500            # kcal/day

# Plant system performance
OXYGEN_PRODUCTION_PER_M2 = 1.1   # kg/day
FOOD_PRODUCTION_PER_M2 = 2200    # kcal/day
PLANT_AREA = 25  # square meters of crops
PLANT_TRANSPIRATION_RATE = 0.8  # L/m²/day
PLANT_ENERGY_PER_M2 = 2.0  # kWh/m²/day for lighting

# Water recovery system (multi-channel)
WASTEWATER_PURIFICATION_EFF = 0.93  # Urine + hygiene water
HUMIDITY_CAPTURE_EFF = 0.85  # Breath + sweat condensation
TRANSPIRATION_RECOVERY_EFF = 0.70  # Plant water recovery
WATER_LEAK_RATE = 0.002  # 0.2% daily leak rate

# Atmospheric system
CO2_SCRUBBER_EFF = 0.95
SCRUBBER_DEGRADATION_RATE = 0.00001  # Daily degradation

# Energy system
SOLAR_INPUT = 120  # kWh/day at Earth orbit
BASE_ENERGY_USE = 95  # kWh/day (deprecated - now calculated from loads)
LIFE_SUPPORT_ENERGY = 30  # kWh/day
THERMAL_REGULATION_ENERGY = 25  # kWh/day
COMPUTING_ENERGY = 15  # kWh/day
BATTERY_CAPACITY = 500  # kWh

# Storage capacities
O2_TANK_CAPACITY = 5000  # kg
WATER_TANK_CAPACITY = 10000  # L
FOOD_STORAGE_CAPACITY = 5000000  # kcal

# System degradation and maintenance
WATER_SYSTEM_DEGRADATION_RATE = 0.0001  # Daily
SCRUBBER_DEGRADATION_RATE = 0.00008
SOLAR_DEGRADATION_RATE = 0.00005

WATER_MAINTENANCE_INTERVAL = 180  # days
SCRUBBER_MAINTENANCE_INTERVAL = 120  # days
SOLAR_MAINTENANCE_INTERVAL = 365  # days
