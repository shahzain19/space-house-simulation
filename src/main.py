"""
Space-Home Simulator V2+V3
Advanced closed-loop life support simulation with research-grade modeling
"""

import config
from crew import Crew
from plants import Plants
from life_support import LifeSupport
from energy import EnergySystem
from systems import (WaterRecoverySystem, AdaptiveBiosphere, EnergyEconomy,
                     AtmosphericSystem, StorageSystem, MaintenanceSystem)
from metrics import HabitatSustainabilityIndex, MassAndCostModel
from data_export import DataExporter

# Initialize data export
exporter = DataExporter()

# Print header
print("=" * 70)
print("SPACE-HOME SIMULATOR V2+V3")
print("Advanced Closed-Loop Life Support Simulation")
print("=" * 70)
print(f"\nMission Duration: {config.DAYS} days")
print(f"Crew Size: {config.CREW_SIZE} members")
print(f"Plant Area: {config.PLANT_AREA} m²")

# Initialize all systems
crew = Crew()
plants = Plants()
basic_life_support = LifeSupport()
basic_energy = EnergySystem()

# Advanced systems
water_recovery = WaterRecoverySystem()
biosphere = AdaptiveBiosphere(config.PLANT_AREA)
energy_economy = EnergyEconomy(config.BATTERY_CAPACITY)
atmosphere = AtmosphericSystem()
storage = StorageSystem()
maintenance = MaintenanceSystem()

# Metrics
hsi_calc = HabitatSustainabilityIndex()
mass_model = MassAndCostModel(config.DAYS, config.CREW_SIZE)

# Resource buffers
oxygen_buffer = 100  # Start with some buffer
food_buffer = 50000
water_buffer = 100

print(f"\n--- System Capabilities ---")
print(f"Water Recovery: Multi-channel (wastewater, humidity, transpiration)")
print(f"Biosphere: Adaptive scaling with feedback control")
print(f"Energy: Solar variance + battery storage ({config.BATTERY_CAPACITY} kWh)")
print(f"Atmosphere: O2/CO2 exchange with scrubber degradation")
print(f"Storage: Finite tanks (O2: {config.O2_TANK_CAPACITY} kg, H2O: {config.WATER_TANK_CAPACITY} L)")
print(f"Maintenance: Component degradation modeling")

# Calculate mass savings
mass_summary = mass_model.get_summary()
print(f"\n--- Mass & Cost Analysis ---")
print(f"Stored supplies mass: {mass_summary['stored_supplies_mass_kg']:,.0f} kg")
print(f"Recycling system mass: {mass_summary['recycling_system_mass_kg']:,.0f} kg")
print(f"Mass savings: {mass_summary['mass_savings_kg']:,.0f} kg")
print(f"Cost savings: ${mass_summary['cost_savings_usd']:,.0f}")
print(f"Breakeven point: {mass_summary['breakeven_days']:.0f} days")

print(f"\n{'='*70}")
print("SIMULATION RUNNING...")
print(f"{'='*70}\n")

# Simulation loop
mission_success = True
failure_reason = ""

