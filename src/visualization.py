"""
Real-time Visualization Module
Generates matplotlib plots for mission monitoring and analysis
"""

try:
    import matplotlib
    matplotlib.use('Agg')  # Non-interactive backend
    import matplotlib.pyplot as plt
    import matplotlib.gridspec as gridspec
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False
    print("[WARN] Matplotlib not available. Visualization disabled.")

import os
from typing import List, Dict


class MissionVisualizer:
    """Creates real-time plots and post-mission analysis visualizations"""
    
    def __init__(self, output_dir: str = "simulation_data"):
        self.output_dir = output_dir
        self.enabled = MATPLOTLIB_AVAILABLE
        
        # Data storage for plotting
        self.days = []
        self.oxygen_buffer = []
        self.food_buffer = []
        self.water_buffer = []
        self.battery_level = []
        self.hsi_values = []
        self.crew_stress = []
        self.crew_health = []
        self.crew_fitness = []
        
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
    
    def record_day(self, day: int, data: Dict):
        """Record daily data for plotting"""
        if not self.enabled:
            return
        
        self.days.append(day)
        self.oxygen_buffer.append(data.get('oxygen_buffer', 0))
        self.food_buffer.append(data.get('food_buffer', 0) / 1000)  # Convert to thousands
        self.water_buffer.append(data.get('water_buffer', 0))
        self.battery_level.append(data.get('battery_level', 0))
        self.hsi_values.append(data.get('hsi', 1.0))
        self.crew_stress.append(data.get('crew_stress', 0))
        self.crew_health.append(data.get('crew_health', 100))
        self.crew_fitness.append(data.get('crew_fitness', 100))
    
    def generate_mission_summary_plot(self, filename: str = "mission_summary.png"):
        """Generate comprehensive mission summary visualization"""
        if not self.enabled or not self.days:
            return
        
        fig = plt.figure(figsize=(16, 10))
        gs = gridspec.GridSpec(3, 2, figure=fig, hspace=0.3, wspace=0.3)
        
        # Resource Buffers
        ax1 = fig.add_subplot(gs[0, 0])
        ax1.plot(self.days, self.oxygen_buffer, 'b-', label='O₂ (kg)', linewidth=2)
        ax1.axhline(y=0, color='r', linestyle='--', alpha=0.5)
        ax1.set_xlabel('Mission Day')
        ax1.set_ylabel('Oxygen Buffer (kg)')
        ax1.set_title('Oxygen Storage', fontweight='bold')
        ax1.grid(True, alpha=0.3)
        ax1.legend()
        
        # Food Buffer
        ax2 = fig.add_subplot(gs[0, 1])
        ax2.plot(self.days, self.food_buffer, 'g-', label='Food (k-kcal)', linewidth=2)
        ax2.axhline(y=0, color='r', linestyle='--', alpha=0.5)
        ax2.set_xlabel('Mission Day')
        ax2.set_ylabel('Food Buffer (1000 kcal)')
        ax2.set_title('Food Storage', fontweight='bold')
        ax2.grid(True, alpha=0.3)
        ax2.legend()
        
        # Water & Energy
        ax3 = fig.add_subplot(gs[1, 0])
        ax3_twin = ax3.twinx()
        l1 = ax3.plot(self.days, self.water_buffer, 'c-', label='Water (L)', linewidth=2)
        l2 = ax3_twin.plot(self.days, self.battery_level, 'orange', label='Battery (kWh)', linewidth=2)
        ax3.set_xlabel('Mission Day')
        ax3.set_ylabel('Water Buffer (L)', color='c')
        ax3_twin.set_ylabel('Battery Level (kWh)', color='orange')
        ax3.set_title('Water & Energy', fontweight='bold')
        ax3.grid(True, alpha=0.3)
        lines = l1 + l2
        labels = [l.get_label() for l in lines]
        ax3.legend(lines, labels, loc='best')
        
        # HSI Over Time
        ax4 = fig.add_subplot(gs[1, 1])
        ax4.plot(self.days, self.hsi_values, 'purple', linewidth=2)
        ax4.axhline(y=1.0, color='k', linestyle='--', alpha=0.5, label='Balanced (HSI=1.0)')
        ax4.fill_between(self.days, 1.0, self.hsi_values, where=[h >= 1.0 for h in self.hsi_values], 
                         color='green', alpha=0.2, label='Regenerative')
        ax4.fill_between(self.days, self.hsi_values, 1.0, where=[h < 1.0 for h in self.hsi_values], 
                         color='red', alpha=0.2, label='Consumptive')
        ax4.set_xlabel('Mission Day')
        ax4.set_ylabel('HSI')
        ax4.set_title('Habitat Sustainability Index', fontweight='bold')
        ax4.grid(True, alpha=0.3)
        ax4.legend()
        
        # Crew Health Metrics
        ax5 = fig.add_subplot(gs[2, :])
        ax5.plot(self.days, self.crew_stress, 'r-', label='Stress', linewidth=2, alpha=0.7)
        ax5.plot(self.days, self.crew_health, 'g-', label='Health', linewidth=2, alpha=0.7)
        ax5.plot(self.days, self.crew_fitness, 'b-', label='Fitness', linewidth=2, alpha=0.7)
        ax5.set_xlabel('Mission Day')
        ax5.set_ylabel('Percentage (%)')
        ax5.set_title('Crew Health Metrics', fontweight='bold')
        ax5.set_ylim(0, 105)
        ax5.grid(True, alpha=0.3)
        ax5.legend(loc='best')
        
        plt.suptitle('Space-Home Simulator V4 - Mission Summary', 
                     fontsize=16, fontweight='bold', y=0.995)
        
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        plt.close()
        
        return filepath
    
    def generate_resource_plot(self, filename: str = "resources.png"):
        """Generate focused resource tracking plot"""
        if not self.enabled or not self.days:
            return
        
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(14, 10))
        
        # Oxygen
        ax1.plot(self.days, self.oxygen_buffer, 'b-', linewidth=2)
        ax1.fill_between(self.days, 0, self.oxygen_buffer, alpha=0.3)
        ax1.axhline(y=0, color='r', linestyle='--')
        ax1.set_title('Oxygen Buffer', fontweight='bold')
        ax1.set_ylabel('kg')
        ax1.grid(True, alpha=0.3)
        
        # Food
        ax2.plot(self.days, self.food_buffer, 'g-', linewidth=2)
        ax2.fill_between(self.days, 0, self.food_buffer, alpha=0.3, color='green')
        ax2.axhline(y=0, color='r', linestyle='--')
        ax2.set_title('Food Buffer', fontweight='bold')
        ax2.set_ylabel('1000 kcal')
        ax2.grid(True, alpha=0.3)
        
        # Water
        ax3.plot(self.days, self.water_buffer, 'c-', linewidth=2)
        ax3.fill_between(self.days, 0, self.water_buffer, alpha=0.3, color='cyan')
        ax3.axhline(y=0, color='r', linestyle='--')
        ax3.set_title('Water Buffer', fontweight='bold')
        ax3.set_xlabel('Mission Day')
        ax3.set_ylabel('Liters')
        ax3.grid(True, alpha=0.3)
        
        # Battery
        ax4.plot(self.days, self.battery_level, 'orange', linewidth=2)
        ax4.fill_between(self.days, 0, self.battery_level, alpha=0.3, color='orange')
        ax4.set_title('Battery Level', fontweight='bold')
        ax4.set_xlabel('Mission Day')
        ax4.set_ylabel('kWh')
        ax4.grid(True, alpha=0.3)
        
        plt.suptitle('Resource Tracking', fontsize=14, fontweight='bold')
        plt.tight_layout()
        
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        plt.close()
        
        return filepath
    
    def generate_all_plots(self):
        """Generate all visualization plots"""
        if not self.enabled:
            return []
        
        plots = []
        
        try:
            plot1 = self.generate_mission_summary_plot()
            if plot1:
                plots.append(plot1)
                print(f"[OK] Generated: {plot1}")
        except Exception as e:
            print(f"[WARN] Could not generate mission summary plot: {e}")
        
        try:
            plot2 = self.generate_resource_plot()
            if plot2:
                plots.append(plot2)
                print(f"[OK] Generated: {plot2}")
        except Exception as e:
            print(f"[WARN] Could not generate resource plot: {e}")
        
        return plots


# Quick test
if __name__ == '__main__':
    viz = MissionVisualizer()
    
    # Generate sample data
    for day in range(100):
        viz.record_day(day, {
            'oxygen_buffer': 100 + day * 0.5,
            'food_buffer': 50000 + day * 100,
            'water_buffer': 100 + day * 0.3,
            'battery_level': 400 + day * 0.1,
            'hsi': 1.5 - day * 0.001,
            'crew_stress': day * 0.2,
            'crew_health': 100 - day * 0.1,
            'crew_fitness': 100 - day * 0.15
        })
    
    plots = viz.generate_all_plots()
    print(f"\n[OK] Visualization module working. Generated {len(plots)} plots.")
