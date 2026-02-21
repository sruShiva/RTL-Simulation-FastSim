"""
Hash-based cache system for compiled CUDA kernels.
"""

import json
from pathlib import Path
from typing import Dict, Optional, List
from dataclasses import dataclass, asdict


@dataclass
class CacheEntry:
    """Entry in the module cache."""
    module_name: str
    hash: str
    cuda_kernel_path: str
    compile_time: float
    dependencies: List[str]


class ModuleCache:
    """
    Cache system that stores compiled CUDA kernels keyed by module hash.
    
    The cache directory structure:
    .fastsim_cache/
      ├── cache_index.json      # Index of cached modules
      └── kernels/                # Compiled CUDA kernels
          ├── {hash}.cubin
          └── {hash}.ptx
    """
    
    def __init__(self, cache_dir: str = ".fastsim_cache"):
        self.cache_dir = Path(cache_dir)
        self.kernels_dir = self.cache_dir / "kernels"
        self.index_file = self.cache_dir / "cache_index.json"
        
        # Create cache directories
        self.kernels_dir.mkdir(parents=True, exist_ok=True)
        
        # Load cache index
        self.index: Dict[str, CacheEntry] = self._load_index()
    
    def _load_index(self) -> Dict[str, CacheEntry]:
        """Load the cache index from disk."""
        if not self.index_file.exists():
            return {}
        
        try:
            with open(self.index_file, 'r') as f:
                data = json.load(f)
                return {
                    name: CacheEntry(**entry)
                    for name, entry in data.items()
                }
        except (json.JSONDecodeError, KeyError) as e:
            print(f"Warning: Failed to load cache index: {e}")
            return {}
    
    def _save_index(self):
        """Save the cache index to disk."""
        data = {
            name: asdict(entry)
            for name, entry in self.index.items()
        }
        with open(self.index_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def get(self, module_name: str, module_hash: str) -> Optional[CacheEntry]:
        """
        Get a cached entry if it exists and hash matches.
        
        Args:
            module_name: Name of the module
            module_hash: Hash of the module content
            
        Returns:
            CacheEntry if found and hash matches, None otherwise
        """
        if module_name not in self.index:
            return None
        
        entry = self.index[module_name]
        if entry.hash != module_hash:
            # Hash mismatch - module has changed
            return None
        
        # Verify kernel file still exists
        kernel_path = Path(entry.cuda_kernel_path)
        if not kernel_path.exists():
            return None
        
        return entry
    
    def put(self, module_name: str, module_hash: str, 
            cuda_kernel_path: str, compile_time: float,
            dependencies: List[str]):
        """
        Store a compiled module in the cache.
        
        Args:
            module_name: Name of the module
            module_hash: Hash of the module content
            cuda_kernel_path: Path to the compiled CUDA kernel
            compile_time: Time taken to compile (seconds)
            dependencies: List of module names this depends on
        """
        entry = CacheEntry(
            module_name=module_name,
            hash=module_hash,
            cuda_kernel_path=cuda_kernel_path,
            compile_time=compile_time,
            dependencies=dependencies
        )
        
        self.index[module_name] = entry
        self._save_index()
    
    def is_cached(self, module_name: str, module_hash: str) -> bool:
        """Check if a module is cached with the given hash."""
        return self.get(module_name, module_hash) is not None
    
    def invalidate(self, module_name: str):
        """Remove a module from the cache."""
        if module_name in self.index:
            entry = self.index[module_name]
            # Optionally delete kernel files
            kernel_path = Path(entry.cuda_kernel_path)
            if kernel_path.exists():
                kernel_path.unlink()
            
            del self.index[module_name]
            self._save_index()
    
    def clear(self):
        """Clear the entire cache."""
        # Delete all kernel files
        for entry in self.index.values():
            kernel_path = Path(entry.cuda_kernel_path)
            if kernel_path.exists():
                kernel_path.unlink()
        
        self.index = {}
        self._save_index()
    
    def get_stats(self) -> Dict:
        """Get cache statistics."""
        total_size = 0
        for entry in self.index.values():
            kernel_path = Path(entry.cuda_kernel_path)
            if kernel_path.exists():
                total_size += kernel_path.stat().st_size
        
        return {
            "cached_modules": len(self.index),
            "total_size_bytes": total_size,
            "total_size_mb": total_size / (1024 * 1024)
        }