for day in range(config.DAYS):
    
    # === CREW DEMANDS ===
    oxygen_used = crew.daily_oxygen_use()
    water_used = crew.daily_water_use()
    food_needed = crew.daily_food_need()
    
    # === BIOSPHERE ADAPTATION ===
    # Adaptive biosphere adjusts production based on buffers and energy
    energy_available = energy_economy.available_surplus()
    biosphere.adjust_production(oxygen_buffer, food_buffer, energy_available)
    
    # Production from adaptive biosphere
    oxygen_produced = biosphere.oxygen_production(oxygen_used)
    food_produced = biosphere.food_production()
    plant_transpiration = biosphere.transpiration()
    
    # === WATER RECOVERY (MULTI-CHANNEL) ===
    water_recovered = water_recovery.recover_water(water_used, plant_transpiration)
    
    # === ENERGY ECONOMY ===
    net_energy = energy_economy.update(day, biosphere, config.CREW_SIZE)
    
    # === ATMOSPHERIC DYNAMICS ===
    atmosphere.update(oxygen_used, oxygen_produced, day)
    
    # === MAINTENANCE ===
    maintenance.update(day)
    
    # Auto-maintenance when needed (simplified)
    if maintenance.needs_maintenance("water"):
        maintenance.perform_maintenance("water")
    if maintenance.needs_maintenance("scrubber"):
        maintenance.perform_maintenance("scrubber")
    if maintenance.needs_maintenance("solar"):
        maintenance.perform_maintenance("solar")
    
    # Apply maintenance effects to systems
    water_recovered *= maintenance.water_system_health
    atmosphere.scrubber_efficiency = config.CO2_SCRUBBER_EFF * maintenance.scrubber_health
    energy_economy.solar_distance_factor = maintenance.solar_panel_health
    
    # === RESOURCE BUFFERS ===
    oxygen_delta = oxygen_produced - oxygen_used
    food_delta = food_produced - food_needed
    water_delta = water_recovered - water_used
    
    # Apply storage constraints
    oxygen_buffer = storage.store_resource(oxygen_buffer, oxygen_delta, 
                                          storage.o2_capacity, "oxygen")
    food_buffer = storage.store_resource(food_buffer, food_delta,
                                        storage.food_capacity, "food")
    water_buffer = storage.store_resource(water_buffer, water_delta,
                                         storage.water_capacity, "water")
    
    # === CREW STRESS (FEEDBACK) ===
    crew_stress = crew.update_stress(oxygen_buffer, food_buffer, water_buffer, energy_available)
    
    # === HABITAT SUSTAINABILITY INDEX ===
    daily_hsi = hsi_calc.calculate_hsi(oxygen_delta, food_delta, water_delta, net_energy)
    
    # === DATA RECORDING ===
    exporter.record_day(day, {
        'oxygen_buffer': oxygen_buffer,
        'food_buffer': food_buffer,
        'water_buffer': water_buffer,
        'oxygen_produced': oxygen_produced,
        'oxygen_consumed': oxygen_used,
        'food_produced': food_produced,
        'food_consumed': food_needed,
        'water_recovered': water_recovered,
        'water_consumed': water_used,
        'energy_generated': energy_economy.solar_generation(day),
        'energy_consumed': energy_economy.calculate_loads(biosphere, config.CREW_SIZE),
        'battery_level': energy_economy.battery_level,
        'biosphere_active_area': biosphere.active_area,
        'biosphere_growth_rate': biosphere.growth_rate,
        'crew_stress': crew_stress,
        'hsi': daily_hsi,
        'co2_level': atmosphere.co2_level,
        'o2_percentage': atmosphere.o2_percentage,
        'water_system_health': maintenance.water_system_health,
        'scrubber_health': maintenance.scrubber_health,
        'solar_health': maintenance.solar_panel_health,
        'spare_parts_used': maintenance.spare_parts_used,
        'water_leaked': water_recovery.total_leaked,
        'o2_vented': storage.o2_vented,
        'emergency_mode': biosphere.emergency_mode
    })
    
    # === LOGGING (every 50 days) ===
    if (day + 1) % 50 == 0:
        print(f"Day {day + 1:4d} | O2: {oxygen_buffer:+7.1f} kg | Food: {food_buffer:+9.0f} kcal | "
              f"H2O: {water_buffer:+7.1f} L | HSI: {daily_hsi:.3f} | "
              f"Stress: {crew_stress:2.0f}% | Battery: {energy_economy.battery_level:.0f} kWh")
    
    # === FAILURE CHECKS ===
    
    # Energy brownout
    if energy_economy.is_brownout():
        mission_success = False
        failure_reason = f"ENERGY BROWNOUT (Battery: {energy_economy.battery_level:.1f} kWh)"
        break
    
    # Oxygen collapse
    if oxygen_buffer < -10:
        mission_success = False
        failure_reason = f"OXYGEN COLLAPSE (Buffer: {oxygen_buffer:.1f} kg)"
        break
    
    # Food shortage
    if food_buffer < -20000:
        mission_success = False
        failure_reason = f"FOOD SHORTAGE (Buffer: {food_buffer:.0f} kcal)"
        break
    
    # Water crisis
    if water_buffer < -50:
        mission_success = False
        failure_reason = f"WATER CRISIS (Buffer: {water_buffer:.1f} L)"
        break
    
    # Atmospheric failure
    if not atmosphere.is_breathable():
        mission_success = False
        failure_reason = f"ATMOSPHERIC FAILURE (O2: {atmosphere.o2_percentage:.1f}%, CO2: {atmosphere.co2_level:.0f} ppm)"
        break
    
    # Crew stress critical
    if crew_stress > 90:
        mission_success = False
        failure_reason = f"CREW STRESS CRITICAL ({crew_stress:.0f}%)"
        break

