#!/usr/bin/env python3
"""
MeshStructGen - Python Version
Main script for processing triangular mesh files and generating structured mesh data.
"""

import os
import sys
import numpy as np
from pathlib import Path

# Add functions directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'functions'))

from functions.file_utils import find_file_with_extension
from functions.readers import read_node_file, read_ele_file, read_edge_file, read_neigh_file
from functions.processors import center_generator_gravity, edge_matrix2
from functions.validators import check_admissibility
from functions.writers import write_readme, matrix_to_string

def main():
    """Main execution function."""
    print("MeshStructGen - Python Version")
    print("=" * 40)
    
    # Read mesh files
    folder = '../Triangle_Files'
    
    try:
        neigh_file = find_file_with_extension(folder, '.neigh')
        edge_file = find_file_with_extension(folder, '.edge')
        ele_file = find_file_with_extension(folder, '.ele')
        
        # Get folder and name from ele_file (match MATLAB behavior)
        ele_path = Path(ele_file)
        folder_path = ele_path.parent
        name = ele_path.stem  # Keep full stem (e.g., "square.1" for "square.1.ele")
        
        node_file = find_file_with_extension(str(folder_path), '.node')
        
        print(f"Found files:")
        print(f"  Node file: {node_file}")
        print(f"  Element file: {ele_file}")
        print(f"  Edge file: {edge_file}")
        print(f"  Neighbor file: {neigh_file}")
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        return
    
    # Read mesh data
    print("\nReading mesh files...")
    neigh = read_neigh_file(neigh_file)
    edge, marker = read_edge_file(edge_file)
    ele, attr, command = read_ele_file(ele_file)
    node, node_markers = read_node_file(node_file)
    
    print(f"Mesh statistics:")
    print(f"  Nodes: {len(node)}")
    print(f"  Elements: {len(ele)}")
    print(f"  Edges: {len(edge)}")
    
    # Create output directory
    status = 1
    i = 1
    
    while status != 0:
        folder_name = f"../{name}_{i}"
        try:
            os.makedirs(folder_name, exist_ok=False)
            status = 0
        except FileExistsError:
            i += 1
    
    print(f"\nCreated folder: {folder_name}")
    print("Processing...")
    
    # Generate Node File
    node_path = os.path.join(folder_name, f"Node_{name}_{i}")
    with open(node_path, 'w') as fid:
        fid.write("Node:\n")
        fid.write(matrix_to_string(node))
    
    # Generate Center File
    center_path = os.path.join(folder_name, f"Center_{name}_{i}")
    with open(center_path, 'w') as fid:
        C = center_generator_gravity(ele, node)
        fid.write("Centers:\n")
        fid.write(matrix_to_string(C))
    
    # Generate Edge File
    edge_path = os.path.join(folder_name, f"Edge_{name}_{i}")
    with open(edge_path, 'w') as fid:
        M = edge_matrix2(edge, marker, ele, node, C)
        fid.write("Edges:\n")
        fid.write(matrix_to_string(M))
    
    # Generate Readme File
    readme_path = os.path.join(folder_name, f"Readme_{name}.txt")
    write_readme(readme_path, command)
    
    print("=== END Process ===")
    
    # Check admissibility
    check_admissibility(M, node, C)

if __name__ == "__main__":
    main() 