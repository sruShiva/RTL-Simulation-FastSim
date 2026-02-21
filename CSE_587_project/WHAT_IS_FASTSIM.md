# What is FastSim?

## FastSim is NOT a Built-in Library

**FastSim is a custom research project** that we built together for your CSE 587 project. It's not:
- ❌ Part of Python standard library
- ❌ An existing third-party package
- ❌ A well-known tool/library
- ❌ Built into any IDE or system

## What FastSim IS

✅ **A custom research project** - Created specifically for demonstrating incremental compilation in RTL simulation

✅ **Your project code** - All the code in `fastsim/` directory is custom code we wrote

✅ **A prototype/demonstration** - Shows the concept of incremental compilation for hardware simulation

✅ **Open-source research tool** - Can be shared, extended, or used by others

## Where FastSim Lives

FastSim is **your project code** located in:

```
/Users/sruthishivaramakrishnan/Documents/CSE_587_project/
  ├── fastsim/          ← Your custom code
  │   └── src/
  │       ├── parser.py
  │       ├── cache.py
  │       ├── transpiler.py
  │       └── simulator.py
  ├── main.py           ← Entry point
  └── benchmarks/       ← Test files
```

## How FastSim Works

FastSim uses **standard Python libraries** (like `hashlib`, `json`, `pathlib`) but the **FastSim code itself** is custom:

- **Uses**: Standard Python libraries (`hashlib`, `json`, `click`, etc.)
- **Is**: Custom code implementing incremental compilation logic

## Comparison

| Type | Example | FastSim? |
|------|---------|----------|
| Built-in library | `os`, `sys`, `json` | ❌ No |
| Third-party library | `numpy`, `pandas` | ❌ No |
| **Custom project** | Your code | ✅ **Yes** |

## What This Means

1. **You own it** - It's your research project code
2. **You can modify it** - Change anything you want
3. **You can share it** - Open source, can be on GitHub
4. **You can extend it** - Add features, improve it

## Similar Projects

FastSim is similar to other research projects:
- **Not a library** - It's an application/prototype
- **Demonstrates a concept** - Incremental compilation
- **Can become a tool** - Could be packaged and distributed
- **Research contribution** - Novel approach to a problem

## Summary

**FastSim = Your custom research project code**

It's not a library you install - it's code you wrote (with help) to solve a research problem. Think of it like:
- A research prototype
- A demonstration tool
- Your project implementation
- Custom software you created

---

## If You Want to Use It Elsewhere

If you want to use FastSim on another machine or share it:

1. **Copy the project folder** - All the code is in `CSE_587_project/`
2. **Install dependencies** - `pip install -r requirements.txt`
3. **Run it** - `python3 main.py simulate <files>`

It's **your code**, so you can use it anywhere!

