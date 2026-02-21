# Testing FastSim Results

## Quick Test Guide

### Test 1: Basic Incremental Compilation

```bash
# Step 1: First compilation (compiles everything)
python3 main.py simulate benchmarks/simple_and.v

# Step 2: Run again (should use cache - instant!)
python3 main.py simulate benchmarks/simple_and.v

# Expected: "Using cached module: simple_and (saved X.XXs)"
```

### Test 2: Change Detection

```bash
# Step 1: Compile original
python3 main.py simulate benchmarks/simple_and.v

# Step 2: Modify the file
echo "// Modified" >> benchmarks/simple_and.v

# Step 3: Compile again (should detect change)
python3 main.py simulate benchmarks/simple_and.v

# Expected: "Compiling module: simple_and" (recompiles)
```

### Test 3: Multi-Module Design

```bash
# Test with a design that has multiple modules
python3 main.py simulate benchmarks/simple_alu.v

# Check stats
python3 main.py stats benchmarks/simple_alu.v
```

### Test 4: Cache Statistics

```bash
# View what's cached
python3 main.py cache status

# Clear cache and test again
python3 main.py cache clear
python3 main.py simulate benchmarks/simple_and.v
```

---

## Running Benchmark Suite

### Full Benchmark Test

```bash
python3 experiments/run_benchmark.py
```

This will:
1. Run full compilation (baseline)
2. Run incremental compilation (no changes - cache hits)
3. Modify one file and run incremental compilation
4. Show speedup metrics
5. Save results to `experiments/benchmark_results.json`

### Generate Performance Plots

After running benchmarks:

```bash
python3 experiments/plot_results.py
```

Creates visualization graphs showing:
- Compilation times comparison
- Speedup metrics

---

## Manual Testing Scenarios

### Scenario 1: First Run (Full Compilation)

```bash
# Clear cache first
python3 main.py cache clear

# Compile
python3 main.py simulate benchmarks/simple_and.v

# Expected output:
# - "Compiling module: simple_and"
# - "Total compilation time: X.XXs"
# - "Modules compiled: 1/1"
```

### Scenario 2: Second Run (Cache Hit)

```bash
# Run again without changes
python3 main.py simulate benchmarks/simple_and.v

# Expected output:
# - "Using cached module: simple_and (saved X.XXs)"
# - "Total compilation time: 0.00s"
# - "Modules compiled: 0/1"
# - "Cache hit rate: 100%"
```

### Scenario 3: Single Module Change

```bash
# Modify one file
echo "// Test modification" >> benchmarks/simple_and.v

# Compile
python3 main.py simulate benchmarks/simple_and.v

# Expected output:
# - "Compiling module: simple_and" (only changed module)
# - Shows speedup vs full compilation
```

### Scenario 4: Dependency Chain

```bash
# Test with design that has dependencies
python3 main.py simulate benchmarks/simple_alu.v

# Modify a dependency (e.g., adder)
# This should trigger recompilation of dependent modules
```

---

## Checking Results

### View Cache Status

```bash
python3 main.py cache status
```

Shows:
- Number of cached modules
- Cache size
- List of cached modules with hashes

### Check Compilation Stats

```bash
python3 main.py stats benchmarks/*.v
```

Shows:
- Total modules found
- Modules that would be compiled
- Cached modules
- Cache hit rate

---

## Expected Results

### Without CUDA (Current Setup)

**First Run:**
```
Compiling module: simple_and
Warning: nvcc not available. Created placeholder kernel
Total compilation time: 0.00s
Modules compiled: 1/1
```

**Second Run (Cache Hit):**
```
Using cached module: simple_and (saved 0.00s)
Total compilation time: 0.00s
Modules compiled: 0/1
```

**After Modification:**
```
Compiling module: simple_and
Warning: nvcc not available. Created placeholder kernel
Total compilation time: 0.00s
Modules compiled: 1/1
```

### Key Metrics to Look For

1. **Cache Hit Rate**: Should be 100% on second run
2. **Compilation Time**: Should be 0.00s when using cache
3. **Modules Compiled**: Should be 0 when using cache
4. **Speedup**: Compare first run vs second run

---

## Testing Checklist

- [ ] First compilation works
- [ ] Second run uses cache (instant)
- [ ] Cache hit rate is 100% on second run
- [ ] Modifying file triggers recompilation
- [ ] Only changed modules recompile
- [ ] Dependencies are tracked correctly
- [ ] Cache status shows correct modules
- [ ] Stats command shows correct information

---

## Troubleshooting Tests

### Cache not working?

```bash
# Check cache status
python3 main.py cache status

# Clear and retry
python3 main.py cache clear
python3 main.py simulate benchmarks/simple_and.v
```

### Modules not detected?

```bash
# Check what modules are found
python3 main.py stats benchmarks/simple_and.v

# Verify file syntax
cat benchmarks/simple_and.v
```

### No speedup?

The speedup is most visible when:
- You have multiple modules
- Some modules are unchanged
- You're comparing full compilation vs incremental

Try with `simple_alu.v` which has 3 modules.





