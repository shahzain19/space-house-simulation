"""
Research-grade data export for time-series analysis and visualization.
"""

import csv
import os


class DataExporter:
    """Export simulation data to CSV for research analysis."""
    
    def __init__(self, output_dir="simulation_data"):
        self.output_dir = output_dir
        self.time_series_data = []
        
        # Create output directory if it doesn't exist
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
    
    def record_day(self, day, data_dict):
        """Record data for a single day."""
        data_dict['day'] = day
        self.time_series_data.append(data_dict.copy())
    
    def export_time_series(self, filename="time_series.csv"):
        """Export time-series data to CSV."""
        if not self.time_series_data:
            print("No data to export")
            return
        
        filepath = os.path.join(self.output_dir, filename)
        
        # Get all unique keys from all records
        fieldnames = set()
        for record in self.time_series_data:
            fieldnames.update(record.keys())
        fieldnames = sorted(list(fieldnames))
        
        with open(filepath, 'w', newline='') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.time_series_data)
        
        print(f"Exported time-series data to {filepath}")
        return filepath
    
    def export_summary(self, summary_dict, filename="mission_summary.csv"):
        """Export mission summary statistics."""
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['Metric', 'Value'])
            for key, value in summary_dict.items():
                writer.writerow([key, value])
        
        print(f"Exported summary to {filepath}")
        return filepath
    
    def export_hsi_analysis(self, hsi_calculator, filename="hsi_analysis.csv"):
        """Export HSI analysis data."""
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['Day', 'HSI'])
            for day, hsi in enumerate(hsi_calculator.daily_hsi_values):
                writer.writerow([day, hsi])
        
        print(f"Exported HSI analysis to {filepath}")
        return filepath
    
    def clear_data(self):
        """Clear stored data for new simulation."""
        self.time_series_data = []
