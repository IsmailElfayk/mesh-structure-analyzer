"""
Validation functions for mesh data.
"""

import numpy as np

def check_admissibility(edge, node, centers):
    """
    Check mesh admissibility by verifying orthogonality of edges with respect to element centers.
    
    Args:
        edge (numpy.ndarray): Edge matrix with geometric information
        node (numpy.ndarray): Node coordinates array
        centers (numpy.ndarray): Element centers array
    """
    tol = 1e-10
    
    for i in range(edge.shape[0]):
        t1 = int(edge[i, 2]) - 1  # Convert to 0-based indexing
        t2 = int(edge[i, 3]) - 1
        
        if t2 >= 0:  # Interior edge
            # Edge endpoints (convert from 1-based to 0-based for node access)
            P1 = node[int(edge[i, 0]) - 1, :]
            P2 = node[int(edge[i, 1]) - 1, :]
            E = P2 - P1
            
            # Centers of two triangles
            C1 = centers[t1, :]
            C2 = centers[t2, :]
            D = C2 - C1
            
            # Test orthogonality
            dot_product = np.dot(E, D)
            if abs(dot_product) > tol:
                print(f"Edge {i} NOT perpendicular: dot = {dot_product:.2e}") 