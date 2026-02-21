# FastSim Files Explained

## Core FastSim Source Files

### 1. `fastsim/src/parser.py`
**Purpose**: Parses Verilog files and extracts modules
**What it does**:
- Reads Verilog files
- Finds module declarations (`module name ... endmodule`)
- Extracts module content
- Computes SHA-256 hash for each module
- Identifies module dependencies

**Key Classes**:
- `VerilogParser` - Main parser class
- `ModuleInfo` - Data structure storing module information

**Used by**: `simulator.py` (incremental compiler)

---

### 2. `fastsim/src/cache.py`
**Purpose**: Hash-based caching system for compiled modules
**What it does**:
- Stores compiled CUDA kernels with hash-based keys
- Maintains cache index (JSON file)
- Provides cache lookup (`get`, `put`, `is_cached`)
- Manages cache invalidation and clearing

**Key Classes**:
- `ModuleCache` - Main cache class
- `CacheEntry` - Data structure for cache entries

**Used by**: `simulator.py` (incremental compiler)

**Cache Storage**:
- `.fastsim_cache/cache_index.json` - Index of cached modules
- `.fastsim_cache/kernels/*.ptx` - Compiled kernel files

---

### 3. `fastsim/src/transpiler.py`
**Purpose**: Converts Verilog modules to CUDA kernels
**What it does**:
- Generates CUDA source code from Verilog modules
- Compiles CUDA code to PTX (using `nvcc`)
- Creates placeholder kernels if CUDA unavailable
- Returns compiled kernel paths

**Key Classes**:
- `CudaTranspiler` - Main transpiler class

**Used by**: `simulator.py` (incremental compiler)

---

### 4. `fastsim/src/simulator.py`
**Purpose**: Main incremental compilation engine
**What it does**:
- Orchestrates the entire compilation process
- Determines which modules need recompilation
- Manages dependency tracking
- Coordinates parsing, caching, and compilation
- Provides GPU simulation engine

**Key Classes**:
- `IncrementalCompiler` - Core incremental compilation logic
- `SimulatorEngine` - GPU simulation engine

**Uses**: `parser.py`, `cache.py`, `transpiler.py`

**This is the "brain" of FastSim!**

---

### 5. `fastsim/src/utils.py`
**Purpose**: Helper utility functions
**What it does**:
- Finds Verilog files in directories
- Formats time (seconds → human-readable)
- Formats file sizes (bytes → KB/MB)

**Key Functions**:
- `find_verilog_files()` - Search for .v files
- `format_time()` - Format time strings
- `format_size()` - Format size strings

**Used by**: Various parts of FastSim

---

### 6. `fastsim/src/__init__.py`
**Purpose**: Package initialization
**What it does**:
- Exports main classes and functions
- Makes FastSim importable as a package

**Exports**:
- `VerilogParser`, `ModuleInfo`
- `ModuleCache`, `CacheEntry`
- `CudaTranspiler`
- `IncrementalCompiler`, `SimulatorEngine`
- Utility functions

---

## Entry Point Files

### 7. `main.py`
**Purpose**: Command-line interface (CLI)
**What it does**:
- Provides `fastsim` command interface
- Handles user commands (`simulate`, `stats`, `cache`)
- Coordinates all FastSim components
- Provides user-friendly output

**Commands**:
- `simulate` - Compile and simulate designs
- `stats` - Show compilation statistics
- `cache status` - View cache
- `cache clear` - Clear cache

**Uses**: All FastSim source files

---

## Configuration Files

### 8. `setup.py`
**Purpose**: Python package configuration
**What it does**:
- Defines package metadata
- Lists dependencies
- Sets up command-line entry point

**Used by**: `pip install -e .` (optional installation)

---

### 9. `requirements.txt`
**Purpose**: Python dependencies list
**What it does**:
- Lists required Python packages
- Used for `pip install -r requirements.txt`

**Dependencies**:
- `click` - CLI framework
- `tqdm` - Progress bars
- `matplotlib` - Plotting (for experiments)
- Optional: `pycuda`, `numpy` (for GPU support)

---

## Test/Benchmark Files

### 10. `benchmarks/simple_and.v`
**Purpose**: Test Verilog design #1
**What it does**: Simple AND gate module for testing

### 11. `benchmarks/simple_alu.v`
**Purpose**: Test Verilog design #2
**What it does**: ALU with multiple modules (tests dependencies)

