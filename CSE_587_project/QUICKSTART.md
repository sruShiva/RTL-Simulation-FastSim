# FastSim Quick Start Guide

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Install FastSim in development mode:
```bash
pip install -e .
```

3. Verify CUDA is available (optional, for actual GPU compilation):
```bash
nvcc --version
```

## Basic Usage

### Simulate a Design

```bash
# Simulate a single Verilog file
fastsim simulate tests/designs/adder.v

# Simulate multiple files
fastsim simulate tests/designs/*.v

# Force full recompilation (ignore cache)
fastsim simulate tests/designs/*.v --force
```

### Check What Would Be Compiled

```bash
# Preview compilation plan without actually compiling
fastsim stats tests/designs/*.v
```

### Cache Management

```bash
# View cache status
fastsim cache status

# Clear cache
fastsim cache clear
```

## Running Benchmarks

```bash
# Run benchmark suite
python tests/benchmarks/benchmark.py
```

This will:
1. Run full compilation (baseline)
2. Run incremental compilation with no changes (cache hits)
3. Modify one module and run incremental compilation
4. Report speedup metrics

## Example Workflow

1. **First compilation** (compiles everything):
```bash
fastsim simulate tests/designs/cpu_core.v tests/designs/alu.v tests/designs/adder.v
```

2. **Modify a module** (e.g., edit `adder.v`)

3. **Recompile** (only changed modules compile):
```bash
fastsim simulate tests/designs/cpu_core.v tests/designs/alu.v tests/designs/adder.v
```

You should see output like:
```
Compiling module: adder
Using cached module: multiplier (saved 1.23s)
Compiling module: alu
Using cached module: register_file (saved 0.87s)
Compiling module: cpu_core

Total compilation time: 2.45s
Modules compiled: 3/5
```

## Project Structure

```
fastsim/
  ├── parser/          # Verilog parsing and module extraction
  ├── cache/           # Hash-based caching system
  ├── compiler/        # CUDA kernel generation
  ├── simulator/       # GPU simulation engine
  └── cli/             # Command-line interface

tests/
  ├── designs/         # Test Verilog designs
  ├── benchmarks/     # Performance benchmarks
  └── test_*.py        # Unit tests

docs/
  └── paper/           # Research paper
```

## Running Tests

```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_parser.py

# Run with coverage
pytest --cov=fastsim tests/
```

## Troubleshooting

### "nvcc not found"
- Install CUDA Toolkit from NVIDIA
- Add nvcc to your PATH
- Note: FastSim will still work for parsing/caching, but CUDA compilation will fail

### "Module not found" errors
- Make sure you've installed FastSim: `pip install -e .`
- Check that you're in the project root directory

### Cache issues
- Clear cache: `fastsim cache clear`
- Check cache status: `fastsim cache status`

## Next Steps

1. Read the full [README.md](README.md) for detailed documentation
2. Review the [research paper](docs/paper/fastsim_paper.tex) for technical details
3. Run benchmarks to see performance improvements
4. Try modifying the test designs and observe incremental compilation

