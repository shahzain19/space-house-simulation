# Space-Home Simulator V2+V3

A research-grade closed-loop life support simulation for long-duration space missions. This simulator models advanced regenerative systems including multi-channel water recovery, adaptive biosphere control, realistic energy economics, and atmospheric dynamics for habitat sustainability analysis.

## Features

### Core Systems (V2+V3)

- **Multi-Channel Water Recovery**: Wastewater purification, atmospheric humidity capture, plant transpiration recovery, and leak modeling
- **Adaptive Biosphere**: Smart farming system that dynamically scales crop production based on crew demand, energy availability, and buffer levels
- **Real Energy Economy**: Solar generation variance (distance from sun, day/night cycles), battery storage, system loads, and brownout scenarios
- **Atmospheric Balance**: O₂/CO₂ exchange, scrubber efficiency decay, biological regeneration, trace gas accumulation, and pressure stability
- **Finite Storage**: Resource buffer limits with overflow handling and venting
- **System Degradation**: Component wear modeling with maintenance cycles and failure probability
- **Research Metrics**: Habitat Sustainability Index (HSI), mass/cost analysis, and sensitivity analysis

## Installation

### Requirements

- Python 3.7 or higher
- No external dependencies (uses only Python standard library)

### Setup

1. Clone or download this repository
2. Navigate to the project directory
3. Run the simulation:

```bash
python src/main.py
```

## Usage

### Basic Simulation

Run the default 1000-day mission with 6 crew members:

```bash
python src/main.py
```

### Configuration

Edit `src/config.py` to customize simulation parameters:

```python
# Mission parameters
DAYS = 1000              # Mission duration
CREW_SIZE = 6            # Number of crew members
PLANT_AREA = 25          # Plant growing area (m²)

# System parameters
BATTERY_CAPACITY = 500   # Energy storage (kWh)
O2_TANK_CAPACITY = 5000  # Oxygen storage (kg)
WATER_TANK_CAPACITY = 10000  # Water storage (L)
```

## Output

The simulation generates three CSV files in the `simulation_data/` directory:

1. **mission_time_series.csv**: Daily metrics for the entire mission
   - Resource buffers (oxygen, food, water)
   - Production and consumption rates
   - Energy generation and usage
   - System health metrics
   - HSI scores

2. **mission_summary.csv**: High-level mission statistics
   - Mission success/failure
   - Final resource levels
   - Average HSI and stability score
   - Total water leaked and spare parts used

3. **hsi_analysis.csv**: Habitat Sustainability Index analysis
   - Daily HSI values
   - Component scores (oxygen, food, water, energy)
   - Stability metrics

## Research Applications

This simulator is designed for:

- **Habitat Design**: Evaluate closed-loop life support architectures
- **Mission Planning**: Assess resource requirements for long-duration missions
- **Sensitivity Analysis**: Test system robustness under various conditions
- **Mass/Cost Optimization**: Compare regenerative vs. stored supply strategies
- **Educational Purposes**: Demonstrate cybernetic living system dynamics

## Key Metrics

### Habitat Sustainability Index (HSI)

The HSI measures overall habitat sustainability:

- **HSI > 1.0**: Regenerative (producing surplus)
- **HSI ≈ 1.0**: Balanced (steady-state)
- **HSI < 1.0**: Consumptive (depleting reserves)

### Mass Savings

The simulator calculates mass savings from regenerative systems vs. stored supplies:

```
Mass Savings = Stored Supplies Mass - Recycling System Mass
Cost Savings = Mass Savings × $10,000/kg (launch cost)
```

## System Architecture

```
┌─────────────────────────────────────────────────────┐
│                   Main Simulation                    │
└─────────────────────────────────────────────────────┘
                          │
        ┌─────────────────┼─────────────────┐
        │                 │                 │
        ▼                 ▼                 ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│   Crew       │  │  Biosphere   │  │   Energy     │
│  Metabolic   │◄─┤   Adaptive   │◄─┤   Economy    │
│    Load      │  │   Control    │  │   Solar+Bat  │
└──────────────┘  └──────────────┘  └──────────────┘
        │                 │                 │
        ▼                 ▼                 ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│    Water     │  │ Atmospheric  │  │   Storage    │
│   Recovery   │  │   O2/CO2     │  │  Constraints │
│ Multi-Channel│  │   Balance    │  │   Overflow   │
└──────────────┘  └──────────────┘  └──────────────┘
        │                 │                 │
        └─────────────────┼─────────────────┘
                          ▼
                  ┌──────────────┐
                  │ Maintenance  │
                  │ Degradation  │
                  └──────────────┘
```

## Example Results

Typical 1000-day mission with 6 crew:

- **Mission Success**: ✓
- **Average HSI**: 1.794 (Regenerative)
- **Stability Score**: 0.965
- **Mass Savings**: 25,241 kg
- **Cost Savings**: $252,408,000
- **Breakeven Point**: 65 days

## File Structure

```
space/
├── src/                 # Source code directory
│   ├── main.py          # Main simulation loop
│   ├── config.py        # Configuration parameters
│   ├── crew.py          # Crew metabolic modeling
│   ├── plants.py        # Plant system interface
│   ├── life_support.py  # Life support wrapper
│   ├── energy.py        # Energy system wrapper
│   ├── systems.py       # Advanced subsystems
│   ├── metrics.py       # HSI and analysis tools
│   └── data_export.py   # CSV export functionality
├── simulation_data/     # Output directory
│   ├── mission_time_series.csv
│   ├── mission_summary.csv
│   └── hsi_analysis.csv
├── README.md            # This file
└── LICENSE.md           # License information
```

## Contributing

This is a research simulation tool. Contributions are welcome for:

- Additional life support systems (e.g., waste processing, thermal control)
- Enhanced biological models (e.g., crop variety, disease)
- New analysis metrics
- Visualization tools
- Documentation improvements

## Citation

If you use this simulator in research, please cite:

```
Space-Home Simulator V2+V3
Advanced Closed-Loop Life Support Simulation
https://github.com/yourusername/space-home-simulator
```

## References

- NASA Advanced Life Support Research
- ISS Environmental Control and Life Support System (ECLSS)
- Controlled Ecological Life Support System (CELSS) research
- Mars habitat design studies

## License

See LICENSE.md for details.

## Acknowledgments

This simulator incorporates concepts from:
- NASA's Advanced Life Support Program
- ESA's MELiSSA project
- Academic research on closed ecological systems
- Space station operational data

---

**Version**: 2+3  
**Last Updated**: February 2026  
**Status**: Research-grade simulation tool
