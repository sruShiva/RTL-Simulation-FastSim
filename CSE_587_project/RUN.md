# How to Run FastSim

## Quick Start

### 1. Install Dependencies

```bash
# Install Python dependencies
pip install -r requirements.txt

# Or if using pip3:
pip3 install -r requirements.txt
```

**Note**: For GPU acceleration, you'll also need:
- NVIDIA GPU with CUDA support
- CUDA Toolkit installed
- `nvcc` compiler in your PATH

### 2. Install FastSim (Optional but Recommended)

```bash
# Install in development mode
pip install -e .

# This makes the 'fastsim' command available globally
```

### 3. Run FastSim

#### Option A: Using the installed command (if you ran `pip install -e .`)

```bash
# Simulate a Verilog design
fastsim simulate benchmarks/simple_and.v

# Simulate multiple files
fastsim simulate benchmarks/*.v

# View compilation statistics
fastsim stats benchmarks/*.v

# Check cache status
fastsim cache status

# Clear cache
fastsim cache clear
```

#### Option B: Running directly with Python

```bash
# Simulate a design
python main.py simulate benchmarks/simple_and.v

# Or with python3:
python3 main.py simulate benchmarks/simple_and.v

# View stats
python main.py stats benchmarks/*.v

# Cache management
python main.py cache status
python main.py cache clear
```

## Example Workflow

### First Run (Full Compilation)

```bash
# This will compile all modules
python main.py simulate benchmarks/simple_alu.v
```

Output will show:
```
Compiling design from 1 file(s)...
Compiling module: simple_adder
Compiling module: simple_multiplier
Compiling module: simple_alu

Total compilation time: X.XXs
Modules compiled: 3/3
```

### Second Run (Incremental - No Changes)

```bash
# Run again without modifying files
python main.py simulate benchmarks/simple_alu.v
```

Output will show:
```
Compiling design from 1 file(s)...
Using cached module: simple_adder (saved X.XXs)
Using cached module: simple_multiplier (saved X.XXs)
Using cached module: simple_alu (saved X.XXs)

Total compilation time: 0.00s
Modules compiled: 0/3
```

### After Modifying a Module

1. Edit a Verilog file (e.g., `benchmarks/simple_alu.v`)
2. Run again:

```bash
python main.py simulate benchmarks/simple_alu.v
```

Only changed modules and their dependencies will recompile!

## Running Benchmarks

```bash
# Run benchmark experiments
python3 experiments/run_benchmark.py

# Generate plots from results
python experiments/plot_results.py
```

## Troubleshooting

### "Module not found" errors

Make sure you're in the project root directory:
```bash
cd /Users/sruthishivaramakrishnan/Documents/CSE_587_project
```

### "nvcc not found" warning

This is OK for testing the parser and cache system. GPU compilation will fail, but you can still:
- Parse Verilog files
- Test incremental compilation logic
- View cache statistics

To enable GPU compilation, install CUDA Toolkit from NVIDIA.

### Import errors

If you get import errors, try:
```bash
# Make sure you're in the project root
cd /Users/sruthishivaramakrishnan/Documents/CSE_587_project

# Install dependencies
pip install -r requirements.txt

# Install FastSim
pip install -e .
```

### Python version

FastSim requires Python 3.8 or higher:
```bash
python3 --version  # Should show 3.8+
```

## Available Commands

### `simulate`
Simulate a Verilog design with incremental compilation.

```bash
python main.py simulate <files> [--force] [--cycles N]
```

Options:
- `--force, -f`: Force recompilation of all modules (ignore cache)
- `--cycles, -c N`: Number of simulation cycles (default: 1000)

### `stats`
Show compilation statistics without actually compiling.

```bash
python main.py stats <files>
```

### `cache status`
Show cache status and statistics.

```bash
python main.py cache status
```

### `cache clear`
Clear the entire cache.

```bash
python main.py cache clear
```

## Testing Without CUDA

Even without CUDA/nvcc, you can test:
- Verilog parsing
- Module hash computation
- Cache system
- Incremental compilation logic

The compilation will fail at the CUDA compilation step, but you'll see the incremental compilation working up to that point.

