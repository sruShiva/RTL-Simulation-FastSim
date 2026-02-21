#!/usr/bin/env python3
"""
Simple test script to demonstrate FastSim incremental compilation.
"""

import subprocess
import time
from pathlib import Path
import sys

def run_command(cmd, description):
    """Run a command and return timing."""
    print(f"\n{'='*60}")
    print(f"Test: {description}")
    print(f"{'='*60}")
    print(f"Command: {' '.join(cmd)}")
    
    start = time.time()
    result = subprocess.run(cmd, capture_output=True, text=True)
    elapsed = time.time() - start
    
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    
    return elapsed, result.returncode == 0

def main():
    """Run FastSim tests."""
    print("FastSim Testing Suite")
    print("="*60)
    
    base_dir = Path(__file__).parent
    python_cmd = sys.executable
    
    results = []
    
    # Test 1: Clear cache
    print("\n[1/6] Clearing cache...")
    run_command([python_cmd, "main.py", "cache", "clear", "--yes"], "Clear cache")
    
    # Test 2: First compilation
    print("\n[2/6] First compilation (baseline)...")
    elapsed1, success1 = run_command(
        [python_cmd, "main.py", "simulate", "benchmarks/simple_and.v"],
        "First compilation - should compile everything"
    )
    results.append(("First compilation", elapsed1, success1))
    
    # Test 3: Second compilation (cache hit)
    print("\n[3/6] Second compilation (should use cache)...")
    elapsed2, success2 = run_command(
        [python_cmd, "main.py", "simulate", "benchmarks/simple_and.v"],
        "Second compilation - should use cache (instant!)"
    )
    results.append(("Second compilation (cache)", elapsed2, success2))
    
    # Test 4: Check stats
    print("\n[4/6] Checking compilation statistics...")
    run_command(
        [python_cmd, "main.py", "stats", "benchmarks/simple_and.v"],
        "Stats - should show 100% cache hit rate"
    )
    
    # Test 5: Modify file and recompile
    print("\n[5/6] Modifying file and recompiling...")
    test_file = base_dir / "benchmarks" / "simple_and.v"
    original_content = test_file.read_text()
    
    try:
        # Add a comment
        test_file.write_text(original_content + "\n// Test modification\n")
        
        elapsed3, success3 = run_command(
            [python_cmd, "main.py", "simulate", "benchmarks/simple_and.v"],
            "After modification - should recompile only changed module"
        )
        results.append(("After modification", elapsed3, success3))
    finally:
        # Restore original
        test_file.write_text(original_content)
    
    # Test 6: Cache status
    print("\n[6/6] Checking cache status...")
    run_command(
        [python_cmd, "main.py", "cache", "status"],
        "Cache status"
    )
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    for name, elapsed, success in results:
        status = "✓ PASS" if success else "✗ FAIL"
        print(f"{status} | {name:30s} | {elapsed:.4f}s")
    
    # Calculate speedup
    if len(results) >= 2 and results[0][1] > 0:
        speedup = results[0][1] / results[1][1] if results[1][1] > 0 else float('inf')
        print(f"\nSpeedup (cache vs first): {speedup:.2f}x")
    
    print("\n" + "="*60)
    print("All tests completed!")
    print("="*60)

if __name__ == "__main__":
    main()