# === MISSION RESULTS ===
print(f"\n{'='*70}")

if mission_success:
    print("*** MISSION SUCCESSFUL ***")
    print(f"{'='*70}")
    print(f"\nClosed-loop habitat sustained {config.CREW_SIZE} crew for {config.DAYS} days!")
else:
    print("*** MISSION FAILED ***")
    print(f"{'='*70}")
    print(f"\nFailure on Day {day}: {failure_reason}")

print(f"\n--- Final Resource Buffers ---")
print(f"Oxygen:  {oxygen_buffer:+.1f} kg")
print(f"Food:    {food_buffer:+.0f} kcal ({food_buffer/config.CALORIE_NEED/config.CREW_SIZE:+.1f} person-days)")
print(f"Water:   {water_buffer:+.1f} L")
print(f"Battery: {energy_economy.battery_level:.1f} kWh ({energy_economy.battery_level/config.BATTERY_CAPACITY*100:.1f}%)")

print(f"\n--- Habitat Sustainability Index ---")
avg_hsi = hsi_calc.get_average_hsi()
stability = hsi_calc.get_stability_score()
print(f"Average HSI: {avg_hsi:.3f}", end="")
if avg_hsi > 1.05:
    print(" (Regenerative)")
elif avg_hsi > 0.95:
    print(" (Balanced)")
else:
    print(" (Consumptive)")
print(f"Stability Score: {stability:.3f} (higher = more stable)")

print(f"\n--- System Performance ---")
print(f"Total water leaked: {water_recovery.total_leaked:.1f} L")
print(f"Total O2 vented: {storage.o2_vented:.1f} kg")
print(f"Total food spoiled: {storage.food_spoiled:.0f} kcal")
print(f"Spare parts used: {maintenance.spare_parts_used}")
print(f"Final system health: Water={maintenance.water_system_health:.2f}, "
      f"Scrubber={maintenance.scrubber_health:.2f}, Solar={maintenance.solar_panel_health:.2f}")

print(f"\n--- Atmospheric Status ---")
print(f"O2: {atmosphere.o2_percentage:.2f}%")
print(f"CO2: {atmosphere.co2_level:.0f} ppm")
print(f"Trace gas accumulation: {atmosphere.trace_gas_accumulation:.1f}")

print(f"\n{'='*70}")

# === EXPORT DATA ===
print(f"\n--- Exporting Research Data ---")
exporter.export_time_series("mission_time_series.csv")
exporter.export_hsi_analysis(hsi_calc, "hsi_analysis.csv")

summary_data = {
    'mission_success': mission_success,
    'mission_days': day + 1 if not mission_success else config.DAYS,
    'final_oxygen_buffer': oxygen_buffer,
    'final_food_buffer': food_buffer,
    'final_water_buffer': water_buffer,
    'average_hsi': avg_hsi,
    'stability_score': stability,
    'total_water_leaked': water_recovery.total_leaked,
    'spare_parts_used': maintenance.spare_parts_used,
    'crew_size': config.CREW_SIZE,
    'plant_area': config.PLANT_AREA,
    'final_crew_stress': crew_stress
}
exporter.export_summary(summary_data, "mission_summary.csv")

print(f"\nAll data exported to ./simulation_data/")
print(f"{'='*70}")
