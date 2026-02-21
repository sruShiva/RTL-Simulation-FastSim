"""
Main simulator engine with incremental compilation support.
"""

from typing import Dict, List, Set, Tuple, Optional
from collections import deque
import time
from pathlib import Path

try:
    import pycuda.driver as cuda
    import pycuda.autoinit
    import numpy as np
    CUDA_AVAILABLE = True
except ImportError:
    CUDA_AVAILABLE = False

from .parser import VerilogParser, ModuleInfo
from .cache import ModuleCache
from .transpiler import CudaTranspiler


class IncrementalCompiler:
    """
    Incremental compiler that only recompiles modules whose hashes have changed.
    
    This is the core of FastSim - it tracks module changes and only compiles
    what's necessary, achieving significant speedups for iterative development.
    """
    
    def __init__(self, cache: ModuleCache, transpiler: CudaTranspiler):
        self.cache = cache
        self.transpiler = transpiler
        self.parser = VerilogParser()
    
    def compile_design(self, file_paths: List[str], 
                      force_recompile: bool = False) -> Dict[str, Tuple[str, float]]:
        """
        Compile a design incrementally, only recompiling changed modules.
        
        Args:
            file_paths: List of Verilog file paths
            force_recompile: If True, recompile everything regardless of cache
            
        Returns:
            Dictionary mapping module names to (kernel_path, compile_time) tuples
        """
        # Parse all modules from design files
        modules = self.parser.parse_design(file_paths)
        
        # Determine which modules need recompilation
        modules_to_compile = self._determine_compile_set(
            modules, force_recompile
        )
        
        # Compile modules in dependency order
        compilation_results = {}
        total_compile_time = 0.0
        
        for module_name in self._topological_sort(modules, modules_to_compile):
            module = modules[module_name]
            
            if module_name in modules_to_compile:
                # Need to compile this module
                print(f"Compiling module: {module_name}")
                kernel_path, compile_time = self.transpiler.transpile_module(
                    module, module.dependencies
                )
                
                # Store in cache
                self.cache.put(
                    module_name=module_name,
                    module_hash=module.hash,
                    cuda_kernel_path=kernel_path,
                    compile_time=compile_time,
                    dependencies=module.dependencies
                )
                
                compilation_results[module_name] = (kernel_path, compile_time)
                total_compile_time += compile_time
            else:
                # Use cached version
                cache_entry = self.cache.get(module_name, module.hash)
                if cache_entry:
                    print(f"Using cached module: {module_name} "
                          f"(saved {cache_entry.compile_time:.2f}s)")
                    compilation_results[module_name] = (
                        cache_entry.cuda_kernel_path,
                        0.0  # No compile time for cached modules
                    )
        
        print(f"\nTotal compilation time: {total_compile_time:.2f}s")
        print(f"Modules compiled: {len(modules_to_compile)}/{len(modules)}")
        
        return compilation_results
    
    def _determine_compile_set(self, modules: Dict[str, ModuleInfo],
                               force_recompile: bool) -> Set[str]:
        """
        Determine which modules need to be recompiled.
        
        A module needs recompilation if:
        1. It's not in cache
        2. Its hash has changed
        3. Any of its dependencies have changed (transitive)
        """
        if force_recompile:
            return set(modules.keys())
        
        modules_to_compile = set()
        changed_modules = set()
        
        # First pass: find directly changed modules
        for module_name, module in modules.items():
            if not self.cache.is_cached(module_name, module.hash):
                changed_modules.add(module_name)
                modules_to_compile.add(module_name)
        
        # Second pass: find modules that depend on changed modules
        # (transitive closure)
        queue = deque(changed_modules)
        while queue:
            changed = queue.popleft()
            
            # Find all modules that depend on this changed module
            for module_name, module in modules.items():
                if changed in module.dependencies:
                    if module_name not in modules_to_compile:
                        modules_to_compile.add(module_name)
                        queue.append(module_name)
        
        return modules_to_compile
    
    def _topological_sort(self, modules: Dict[str, ModuleInfo],
                         modules_to_compile: Set[str]) -> List[str]:
        """
        Topologically sort modules by dependencies.
        Ensures dependencies are compiled before modules that use them.
        """
        # Build dependency graph
        graph = {name: module.dependencies for name, module in modules.items()}
        
        # Kahn's algorithm for topological sort
        in_degree = {name: 0 for name in modules.keys()}
        for name, deps in graph.items():
            for dep in deps:
                if dep in in_degree:
                    in_degree[name] += 1
        
        queue = deque([name for name, degree in in_degree.items() if degree == 0])
        result = []
        
        while queue:
            node = queue.popleft()
            result.append(node)
            
            # Find nodes that depend on this one
            for name, deps in graph.items():
                if node in deps:
                    in_degree[name] -= 1
                    if in_degree[name] == 0:
                        queue.append(name)
        
        # Filter to only modules we need to compile (but maintain order)
        compile_order = [name for name in result if name in modules_to_compile]
        
        # Add cached modules at the end (they don't need to be in dependency order)
        cached = [name for name in result if name not in modules_to_compile]
        
        return compile_order + cached
    
    def get_compile_stats(self, file_paths: List[str]) -> Dict:
        """
        Get statistics about what would be compiled.
        Useful for previewing incremental compilation behavior.
        """
        modules = self.parser.parse_design(file_paths)
        modules_to_compile = self._determine_compile_set(modules, force_recompile=False)
        
        cached_count = len(modules) - len(modules_to_compile)
        
        return {
            "total_modules": len(modules),
            "modules_to_compile": len(modules_to_compile),
            "cached_modules": cached_count,
            "cache_hit_rate": cached_count / len(modules) if modules else 0.0,
            "modules_to_compile_list": list(modules_to_compile)
        }


