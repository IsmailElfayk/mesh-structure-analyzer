"""
File utility functions for MeshStructGen.
"""

import os
import glob
from pathlib import Path

def find_file_with_extension(folder, ext):
    """
    Find the first file with extension ext in folder.
    
    Args:
        folder (str): Path to directory
        ext (str): File extension string (e.g., '.neigh')
    
    Returns:
        str: Full path to the found file
    
    Raises:
        FileNotFoundError: If no file with the extension is found
    """
    pattern = os.path.join(folder, f'*{ext}')
    files = glob.glob(pattern)
    
    if not files:
        raise FileNotFoundError(f'No file with extension {ext} found in folder {folder}')
    
    # For node files, prioritize .node over .v.node
    if ext == '.node':
        # Sort files to put .node before .v.node
        files.sort(key=lambda x: 'v.node' in x)
    
    return files[0] 