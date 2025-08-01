"""
Processing functions for mesh data.
"""

import numpy as np
from .geometry import triangle_area, orth_proj, intersection, other_tri_num, is_k, find_edge

def center_generator_gravity(ele, node):
    """
    Generate element centers using barycentric coordinates.
    
    Args:
        ele (numpy.ndarray): Element connectivity array
        node (numpy.ndarray): Node coordinates array
    
    Returns:
        numpy.ndarray: Element centers (barycentric coordinates)
    """
    m = ele.shape[0]  # Number of elements
    M = np.zeros((m, 2))
    
    for i in range(m):
        ele1 = ele[i, 0] - 1  # Convert to 0-based indexing
        ele2 = ele[i, 1] - 1
        ele3 = ele[i, 2] - 1
        
        # Calculate barycenter
        M[i, 0] = (node[ele1, 0] + node[ele2, 0] + node[ele3, 0]) / 3
        M[i, 1] = (node[ele1, 1] + node[ele2, 1] + node[ele3, 1]) / 3
    
    return M

def edge_matrix2(edge, marker, ele, node, center):
    """
    Create comprehensive edge information matrix.
    
    Args:
        edge (numpy.ndarray): Edge connectivity array
        marker (numpy.ndarray): Edge markers array
        ele (numpy.ndarray): Element connectivity array
        node (numpy.ndarray): Node coordinates array
        center (numpy.ndarray): Element centers array
    
    Returns:
        numpy.ndarray: Edge matrix with 17 columns per edge
    """
    m = edge.shape[0]  # Number of edges
    r = ele.shape[0]   # Number of elements
    M = np.zeros((m, 17))
    
    # Store edge node indices (keep 1-based indexing to match MATLAB)
    M[:, 0:2] = edge
    
    for i in range(r):
        tri = ele[i, :] - 1  # Triangle vertices (0-based)
        tri_center = center[i, :]  # Center of current triangle
        edge_indices = find_edge(edge, tri + 1)  # Convert back to 1-based for find_edge
        
        for j in range(len(edge_indices)):
            e_idx = edge_indices[j]
            a = edge[e_idx, 0] - 1  # Convert to 0-based
            b = edge[e_idx, 1] - 1
            A = node[a, :]  # Endpoint A
            B = node[b, :]  # Endpoint B
            
            dx = B[0] - A[0]
            dy = B[1] - A[1]
            
            if marker[e_idx] == 1:
                # Boundary edge
                M[e_idx, 2] = i + 1  # Triangle is on the left (1-based)
                M[e_idx, 3] = -1     # No right triangle
                
                # XK -> Edge
                P = orth_proj(tri_center, A, B)
                M[e_idx, 5] = np.linalg.norm(tri_center - P)
                M[e_idx, 7] = M[e_idx, 5]
                
                # Areas
                M[e_idx, 8] = triangle_area(tri_center, P, A)
                M[e_idx, 9] = triangle_area(tri_center, P, B)
                
                # Store components of normal
                P_2 = orth_proj(A, tri_center, P)
                P_2A = (P_2 - A) / np.linalg.norm(P_2 - A)
                M[e_idx, 12] = P_2A[0]
                M[e_idx, 13] = P_2A[1]
                
            else:
                # Interior edge
                other_tri = other_tri_num(i, a + 1, b + 1, ele)  # Convert to 1-based
                other_center = center[other_tri - 1, :]  # Convert back to 0-based
                I = intersection(A, B, tri_center, other_center)
                
                if is_k(e_idx, tri_center, edge, node):
                    if M[e_idx, 2] == 0 and M[e_idx, 3] == 0:
                        M[e_idx, 2] = i + 1      # Triangle is on the left (1-based)
                        M[e_idx, 3] = other_tri  # Triangle is on the right
                    else:
                        if M[e_idx, 2] != i + 1 or M[e_idx, 3] != other_tri:
                            print('Contradiction in position of K and L')
                    
                    M[e_idx, 5] = np.linalg.norm(tri_center - I)
                    M[e_idx, 6] = np.linalg.norm(other_center - I)
                    M[e_idx, 7] = np.linalg.norm(tri_center - other_center)
                    
                    # Areas
                    M[e_idx, 8] = triangle_area(tri_center, I, A)
                    M[e_idx, 9] = triangle_area(tri_center, I, B)
                    M[e_idx, 10] = triangle_area(other_center, I, A)
                    M[e_idx, 11] = triangle_area(other_center, I, B)
                    
                    # Store components of normal
                    P_2 = orth_proj(A, tri_center, other_center)
                    P_2A = (P_2 - A) / np.linalg.norm(P_2 - A)
                    M[e_idx, 12] = P_2A[0]
                    M[e_idx, 13] = P_2A[1]
            
            # Store edge length only once
            if M[e_idx, 4] == 0:
                M[e_idx, 4] = np.hypot(dx, dy)
            
            # Store components of normal of edge
            P_2 = orth_proj(tri_center, A, B)
            P_2C = -(P_2 - tri_center) / np.linalg.norm(P_2 - tri_center)
            M[e_idx, 14] = P_2C[0]
            M[e_idx, 15] = P_2C[1]
    
    # Store markers
    M[:, 16] = marker
    
    return M 