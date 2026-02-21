"""
FastSim: Incremental GPU-Accelerated RTL Simulator
Main entry point.
"""

import click
from pathlib import Path
import sys

# Add fastsim to path
sys.path.insert(0, str(Path(__file__).parent))

from fastsim.src import (
    ModuleCache, CudaTranspiler, IncrementalCompiler, SimulatorEngine,
    format_time
)


@click.group()
@click.version_option(version="0.1.0")
def cli():
    """FastSim: Incremental GPU-Accelerated RTL Simulator"""
    pass


@cli.command()
@click.argument('files', nargs=-1, required=True, type=click.Path(exists=True))
@click.option('--force', '-f', is_flag=True, help='Force recompilation of all modules')
@click.option('--cycles', '-c', default=1000, help='Number of simulation cycles')
def simulate(files: tuple, force: bool, cycles: int):
    """
    Simulate a Verilog design.
    
    FILES: One or more Verilog files to simulate
    """
    file_paths = [str(f) for f in files]
    
    # Initialize components
    cache = ModuleCache()
    transpiler = CudaTranspiler()
    incremental_compiler = IncrementalCompiler(cache, transpiler)
    
    # Check if nvcc is available
    if not transpiler.check_nvcc_available():
        click.echo("Note: nvcc (NVIDIA CUDA Compiler) not found. "
                  "Creating placeholder kernels for demonstration.", err=True)
        click.echo("FastSim will still work for parsing, hashing, and caching.", err=True)
    
    click.echo(f"Compiling design from {len(file_paths)} file(s)...")
    
    # Compile design incrementally
    try:
        compilation_results = incremental_compiler.compile_design(
            file_paths, force_recompile=force
        )
        
        click.echo(f"\nSuccessfully processed {len(compilation_results)} modules")
        
        # Try to load kernels and simulate (optional, may fail without CUDA)
        try:
            simulator = SimulatorEngine()
            for module_name, (kernel_path, _) in compilation_results.items():
                simulator.load_kernel(module_name, kernel_path)
            
            # Run simulation (placeholder)
            click.echo(f"\nRunning simulation for {cycles} cycles...")
            # In a real implementation, we'd simulate the top-level module
            click.echo("Simulation completed (placeholder)")
            
            simulator.cleanup()
        except (RuntimeError, ImportError) as e:
            click.echo(f"\nNote: GPU simulation not available: {e}")
            click.echo("Compilation and caching completed successfully.")
            click.echo("To enable GPU simulation, install CUDA toolkit and pycuda.")
            
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        # Don't abort - show the error but continue
        import traceback
        click.echo("\nFull error details:", err=True)
        click.echo(traceback.format_exc(), err=True)


@cli.group()
def cache():
    """Cache management commands."""
    pass


@cache.command('status')
def cache_status():
    """Show cache status and statistics."""
    cache = ModuleCache()
    stats = cache.get_stats()
    
    click.echo("Cache Status:")
    click.echo(f"  Cached modules: {stats['cached_modules']}")
    click.echo(f"  Total size: {stats['total_size_mb']:.2f} MB")
    
    if stats['cached_modules'] > 0:
        click.echo("\nCached modules:")
        for module_name in cache.index.keys():
            entry = cache.index[module_name]
            click.echo(f"  - {module_name} (hash: {entry.hash[:16]}...)")


@cache.command('clear')
@click.confirmation_option(prompt='Are you sure you want to clear the cache?')
def cache_clear():
    """Clear the entire cache."""
    cache = ModuleCache()
    cache.clear()
    click.echo("Cache cleared.")


@cli.command()
@click.argument('files', nargs=-1, required=True, type=click.Path(exists=True))
def stats(files: tuple):
    """
    Show compilation statistics without actually compiling.
    
    FILES: One or more Verilog files to analyze
    """
    file_paths = [str(f) for f in files]
    
    cache = ModuleCache()
    transpiler = CudaTranspiler()
    incremental_compiler = IncrementalCompiler(cache, transpiler)
    
    stats = incremental_compiler.get_compile_stats(file_paths)
    
    click.echo("Compilation Statistics:")
    click.echo(f"  Total modules: {stats['total_modules']}")
    click.echo(f"  Modules to compile: {stats['modules_to_compile']}")
    click.echo(f"  Cached modules: {stats['cached_modules']}")
    click.echo(f"  Cache hit rate: {stats['cache_hit_rate']:.1%}")
    
    if stats['modules_to_compile_list']:
        click.echo(f"\n  Modules that will be compiled:")
        for module in stats['modules_to_compile_list']:
            click.echo(f"    - {module}")


if __name__ == '__main__':
    cli()

