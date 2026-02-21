# FastSim: Incremental GPU-Accelerated RTL Simulator

FastSim is an incremental compilation system for GPU-accelerated RTL simulation that dramatically reduces recompilation times by only recompiling modified Verilog modules.

## Problem Statement

Traditional RTL simulators require full recompilation when any part of a design changes, leading to 30+ minute compile times even for small modifications. This slows down hardware design iteration significantly.

## Solution

FastSim implements incremental compilation by:
1. Parsing Verilog files and computing hash fingerprints for each module
2. Caching compiled CUDA kernels with hash-based keys
3. Only recompiling modules whose hashes have changed
4. Achieving 5-10× speedup for typical design iterations

## Features

- **Incremental Compilation**: Only recompile changed modules
- **GPU Acceleration**: CUDA-based simulation kernels
- **Hash-based Caching**: Fast change detection using content hashing
- **Performance Monitoring**: Built-in benchmarking and timing

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
# Simulate a design (first run compiles everything)
fastsim simulate design.v

# Modify a module and re-run (only changed modules recompile)
fastsim simulate design.v

# View cache status
fastsim cache status

# Clear cache
fastsim cache clear
```

## Project Structure

```
fastsim/
  └── src/
      ├── parser.py        # Parse Verilog files
      ├── cache.py         # Cache compiled modules
      ├── transpiler.py    # Convert Verilog to CUDA
      ├── simulator.py     # Main simulator engine
      └── utils.py         # Helper functions

benchmarks/
  ├── simple_and.v         # Test circuit 1
  ├── simple_alu.v         # Test circuit 2
  └── counter.v            # Test circuit 3

experiments/
  ├── run_benchmark.py     # Run experiments
  └── plot_results.py      # Generate graphs

main.py                    # Entry point
requirements.txt           # Dependencies
README.md                  # Documentation
```

## Performance Goals

- 5-10× speedup when changing 1 module in a 20-module design
- Sub-second recompilation for single-module changes
- Full compilation time comparable to baseline tools

## License

MIT License

## Contributing

This is a research project. Contributions welcome!

