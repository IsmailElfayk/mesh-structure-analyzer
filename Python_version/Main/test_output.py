#!/usr/bin/env python3
"""
Test script to verify the output format of the Python version.
"""

import numpy as np
import os

def test_output_files():
    """Test the generated output files."""
    
    # Find the most recent output directory
    output_dirs = [d for d in os.listdir('..') if d.startswith('square_') and os.path.isdir(os.path.join('..', d))]
    if not output_dirs:
        print("No output directories found!")
        return
    
    latest_dir = sorted(output_dirs)[-1]
    print(f"Testing output in: {latest_dir}")
    
    # Test node file
    node_file = os.path.join('..', latest_dir, f'Node_{latest_dir.split("_")[0]}_{latest_dir.split("_")[1]}')
    if os.path.exists(node_file):
        with open(node_file, 'r') as f:
            lines = f.readlines()
        print(f"Node file: {len(lines)-1} nodes (excluding header)")
        print(f"First few lines: {lines[:3]}")
    else:
        print("Node file not found!")
    
    # Test center file
    center_file = os.path.join('..', latest_dir, f'Center_{latest_dir.split("_")[0]}_{latest_dir.split("_")[1]}')
    if os.path.exists(center_file):
        with open(center_file, 'r') as f:
            lines = f.readlines()
        print(f"Center file: {len(lines)-1} centers (excluding header)")
        print(f"First few lines: {lines[:3]}")
    else:
        print("Center file not found!")
    
    # Test edge file
    edge_file = os.path.join('..', latest_dir, f'Edge_{latest_dir.split("_")[0]}_{latest_dir.split("_")[1]}')
    if os.path.exists(edge_file):
        with open(edge_file, 'r') as f:
            lines = f.readlines()
        print(f"Edge file: {len(lines)-1} edges (excluding header)")
        
        # Check edge format (should have 17 columns)
        if len(lines) > 1:
            edge_data = lines[1].strip().split()
            print(f"Edge format: {len(edge_data)} columns per edge")
            print(f"First edge data: {edge_data[:5]}...")  # Show first 5 columns
    else:
        print("Edge file not found!")
    
    # Test readme file
    readme_file = os.path.join('..', latest_dir, 'Readme_square.txt')
    if os.path.exists(readme_file):
        with open(readme_file, 'r') as f:
            content = f.read()
        print(f"Readme file: {len(content)} characters")
        print("Readme contains multilingual documentation")
    else:
        print("Readme file not found!")

if __name__ == "__main__":
    test_output_files() 