# FastSim Quick Start Guide

## 🚀 How to Run FastSim in 3 Steps

### Step 1: Install Dependencies (One Time)

```bash
cd /Users/sruthishivaramakrishnan/Documents/CSE_587_project
pip3 install -r requirements.txt
```

### Step 2: Try a Simple Command

```bash
# Check what modules FastSim finds in a Verilog file
python3 main.py stats benchmarks/simple_and.v
```

**What this does:**
- Parses the Verilog file
- Finds all modules
- Shows which ones would be compiled vs cached

### Step 3: Run Simulation

```bash
# Compile and simulate a design
python3 main.py simulate benchmarks/simple_and.v
```

**What this does:**
- Parses Verilog files
- Computes hashes for each module
- Compiles modules to CUDA kernels (or tries to)
- Caches compiled modules

---

## 📋 Common Commands

### View Help
```bash
python3 main.py --help
```

### Check Compilation Plan (No Actual Compilation)
```bash
python3 main.py stats benchmarks/simple_and.v
python3 main.py stats benchmarks/*.v
```

### Simulate Designs
```bash
# Single file
python3 main.py simulate benchmarks/simple_and.v

# Multiple files
python3 main.py simulate benchmarks/simple_alu.v benchmarks/counter.v

# Force recompile everything (ignore cache)
python3 main.py simulate benchmarks/simple_and.v --force
```

### Manage Cache
```bash
# View cache status
python3 main.py cache status

# Clear cache
python3 main.py cache clear
```

---

## 🎯 Example Workflow

### First Time Running

```bash
# 1. Check what's in your design
python3 main.py stats benchmarks/simple_and.v

# Output shows:
#   Total modules: 1
#   Modules to compile: 1
#   Cached modules: 0

# 2. Compile it
python3 main.py simulate benchmarks/simple_and.v

# 3. Check cache (now has 1 module)
python3 main.py cache status
```

### After Making Changes

```bash
# 1. Edit benchmarks/simple_and.v (add a comment or change something)

# 2. Check what would compile
python3 main.py stats benchmarks/simple_and.v

# Output shows:
#   Modules to compile: 1  (because hash changed)

# 3. Compile (only changed module compiles!)
python3 main.py simulate benchmarks/simple_and.v

# Output shows:
#   Compiling module: simple_and
#   (Other modules would use cache)
```

### Running Again Without Changes

```bash
# Run the same command again
python3 main.py simulate benchmarks/simple_and.v

# Output shows:
#   Using cached module: simple_and (saved X.XXs)
#   Total compilation time: 0.00s
#   Modules compiled: 0/1
```

**This is the speedup!** No compilation needed because nothing changed.

---

## 🔬 Run Experiments

### Benchmark Suite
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
```bash
python3 experiments/plot_results.py
```

Creates graphs showing compilation times and speedups.

---

## 📁 Available Test Files

In `benchmarks/` directory:
- `simple_and.v` - Simple AND gate (1 module)
- `simple_alu.v` - ALU with multiple modules (3 modules)
- `counter.v` - Counter module (1 module)

---

## ⚠️ Notes

### Without CUDA/nvcc
If you don't have CUDA installed, you'll see:
```
Warning: nvcc (NVIDIA CUDA Compiler) not found...
```

**This is OK!** FastSim still works for:
- ✅ Parsing Verilog files
- ✅ Computing module hashes
- ✅ Testing incremental compilation logic
- ✅ Cache management

Only GPU kernel compilation requires CUDA.

### Understanding Output

**Stats command:**
- `Total modules` - How many modules found
- `Modules to compile` - How many need compilation
- `Cached modules` - How many are already cached
- `Cache hit rate` - Percentage using cache

**Simulate command:**
- Shows which modules are compiling vs using cache
- Shows total compilation time
- Shows how many modules compiled vs total

---

## 🆘 Troubleshooting

**"No module named 'fastsim'"**
→ Make sure you're in the project root directory

**"File not found"**
→ Check file paths: `ls benchmarks/`

**Import errors**
→ Install dependencies: `pip3 install -r requirements.txt`

---

## 📚 More Information

- Detailed guide: `HOW_TO_RUN.md`
- Full documentation: `README.md`
- Research paper: `docs/paper/fastsim_paper.tex`

