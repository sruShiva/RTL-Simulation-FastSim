# How to Run FastSim - Step by Step Guide

## Prerequisites

1. **Python 3.8 or higher** (you have Python 3.13.7 ✓)
2. **Dependencies installed** (see Installation below)

## Step 1: Install Dependencies

First, install the required Python packages:

```bash
cd /Users/sruthishivaramakrishnan/Documents/CSE_587_project
pip3 install -r requirements.txt
```

This installs:
- `click` - for command-line interface
- `numpy` - for numerical operations
- `pycuda` - for GPU support (optional, will work without it)
- `matplotlib` - for plotting (used in experiments)

**Note**: If you don't have CUDA/nvcc installed, that's OK! FastSim will still work for parsing and caching, just not GPU compilation.

## Step 2: Understanding the Commands

FastSim has three main commands:

### 1. `stats` - Preview what would be compiled (no actual compilation)
```bash
python3 main.py stats <verilog_files>
```
This shows you which modules would be compiled vs cached, without actually compiling.

### 2. `simulate` - Actually compile and simulate
```bash
python3 main.py simulate <verilog_files> [options]
```
This compiles Verilog files and runs simulation.

### 3. `cache` - Manage the cache
```bash
python3 main.py cache status   # View cache
python3 main.py cache clear    # Clear cache
```

## Step 3: Try It Out!

### Example 1: Check What Would Be Compiled

```bash
python3 main.py stats benchmarks/simple_and.v
```

**Expected Output:**
```
Compilation Statistics:
  Total modules: 1
  Modules to compile: 1
  Cached modules: 0
  Cache hit rate: 0.0%

  Modules that will be compiled:
    - simple_and
```

This means FastSim found 1 module (`simple_and`) and it's not cached yet, so it would compile it.

### Example 2: Simulate a Simple Design

```bash
python3 main.py simulate benchmarks/simple_and.v
```

**What happens:**
1. FastSim parses the Verilog file
2. Extracts the `simple_and` module
3. Computes a hash of the module content
4. Checks if it's cached (first time: not cached)
5. Tries to compile to CUDA (will fail without nvcc, but that's OK)
6. Shows compilation results

**Expected Output (without CUDA):**
```
Warning: nvcc (NVIDIA CUDA Compiler) not found...
Compiling design from 1 file(s)...
Compiling module: simple_and
[Error about CUDA compilation - this is expected without nvcc]
```

Even with the CUDA error, you can see:
- ✓ Parsing works
- ✓ Module extraction works
- ✓ Hash computation works
- ✓ Incremental compilation logic works

### Example 3: Check Cache Status

```bash
python3 main.py cache status
```

**Expected Output:**
```
Cache Status:
  Cached modules: 0
  Total size: 0.00 MB
```

After compiling (even if CUDA fails), modules get cached based on their hash.

### Example 4: Simulate Multiple Files

```bash
python3 main.py simulate benchmarks/simple_alu.v
```

The `simple_alu.v` file contains multiple modules:
- `simple_adder`
- `simple_multiplier`  
- `simple_alu` (uses the other two)

FastSim will:
1. Parse all modules
2. Detect dependencies (`simple_alu` depends on the other two)
3. Compile in the right order (dependencies first)

### Example 5: Incremental Compilation Demo

**First run:**
```bash
python3 main.py simulate benchmarks/simple_and.v
```
- Compiles `simple_and` module
- Caches it with its hash

**Second run (no changes):**
```bash
python3 main.py simulate benchmarks/simple_and.v
```
- Finds `simple_and` in cache
- Uses cached version (instant!)
- Shows: "Using cached module: simple_and (saved X.XXs)"

**Modify the file:**
```bash
# Edit benchmarks/simple_and.v and add a comment
echo "// Modified" >> benchmarks/simple_and.v
```

**Third run:**
```bash
python3 main.py simulate benchmarks/simple_and.v
```
- Detects hash changed
- Recompiles only `simple_and`
- Updates cache

## Step 4: Run Experiments

### Run Benchmarks

```bash
python3 experiments/run_benchmark.py
```

This will:
1. Run full compilation (baseline)
2. Run incremental compilation (no changes)
3. Modify one file and run incremental compilation
4. Show speedup metrics
5. Save results to `experiments/benchmark_results.json`

### Generate Plots

After running benchmarks:

```bash
python3 experiments/plot_results.py
```

This creates visualization graphs showing:
- Compilation times comparison
- Speedup metrics

## Common Workflows

### Workflow 1: First Time Using FastSim

```bash
# 1. Check what modules are in your design
python3 main.py stats benchmarks/*.v

# 2. Simulate (first compilation)
python3 main.py simulate benchmarks/simple_alu.v

# 3. Check cache
python3 main.py cache status

# 4. Run again (should use cache)
python3 main.py simulate benchmarks/simple_alu.v
```

### Workflow 2: Iterative Design

```bash
# 1. Edit a Verilog file
# (modify benchmarks/simple_alu.v)

# 2. Check what would compile
python3 main.py stats benchmarks/simple_alu.v

# 3. Compile (only changed modules)
python3 main.py simulate benchmarks/simple_alu.v

# 4. See the speedup!
```

### Workflow 3: Testing Multiple Designs

```bash
# Test simple design
python3 main.py simulate benchmarks/simple_and.v

# Test complex design
python3 main.py simulate benchmarks/simple_alu.v

# Test counter
python3 main.py simulate benchmarks/counter.v

# View all cached modules
python3 main.py cache status
```

## Troubleshooting

### "No module named 'fastsim'"
**Solution:** Make sure you're in the project root directory:
```bash
cd /Users/sruthishivaramakrishnan/Documents/CSE_587_project
```

### "nvcc not found" warning
**This is normal!** FastSim works without CUDA for:
- Parsing Verilog
- Computing hashes
- Testing incremental compilation logic
- Cache management

Only GPU compilation requires CUDA.

### Import errors
**Solution:** Install dependencies:
```bash
pip3 install -r requirements.txt
```

### File not found errors
**Solution:** Use correct paths:
```bash
# Check what files exist
ls benchmarks/

# Use correct file names
python3 main.py stats benchmarks/simple_and.v
```

## Understanding the Output

### Stats Command Output
```
Compilation Statistics:
  Total modules: 3              # Modules found in files
  Modules to compile: 1          # Modules that need compilation
  Cached modules: 2             # Modules already cached
  Cache hit rate: 66.7%         # Percentage using cache
```

### Simulate Command Output
```
Compiling design from 1 file(s)...
Compiling module: adder         # Newly compiled
Using cached module: multiplier  # From cache (fast!)
Using cached module: alu        # From cache (fast!)

Total compilation time: 1.23s   # Only time for new compilations
Modules compiled: 1/3           # 1 compiled, 2 from cache
```

## Next Steps

1. **Try the examples above** - Start with `stats` command
2. **Modify a Verilog file** - See incremental compilation in action
3. **Run benchmarks** - Measure performance improvements
4. **Read the paper** - `docs/paper/fastsim_paper.tex` for technical details

## Quick Reference

```bash
# View help
python3 main.py --help

# Check stats
python3 main.py stats benchmarks/*.v

# Simulate
python3 main.py simulate benchmarks/simple_and.v

# Cache management
python3 main.py cache status
python3 main.py cache clear

# Run experiments
python3 experiments/run_benchmark.py
python3 experiments/plot_results.py
```

