"""
File reading functions for Triangle mesh files.
"""

import numpy as np

def read_node_file(filename):
    """
    Read node file from Triangle program.
    
    Args:
        filename (str): Path to .node file
    
    Returns:
        tuple: (points, markers) where points is numpy array of coordinates
               and markers is numpy array of boundary markers
    """
    with open(filename, 'r') as f:
        # Read header: [number of points, dimension, number of attributes, has marker]
        header = f.readline().strip().split()
        num_points = int(header[0])
        dim = int(header[1])
        num_attr = int(header[2])
        has_marker = int(header[3])
        
        # Read all data
        data = []
        for _ in range(num_points):
            line = f.readline().strip().split()
            data.append([float(x) for x in line])
        
        data = np.array(data)
        
        # Extract coordinates (skip first column which is point ID)
        points = data[:, 1:1+dim]
        
        # Extract markers if present
        if has_marker:
            markers = data[:, -1]
        else:
            markers = np.array([])
        
        return points, markers

def read_ele_file(filename):
    """
    Read element file from Triangle program.
    
    Args:
        filename (str): Path to .ele file
    
    Returns:
        tuple: (elements, attributes, command) where elements is numpy array
               of element connectivity, attributes is numpy array of element
               attributes, and command is the command line used
    """
    with open(filename, 'r') as f:
        # Read header: [number of elements, nodes per element, number of attributes]
        header = f.readline().strip().split()
        num_elements = int(header[0])
        nodes_per_element = int(header[1])
        num_attr = int(header[2])
        
        # Read element data
        elements = []
        attributes = []
        
        for _ in range(num_elements):
            line = f.readline().strip().split()
            elements.append([int(x) for x in line[1:1+nodes_per_element]])
            if num_attr > 0:
                attributes.append([float(x) for x in line[1+nodes_per_element:]])
        
        elements = np.array(elements)
        if num_attr > 0:
            attributes = np.array(attributes)
        else:
            attributes = np.array([])
        
        # Read command line (last non-empty line)
        command = ""
        for line in f:
            line = line.strip()
            if line:
                command = line
        
        return elements, attributes, command

def read_edge_file(filename):
    """
    Read edge file from Triangle program.
    
    Args:
        filename (str): Path to .edge file
    
    Returns:
        tuple: (edges, markers) where edges is numpy array of edge connectivity
               and markers is numpy array of edge markers
    """
    with open(filename, 'r') as f:
        # Read header: [number of edges, boundary markers]
        header = f.readline().strip().split()
        num_edges = int(header[0])
        has_marker = int(header[1])
        
        # Read edge data
        edges = []
        markers = []
        
        for _ in range(num_edges):
            line = f.readline().strip().split()
            edges.append([int(x) for x in line[1:3]])  # Skip edge ID
            if has_marker:
                markers.append(int(line[3]))
        
        edges = np.array(edges)
        if has_marker:
            markers = np.array(markers)
        else:
            markers = np.array([])
        
        return edges, markers

def read_neigh_file(filename):
    """
    Read neighbor file from Triangle program.
    
    Args:
        filename (str): Path to .neigh file
    
    Returns:
        numpy.ndarray: Array of element neighbors
    """
    with open(filename, 'r') as f:
        # Read header: [number of elements, neighbors per element]
        header = f.readline().strip().split()
        num_elements = int(header[0])
        neighbors_per_element = int(header[1])
        
        # Read neighbor data
        neighbors = []
        
        for _ in range(num_elements):
            line = f.readline().strip().split()
            neighbors.append([int(x) for x in line[1:]])  # Skip element ID
        
        return np.array(neighbors) 