### 12. `benchmarks/counter.v`
**Purpose**: Test Verilog design #3
**What it does**: Counter module for testing

---

## Experiment Files

### 13. `experiments/run_benchmark.py`
**Purpose**: Performance benchmarking script
**What it does**:
- Runs compilation benchmarks
- Measures timing
- Tests incremental compilation scenarios
- Saves results to JSON

**Uses**: FastSim source files

---

### 14. `experiments/plot_results.py`
**Purpose**: Generate performance graphs
**What it does**:
- Reads benchmark results
- Creates visualization plots
- Shows compilation times and speedups

**Uses**: `matplotlib` for plotting

---

## Documentation Files

### 15. `README.md`
**Purpose**: Main project documentation

### 16. `*.md` files
**Purpose**: Various documentation files (HOW_TO_RUN.md, etc.)

---

## Generated/Cache Files

### 17. `.fastsim_cache/cache_index.json`
**Purpose**: Cache index (auto-generated)
**What it does**: Stores mapping of modules → cached kernels

### 18. `.fastsim_cache/kernels/*.ptx`
**Purpose**: Compiled CUDA kernels (auto-generated)
**What it does**: Stores compiled kernel files

---

## File Dependency Graph

```
main.py
  └── Uses: fastsim/src/*
      ├── simulator.py (IncrementalCompiler, SimulatorEngine)
      │   ├── Uses: parser.py (VerilogParser)
      │   ├── Uses: cache.py (ModuleCache)
      │   └── Uses: transpiler.py (CudaTranspiler)
      ├── parser.py (standalone)
      ├── cache.py (standalone)
      ├── transpiler.py (standalone)
      └── utils.py (helper functions)
```

---

## Summary: Essential Files

### Core FastSim (Required):
1. ✅ `fastsim/src/parser.py` - Parsing
2. ✅ `fastsim/src/cache.py` - Caching
3. ✅ `fastsim/src/transpiler.py` - CUDA compilation
4. ✅ `fastsim/src/simulator.py` - Incremental compiler
5. ✅ `fastsim/src/utils.py` - Utilities
6. ✅ `fastsim/src/__init__.py` - Package init
7. ✅ `main.py` - CLI entry point

### Configuration:
8. ✅ `setup.py` - Package config
9. ✅ `requirements.txt` - Dependencies

### Test Files:
10. ✅ `benchmarks/*.v` - Test Verilog designs

### Optional:
11. ⚪ `experiments/*.py` - Benchmarking tools
12. ⚪ `*.md` - Documentation

---

## File Sizes (Approximate)

```
fastsim/src/
  parser.py      ~6 KB    (185 lines)
  cache.py       ~5 KB    (162 lines)
  transpiler.py  ~5 KB    (137 lines)
  simulator.py   ~10 KB   (276 lines)
  utils.py       ~1 KB    (50 lines)
  __init__.py    ~0.5 KB  (20 lines)

main.py          ~4 KB    (142 lines)
```

**Total Core Code**: ~31 KB of Python code

---

## What Files Are Actually Used When Running?

When you run `python3 main.py simulate benchmarks/simple_and.v`:

1. **main.py** - Entry point, parses CLI
2. **fastsim/src/simulator.py** - IncrementalCompiler runs
3. **fastsim/src/parser.py** - Parses Verilog file
4. **fastsim/src/cache.py** - Checks/updates cache
5. **fastsim/src/transpiler.py** - Compiles to CUDA (if needed)
6. **fastsim/src/utils.py** - Helper functions (if needed)

**Cache files** (auto-generated):
- `.fastsim_cache/cache_index.json` - Created/updated
- `.fastsim_cache/kernels/*.ptx` - Created if compiling

---

## Quick Reference

| File | Purpose | Required? |
|------|---------|-----------|
| `parser.py` | Parse Verilog | ✅ Yes |
| `cache.py` | Cache system | ✅ Yes |
| `transpiler.py` | CUDA compilation | ✅ Yes |
| `simulator.py` | Main logic | ✅ Yes |
| `utils.py` | Helpers | ✅ Yes |
| `main.py` | CLI | ✅ Yes |
| `benchmarks/*.v` | Test files | ⚪ Optional |
| `experiments/*.py` | Benchmarks | ⚪ Optional |





