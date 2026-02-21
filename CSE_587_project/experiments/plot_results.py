"""
Generate graphs from benchmark results.
"""

import json
import matplotlib.pyplot as plt
from pathlib import Path
from typing import Dict, List


def load_results(results_file: str = "benchmark_results.json") -> List[Dict]:
    """Load benchmark results from JSON file."""
    results_path = Path(__file__).parent / results_file
    if not results_path.exists():
        print(f"Error: Results file not found: {results_path}")
        return []
    
    with open(results_path, 'r') as f:
        return json.load(f)


def plot_compilation_times(results: List[Dict], output_file: str = "compilation_times.png"):
    """Plot compilation times for different scenarios."""
    if not results:
        print("No results to plot")
        return
    
    descriptions = [r['description'] for r in results]
    times = [r['elapsed_time'] for r in results]
    
    plt.figure(figsize=(10, 6))
    bars = plt.bar(descriptions, times, color=['#1f77b4', '#ff7f0e', '#2ca02c'])
    plt.ylabel('Time (seconds)', fontsize=12)
    plt.title('FastSim Compilation Performance', fontsize=14, fontweight='bold')
    plt.xticks(rotation=15, ha='right')
    plt.grid(axis='y', alpha=0.3)
    
    # Add value labels on bars
    for bar, time in zip(bars, times):
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{time:.2f}s',
                ha='center', va='bottom')
    
    plt.tight_layout()
    output_path = Path(__file__).parent / output_file
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Plot saved to {output_path}")
    plt.close()


def plot_speedup(results: List[Dict], output_file: str = "speedup.png"):
    """Plot speedup comparison."""
    if len(results) < 2:
        print("Need at least 2 results to plot speedup")
        return
    
    baseline_time = results[0]['elapsed_time']
    if baseline_time == 0:
        print("Baseline time is zero, cannot calculate speedup")
        return
    
    scenarios = []
    speedups = []
    
    for result in results[1:]:
        if result['elapsed_time'] > 0:
            speedup = baseline_time / result['elapsed_time']
            scenarios.append(result['description'])
            speedups.append(speedup)
    
    if not scenarios:
        print("No valid speedup data to plot")
        return
    
    plt.figure(figsize=(10, 6))
    bars = plt.bar(scenarios, speedups, color=['#ff7f0e', '#2ca02c'])
    plt.ylabel('Speedup (x)', fontsize=12)
    plt.title('FastSim Incremental Compilation Speedup', fontsize=14, fontweight='bold')
    plt.xticks(rotation=15, ha='right')
    plt.axhline(y=1.0, color='r', linestyle='--', alpha=0.5, label='Baseline (1x)')
    plt.legend()
    plt.grid(axis='y', alpha=0.3)
    
    # Add value labels on bars
    for bar, speedup in zip(bars, speedups):
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{speedup:.2f}x',
                ha='center', va='bottom')
    
    plt.tight_layout()
    output_path = Path(__file__).parent / output_file
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Plot saved to {output_path}")
    plt.close()


def main():
    """Generate all plots."""
    results = load_results()
    
    if not results:
        return
    
    print("Generating plots...")
    plot_compilation_times(results)
    plot_speedup(results)
    print("Done!")


if __name__ == "__main__":
    main()

