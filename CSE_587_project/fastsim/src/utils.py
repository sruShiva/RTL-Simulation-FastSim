"""
Helper utility functions for FastSim.
"""

from pathlib import Path
from typing import List, Optional


def find_verilog_files(directory: str) -> List[str]:
    """
    Find all Verilog files in a directory.
    
    Args:
        directory: Directory to search
        
    Returns:
        List of file paths
    """
    dir_path = Path(directory)
    if not dir_path.exists():
        return []
    
    verilog_files = list(dir_path.glob("*.v")) + list(dir_path.glob("*.sv"))
    return [str(f) for f in verilog_files]


def format_time(seconds: float) -> str:
    """
    Format time in seconds to human-readable string.
    
    Args:
        seconds: Time in seconds
        
    Returns:
        Formatted string (e.g., "1.23s", "45.6ms")
    """
    if seconds < 0.001:
        return f"{seconds * 1000000:.2f}μs"
    elif seconds < 1.0:
        return f"{seconds * 1000:.2f}ms"
    else:
        return f"{seconds:.2f}s"


def format_size(bytes: int) -> str:
    """
    Format size in bytes to human-readable string.
    
    Args:
        bytes: Size in bytes
        
    Returns:
        Formatted string (e.g., "1.23 KB", "45.6 MB")
    """
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes < 1024.0:
            return f"{bytes:.2f} {unit}"
        bytes /= 1024.0
    return f"{bytes:.2f} TB"

