"""
Run benchmark experiments for FastSim.
"""

import time
import subprocess
import shutil
from pathlib import Path
import json
from typing import Dict, List
import sys

# Add parent directory to path to import fastsim
sys.path.insert(0, str(Path(__file__).parent.parent))

from fastsim.src import ModuleCache, CudaTranspiler, IncrementalCompiler


class BenchmarkRunner:
    """Runs benchmarks and collects performance metrics."""
    
    def __init__(self, cache_dir: str = ".fastsim_cache"):
        self.cache_dir = Path(cache_dir)
        self.results: List[Dict] = []
    
    def clear_cache(self):
        """Clear the cache before a benchmark run."""
        if self.cache_dir.exists():
            shutil.rmtree(self.cache_dir)
    
    def run_compilation(self, files: List[str], description: str) -> Dict:
        """
        Run compilation and measure time.
        
        Returns:
            Dictionary with timing and statistics
        """
        self.clear_cache()
        
        cache = ModuleCache()
        transpiler = CudaTranspiler()
        compiler = IncrementalCompiler(cache, transpiler)
        
        start_time = time.time()
        try:
            compilation_results = compiler.compile_design(files)
            end_time = time.time()
            elapsed = end_time - start_time
            success = True
        except Exception as e:
            end_time = time.time()
            elapsed = end_time - start_time
            success = False
            error_msg = str(e)
        
        return {
            "description": description,
            "elapsed_time": elapsed,
            "files": files,
            "success": success,
            "error": error_msg if not success else None
        }
    
    def benchmark_incremental(self, benchmark_dir: Path):
        """
        Benchmark incremental compilation scenario.
        
        Scenario: Multi-module design, change 1 module
        """
        print("=" * 60)
        print("Benchmark: Incremental Compilation")
        print("=" * 60)
        
        # Find all Verilog files
        verilog_files = list(benchmark_dir.glob("*.v"))
        
        if len(verilog_files) < 1:
            print(f"Warning: Need at least 1 Verilog file, found {len(verilog_files)}")
            return
        
        file_paths = [str(f) for f in verilog_files]
        
        # Run 1: Full compilation (baseline)
        print("\n1. Full compilation (baseline)...")
        result1 = self.run_compilation(
            file_paths,
            "Full compilation (baseline)"
        )
        self.results.append(result1)
        baseline_time = result1["elapsed_time"]
        print(f"   Time: {baseline_time:.2f}s")
        print(f"   Success: {result1['success']}")
        
        # Run 2: Incremental (no changes - should use cache)
        print("\n2. Incremental compilation (no changes)...")
        result2 = self.run_compilation(
            file_paths,
            "Incremental compilation (no changes)"
        )
        self.results.append(result2)
        incremental_time = result2["elapsed_time"]
        print(f"   Time: {incremental_time:.2f}s")
        print(f"   Success: {result2['success']}")
        
        if baseline_time > 0 and incremental_time > 0:
            speedup = baseline_time / incremental_time
            print(f"   Speedup: {speedup:.2f}x")
        
        # Run 3: Modify one file and recompile
        print("\n3. Incremental compilation (1 module changed)...")
        # Create a modified version of the first file
        first_file = verilog_files[0]
        original_content = first_file.read_text()
        
        # Add a comment to change the file (simulating a real modification)
        modified_content = original_content + "\n// Modified for benchmark\n"
        first_file.write_text(modified_content)
        
        try:
            result3 = self.run_compilation(
                file_paths,
                "Incremental compilation (1 module changed)"
            )
            self.results.append(result3)
            modified_time = result3["elapsed_time"]
            print(f"   Time: {modified_time:.2f}s")
            print(f"   Success: {result3['success']}")
            
            if baseline_time > 0 and modified_time > 0:
                speedup = baseline_time / modified_time
                print(f"   Speedup vs baseline: {speedup:.2f}x")
        finally:
            # Restore original file
            first_file.write_text(original_content)
    
    def save_results(self, output_file: str = "benchmark_results.json"):
        """Save benchmark results to JSON file."""
        output_path = Path(__file__).parent / output_file
        with open(output_path, 'w') as f:
            json.dump(self.results, f, indent=2)
        print(f"\nResults saved to {output_path}")
    
    def print_summary(self):
        """Print summary of benchmark results."""
        print("\n" + "=" * 60)
        print("Benchmark Summary")
        print("=" * 60)
        
        for result in self.results:
            print(f"\n{result['description']}:")
            print(f"  Time: {result['elapsed_time']:.2f}s")
            print(f"  Success: {result['success']}")
            if not result['success']:
                print(f"  Error: {result.get('error', 'Unknown error')}")


def main():
    """Run benchmarks."""
    benchmark_dir = Path(__file__).parent.parent / "benchmarks"
    
    if not benchmark_dir.exists():
        print(f"Error: Benchmark directory not found: {benchmark_dir}")
        return
    
    runner = BenchmarkRunner()
    runner.benchmark_incremental(benchmark_dir)
    runner.print_summary()
    runner.save_results()


if __name__ == "__main__":
    main()

