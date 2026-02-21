# FastSim Usage Guide

## Two Ways to Run FastSim

### Option 1: Direct Python (Recommended - Works Now!)

```bash
# Simulate a design
python3 main.py simulate benchmarks/simple_and.v

# Check stats
python3 main.py stats benchmarks/simple_and.v

# Cache management
python3 main.py cache status
python3 main.py cache clear
```

**This works immediately** - no installation needed!

### Option 2: Install as Package (Optional)

If you want to use `fastsim` command directly:

```bash
# Install without GPU dependencies (recommended)
pip3 install -e .

# Then use fastsim command
fastsim simulate benchmarks/simple_and.v
```

**Note**: Installing with `pip install -e .` may fail if `pycuda` can't compile. That's OK - just use `python3 main.py` instead!

---

## Quick Examples

### Basic Usage

```bash
# Check what modules are in a file
python3 main.py stats benchmarks/simple_and.v

# Simulate a design
python3 main.py simulate benchmarks/simple_and.v

# Run again (should use cache)
python3 main.py simulate benchmarks/simple_and.v

# Check cache
python3 main.py cache status
```

### With Multiple Files

```bash
# Simulate multiple files
python3 main.py simulate benchmarks/simple_alu.v benchmarks/counter.v

# Check stats for all files
python3 main.py stats benchmarks/*.v
```

### Force Recompilation

```bash
# Force recompile everything (ignore cache)
python3 main.py simulate benchmarks/simple_and.v --force
```

---

## Common Commands

| Command | Description |
|---------|-------------|
| `python3 main.py simulate <files>` | Compile and simulate Verilog files |
| `python3 main.py stats <files>` | Show compilation statistics |
| `python3 main.py cache status` | View cache status |
| `python3 main.py cache clear` | Clear cache |
| `python3 main.py --help` | Show help |

---

## Troubleshooting

### "fastsim: command not found"

**Solution**: Use `python3 main.py` instead of `fastsim`:
```bash
# Instead of: fastsim simulate benchmarks/simple_and.v
# Use:
python3 main.py simulate benchmarks/simple_and.v
```

### Installation fails with pycuda errors

**Solution**: That's OK! FastSim works without pycuda. Just use:
```bash
python3 main.py simulate benchmarks/simple_and.v
```

### Import errors

**Solution**: Make sure you're in the project directory:
```bash
cd /Users/sruthishivaramakrishnan/Documents/CSE_587_project
python3 main.py --help
```

---

## Summary

**Easiest way to use FastSim:**

```bash
cd /Users/sruthishivaramakrishnan/Documents/CSE_587_project
python3 main.py simulate benchmarks/simple_and.v
```

No installation needed! Just run `python3 main.py` with any command.