class SimulatorEngine:
    """
    GPU-accelerated simulation engine.
    
    Loads compiled CUDA kernels and executes them on the GPU.
    This is a simplified implementation - a full simulator would handle
    the complete Verilog simulation semantics.
    """
    
    def __init__(self):
        """Initialize CUDA context."""
        if not CUDA_AVAILABLE:
            raise RuntimeError("PyCUDA not available. Install pycuda to use GPU simulation.")
        self.context = cuda.Device(0).make_context()
        self.modules: Dict[str, cuda.Module] = {}
    
    def load_kernel(self, module_name: str, kernel_path: str):
        """
        Load a compiled CUDA kernel.
        
        Args:
            module_name: Name of the module
            kernel_path: Path to the compiled PTX or CUBIN file
        """
        kernel_file = Path(kernel_path)
        if not kernel_file.exists():
            raise FileNotFoundError(f"Kernel file not found: {kernel_path}")
        
        with open(kernel_path, 'rb') as f:
            ptx_content = f.read()
        
        # Load PTX module
        module = cuda.module_from_buffer(ptx_content)
        self.modules[module_name] = module
    
    def simulate(self, module_name: str, num_cycles: int = 1000,
                inputs: Optional = None) -> Dict:
        """
        Run simulation for a module.
        
        Args:
            module_name: Name of the module to simulate
            num_cycles: Number of simulation cycles
            inputs: Input test vectors (optional)
            
        Returns:
            Dictionary with simulation results
        """
        if module_name not in self.modules:
            raise ValueError(f"Module {module_name} not loaded")
        
        module = self.modules[module_name]
        
        # Get kernel function (this would be module-specific in real implementation)
        # For now, this is a placeholder
        try:
            # In a real implementation, we'd get the actual kernel function
            # func = module.get_function("simulate_" + module_name)
            pass
        except:
            # Placeholder: return mock results
            return {
                "module": module_name,
                "cycles": num_cycles,
                "status": "completed",
                "note": "Placeholder simulation - full implementation needed"
            }
        
        # Real simulation would:
        # 1. Allocate GPU memory for inputs/outputs/state
        # 2. Copy inputs to GPU
        # 3. Launch kernel with appropriate grid/block dimensions
        # 4. Copy results back from GPU
        # 5. Return simulation results
        
        return {
            "module": module_name,
            "cycles": num_cycles,
            "status": "completed"
        }
    
    def cleanup(self):
        """Clean up CUDA context."""
        if hasattr(self, 'context') and self.context:
            self.context.pop()
            self.context = None

