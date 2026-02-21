"""
Verilog parser that extracts modules and computes content hashes.
"""

import hashlib
import re
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from pathlib import Path


@dataclass
class ModuleInfo:
    """Information about a parsed Verilog module."""
    name: str
    content: str
    hash: str
    file_path: str
    start_line: int
    end_line: int
    dependencies: List[str]  # Module names this module depends on


class VerilogParser:
    """
    Parser for Verilog files that extracts modules and computes hashes.
    
    Uses simple regex-based parsing for module extraction. For production,
    consider using pyverilog for more robust parsing.
    """
    
    def __init__(self):
        # Match "module module_name" - capture the module name
        # Pattern: word boundary, "module", whitespace, capture module name, then optional parameters or newline
        self.module_pattern = re.compile(
            r'\bmodule\s+(\w+)\s*(?:\(|#|;|\n)',
            re.MULTILINE
        )
        self.endmodule_pattern = re.compile(r'\bendmodule\b', re.MULTILINE)
    
    def parse_file(self, file_path: str) -> List[ModuleInfo]:
        """
        Parse a Verilog file and extract all modules.
        
        Args:
            file_path: Path to the Verilog file
            
        Returns:
            List of ModuleInfo objects for each module found
        """
        with open(file_path, 'r') as f:
            content = f.read()
        
        return self.parse_content(content, file_path)
    
    def parse_content(self, content: str, file_path: str = "") -> List[ModuleInfo]:
        """
        Parse Verilog content and extract modules.
        
        Args:
            content: Verilog source code
            file_path: Optional file path for reference
            
        Returns:
            List of ModuleInfo objects
        """
        modules = []
        lines = content.split('\n')
        
        # Find all module declarations
        for match in self.module_pattern.finditer(content):
            module_name = match.group(1)
            start_pos = match.start()
            start_line = content[:start_pos].count('\n') + 1
            
            # Find the matching endmodule
            end_pos = self._find_matching_endmodule(content, start_pos)
            if end_pos == -1:
                continue
            
            end_line = content[:end_pos].count('\n') + 1
            module_content = content[start_pos:end_pos + len('endmodule')]
            
            # Compute hash of module content
            module_hash = self._compute_hash(module_content)
            
            # Extract dependencies (modules instantiated within)
            dependencies = self._extract_dependencies(module_content)
            
            module_info = ModuleInfo(
                name=module_name,
                content=module_content,
                hash=module_hash,
                file_path=file_path,
                start_line=start_line,
                end_line=end_line,
                dependencies=dependencies
            )
            modules.append(module_info)
        
        return modules
    
    def _find_matching_endmodule(self, content: str, start_pos: int) -> int:
        """Find the endmodule that matches the module starting at start_pos."""
        pos = start_pos
        depth = 0
        in_module = False
        
        while pos < len(content):
            # Check for module keyword
            module_match = self.module_pattern.match(content, pos)
            if module_match:
                depth += 1
                in_module = True
                pos = module_match.end()
                continue
            
            # Check for endmodule
            end_match = self.endmodule_pattern.search(content, pos)
            if end_match:
                depth -= 1
                if depth == 0 and in_module:
                    return end_match.start()
                pos = end_match.end()
                continue
            
            pos += 1
        
        return -1
    
    def _extract_dependencies(self, module_content: str) -> List[str]:
        """
        Extract module names that are instantiated within this module.
        Simple heuristic: look for patterns like 'module_name instance_name(...)'
        """
        dependencies = []
        # Pattern to match module instantiations (not declarations)
        # This is a simplified pattern - real parsing would be more complex
        instantiation_pattern = re.compile(
            r'\b(\w+)\s+\w+\s*\(',  # module_name instance_name(
            re.MULTILINE
        )
        
        # Get list of known keywords to filter out
        keywords = {'module', 'endmodule', 'input', 'output', 'inout', 'wire', 
                   'reg', 'always', 'assign', 'if', 'else', 'begin', 'end'}
        
        for match in instantiation_pattern.finditer(module_content):
            name = match.group(1)
            if name not in keywords and name not in dependencies:
                dependencies.append(name)
        
        return dependencies
    
    def _compute_hash(self, content: str) -> str:
        """
        Compute SHA256 hash of module content.
        Normalizes whitespace to ensure consistent hashing.
        """
        # Normalize whitespace: collapse multiple spaces/tabs to single space
        normalized = re.sub(r'\s+', ' ', content.strip())
        return hashlib.sha256(normalized.encode('utf-8')).hexdigest()
    
    def parse_design(self, file_paths: List[str]) -> Dict[str, ModuleInfo]:
        """
        Parse multiple Verilog files and return a dictionary of modules.
        
        Args:
            file_paths: List of paths to Verilog files
            
        Returns:
            Dictionary mapping module names to ModuleInfo objects
        """
        all_modules = {}
        
        for file_path in file_paths:
            modules = self.parse_file(file_path)
            for module in modules:
                if module.name in all_modules:
                    # Module already exists - this could be an error or override
                    print(f"Warning: Module {module.name} defined multiple times. "
                          f"Using definition from {file_path}")
                all_modules[module.name] = module
        
        return all_modules

