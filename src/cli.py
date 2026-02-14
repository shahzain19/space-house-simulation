"""
Command-Line Interface for Space-Home Simulator
Provides flexible parameter configuration and batch simulation capabilities
"""

import argparse
import sys

def create_parser():
    """Create argument parser for simulation configuration"""
    parser = argparse.ArgumentParser(
        description='Space-Home Simulator V4 - Advanced Life Support Simulation',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  # Run default 1000-day mission
  python src/main.py
  
  # Custom mission duration and crew size
  python src/main.py --days 500 --crew 4
  
  # Enable all V4 features
  python src/main.py --individual-crew --multi-crop --visualize
  
  # Mars mission scenario
  python src/main.py --days 900 --crew 6 --plant-area 30 --battery 600
  
  # Quick test run
  python src/main.py --days 100 --no-export
        '''
    )
    
    # Mission parameters
    mission_group = parser.add_argument_group('Mission Parameters')
    mission_group.add_argument('--days', type=int, default=1000,
                              help='Mission duration in days (default: 1000)')
    mission_group.add_argument('--crew', type=int, default=6,
                              help='Crew size (default: 6)')
    
    # System sizing
    system_group = parser.add_argument_group('System Configuration')
    system_group.add_argument('--plant-area', type=float, default=25,
                             help='Plant growing area in m² (default: 25)')
    system_group.add_argument('--battery', type=float, default=500,
                             help='Battery capacity in kWh (default: 500)')
    system_group.add_argument('--o2-tank', type=float, default=5000,
                             help='Oxygen tank capacity in kg (default: 5000)')
    system_group.add_argument('--water-tank', type=float, default=10000,
                             help='Water tank capacity in liters (default: 10000)')
    
    # V4 Features
    features_group = parser.add_argument_group('V4 Features')
    features_group.add_argument('--individual-crew', action='store_true',
                               help='Enable individual crew member tracking')
    features_group.add_argument('--multi-crop', action='store_true',
                               help='Enable multi-crop agricultural system')
    features_group.add_argument('--visualize', action='store_true',
                               help='Generate real-time plots (requires matplotlib)')
    features_group.add_argument('--monte-carlo', type=int, metavar='N',
                               help='Run N Monte Carlo simulations')
    
    # Output options
    output_group = parser.add_argument_group('Output Options')
    output_group.add_argument('--no-export', action='store_true',
                             help='Disable CSV data export')
    output_group.add_argument('--quiet', action='store_true',
                             help='Minimal console output')
    output_group.add_argument('--verbose', action='store_true',
                             help='Detailed console output')
    output_group.add_argument('--output-dir', type=str, default='simulation_data',
                             help='Output directory for data files')
    
    # Scenario presets
    scenario_group = parser.add_argument_group('Mission Scenarios')
    scenario_group.add_argument('--scenario', choices=['default', 'mars-transit', 'mars-surface', 'lunar', 'iss'],
                               help='Load predefined mission scenario')
    
    return parser


def apply_scenario(args):
    """Apply predefined scenario configurations"""
    scenarios = {
        'mars-transit': {
            'days': 180,
            'crew': 6,
            'plant_area': 15,
            'battery': 400,
            'description': '6-month Mars transit mission'
        },
        'mars-surface': {
            'days': 1800,
            'crew': 6,
            'plant_area': 40,
            'battery': 800,
            'o2_tank': 8000,
            'water_tank': 15000,
            'description': '5-year Mars surface habitat'
        },
        'lunar': {
            'days': 365,
            'crew': 4,
            'plant_area': 20,
            'battery': 600,
            'description': '1-year lunar base mission'
        },
        'iss': {
            'days': 180,
            'crew': 7,
            'plant_area': 10,
            'battery': 300,
            'description': 'ISS-like LEO operations'
        }
    }
    
    if args.scenario and args.scenario in scenarios:
        scenario = scenarios[args.scenario]
        for key, value in scenario.items():
            if key != 'description' and hasattr(args, key):
                setattr(args, key, value)
        
        if not args.quiet:
            print(f"\n📋 Loaded scenario: {scenario['description']}")
    
    return args


def validate_args(args):
    """Validate argument values"""
    errors = []
    
    if args.days < 1:
        errors.append("Mission duration must be at least 1 day")
    if args.crew < 1:
        errors.append("Crew size must be at least 1")
    if args.plant_area < 0:
        errors.append("Plant area cannot be negative")
    if args.battery < 0:
        errors.append("Battery capacity cannot be negative")
    
    if errors:
        print("❌ Configuration errors:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        sys.exit(1)
    
    return True


def print_configuration(args):
    """Print simulation configuration"""
    if args.quiet:
        return
    
    print("\n" + "="*70)
    print("SIMULATION CONFIGURATION")
    print("="*70)
    print(f"Mission Duration: {args.days} days")
    print(f"Crew Size: {args.crew} members")
    print(f"Plant Area: {args.plant_area} m²")
    print(f"Battery Capacity: {args.battery} kWh")
    print(f"O₂ Tank: {args.o2_tank} kg")
    print(f"H₂O Tank: {args.water_tank} L")
    
    print(f"\nV4 Features:")
    print(f"  Individual Crew Tracking: {'✓' if args.individual_crew else '✗'}")
    print(f"  Multi-Crop System: {'✓' if args.multi_crop else '✗'}")
    print(f"  Visualization: {'✓' if args.visualize else '✗'}")
    print(f"  Monte Carlo: {args.monte_carlo if args.monte_carlo else '✗'}")
    print("="*70 + "\n")


def get_config_dict(args):
    """Convert args to configuration dictionary"""
    return {
        'DAYS': args.days,
        'CREW_SIZE': args.crew,
        'PLANT_AREA': args.plant_area,
        'BATTERY_CAPACITY': args.battery,
        'O2_TANK_CAPACITY': args.o2_tank,
        'WATER_TANK_CAPACITY': args.water_tank,
        'INDIVIDUAL_CREW': args.individual_crew,
        'MULTI_CROP': args.multi_crop,
        'VISUALIZE': args.visualize,
        'EXPORT_DATA': not args.no_export,
        'QUIET': args.quiet,
        'VERBOSE': args.verbose,
        'OUTPUT_DIR': args.output_dir,
    }


if __name__ == '__main__':
    # Test CLI
    parser = create_parser()
    args = parser.parse_args()
    args = apply_scenario(args)
    validate_args(args)
    print_configuration(args)
    print("\n✓ CLI module working correctly")
