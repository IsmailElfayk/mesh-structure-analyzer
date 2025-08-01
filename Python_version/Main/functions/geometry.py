"""
Geometry utility functions for mesh processing.
"""

import numpy as np

def triangle_area(p1, p2, p3):
    """
    Calculate the area of a triangle given three points.
    
    Args:
        p1, p2, p3 (numpy.ndarray): Triangle vertices
    
    Returns:
        float: Triangle area
    """
    x1, y1 = p1[0], p1[1]
    x2, y2 = p2[0], p2[1]
    x3, y3 = p3[0], p3[1]
    
    return 0.5 * abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))

def orth_proj(G, C1, C2):
    """
    Calculate the orthogonal projection of point G onto the line C1-C2.
    
    Args:
        G (numpy.ndarray): Point to project
        C1, C2 (numpy.ndarray): Line endpoints
    
    Returns:
        numpy.ndarray: Projected point
    """
    if C1[0] != C2[0] and C1[1] != C2[1]:
        a1 = (C2[1] - C1[1]) / (C2[0] - C1[0])
        b1 = C1[1] - a1 * C1[0]
        
        if abs(a1 * G[0] + b1 - G[1]) > 1e-10:
            a2 = -1 / a1
            b2 = G[1] - a2 * G[0]
            
            p1 = (b2 - b1) / (a1 - a2)
            p2 = p1 * a1 + b1
            return np.array([p1, p2])
        else:
            return G.copy()
    
    if C1[1] == C2[1]:
        return np.array([G[0], C1[1]])
    
    if C1[0] == C2[0]:
        return np.array([C1[0], G[1]])
    
    return G.copy()

def find_edge(edge, ele):
    """
    Find edges that belong to a given triangle.
    
    Args:
        edge (numpy.ndarray): Edge connectivity array
        ele (numpy.ndarray): Triangle vertices (1-based indexing)
    
    Returns:
        list: Indices of edges in the triangle
    """
    m = edge.shape[0]
    V = []
    
    for i in range(m):
        n1 = edge[i, 0]
        n2 = edge[i, 1]
        
        if n1 in ele and n2 in ele:
            V.append(i)
    
    return V

def other_tri_num(i, DEB, FIN, ele):
    """
    Find the other triangle sharing an edge.
    
    Args:
        i (int): Current triangle index
        DEB, FIN (int): Edge endpoints (1-based)
        ele (numpy.ndarray): Element connectivity array
    
    Returns:
        int: Index of the other triangle, or 0 if not found
    """
    m = ele.shape[0]
    T = 0
    j = 0
    
    while T == 0 and j < m:
        if j != i:
            nodes = ele[j, :]
            if DEB in nodes and FIN in nodes:
                T = j + 1  # Convert to 1-based indexing
        j += 1
    
    return T

def is_k(edge_number, center, edge, node):
    """
    Determine if a triangle is on the left side of an edge.
    
    Args:
        edge_number (int): Edge index
        center (numpy.ndarray): Triangle center
        edge (numpy.ndarray): Edge connectivity array
        node (numpy.ndarray): Node coordinates array
    
    Returns:
        bool: True if triangle is on the left side
    """
    DEB = edge[edge_number, 0] - 1  # Convert to 0-based
    FIN = edge[edge_number, 1] - 1
    
    X_DEB = node[DEB, 0]
    Y_DEB = node[DEB, 1]
    X_FIN = node[FIN, 0]
    Y_FIN = node[FIN, 1]
    X_center = center[0]
    Y_center = center[1]
    
    if X_DEB != X_FIN and Y_DEB != Y_FIN:
        a = (Y_DEB - Y_FIN) / (X_DEB - X_FIN)
        b = Y_DEB - a * X_DEB
        
        if X_DEB < X_FIN and Y_DEB > Y_FIN:
            return a * X_center + b < Y_center
        elif X_DEB < X_FIN and Y_DEB < Y_FIN:
            return a * X_center + b < Y_center
        elif X_DEB > X_FIN and Y_DEB > Y_FIN:
            return a * X_center + b > Y_center
        elif X_DEB > X_FIN and Y_DEB < Y_FIN:
            return a * X_center + b > Y_center
    
    if X_DEB == X_FIN:
        if Y_DEB > Y_FIN:
            return X_center > X_DEB
        else:
            return X_center < X_DEB
    
    if Y_DEB == Y_FIN:
        if X_DEB > X_FIN:
            return Y_center < Y_DEB
        else:
            return Y_center > Y_DEB
    
    return False

def intersection(p1d1, p2d1, p1d2, p2d2):
    """
    Calculate the intersection point of two lines.
    
    Args:
        p1d1, p2d1 (numpy.ndarray): First line endpoints
        p1d2, p2d2 (numpy.ndarray): Second line endpoints
    
    Returns:
        numpy.ndarray: Intersection point
    """
    if (p1d1[0] != p2d1[0] and p1d1[1] != p2d1[1] and 
        p1d2[0] != p2d2[0] and p1d2[1] != p2d2[1]):
        
        a1 = (p2d1[1] - p1d1[1]) / (p2d1[0] - p1d1[0])
        b1 = p1d1[1] - p1d1[0] * a1
        
        a2 = (p2d2[1] - p1d2[1]) / (p2d2[0] - p1d2[0])
        b2 = p1d2[1] - p1d2[0] * a2
        
        if abs(a1 - a2) > 1e-10:
            x = (b2 - b1) / (a1 - a2)
            return np.array([x, a1 * x + b1])
        else:
            return np.array([np.inf, np.inf])
    
    if (p1d1[0] == p2d1[0] and p1d1[1] != p2d1[1] and 
        p1d2[0] != p2d2[0] and p1d2[1] != p2d2[1]):
        a2 = (p2d2[1] - p1d2[1]) / (p2d2[0] - p1d2[0])
        b2 = p1d2[1] - p1d2[0] * a2
        return np.array([p1d1[0], a2 * p1d1[0] + b2])
    
    if (p1d1[0] != p2d1[0] and p1d1[1] == p2d1[1] and 
        p1d2[0] != p2d2[0] and p1d2[1] != p2d2[1]):
        a2 = (p2d2[1] - p1d2[1]) / (p2d2[0] - p1d2[0])
        b2 = p1d2[1] - p1d2[0] * a2
        return np.array([(p1d1[1] - b2) / a2, p1d1[1]])
    
    if (p1d1[0] != p2d1[0] and p1d1[1] != p2d1[1] and 
        p1d2[0] == p2d2[0] and p1d2[1] != p2d2[1]):
        a1 = (p2d1[1] - p1d1[1]) / (p2d1[0] - p1d1[0])
        b1 = p1d1[1] - p1d1[0] * a1
        return np.array([p1d2[0], a1 * p1d2[0] + b1])
    
    if (p1d1[0] != p2d1[0] and p1d1[1] != p2d1[1] and 
        p1d2[0] != p2d2[0] and p1d2[1] == p2d2[1]):
        a1 = (p2d1[1] - p1d1[1]) / (p2d1[0] - p1d1[0])
        b1 = p1d1[1] - p1d1[0] * a1
        return np.array([(p1d2[1] - b1) / a1, p1d2[1]])
    
    if (p1d1[0] == p2d1[0] and p1d1[1] != p2d1[1] and 
        p1d2[0] != p2d2[0] and p1d2[1] == p2d2[1]):
        return np.array([p1d1[0], p1d2[1]])
    
    if (p1d1[0] != p2d1[0] and p1d1[1] == p2d1[1] and 
        p1d2[0] == p2d2[0] and p1d2[1] != p2d2[1]):
        return np.array([p1d2[0], p1d1[1]])
    
    # Check if lines are parallel
    if abs(p1d1[0] - p2d1[0]) > 1e-10 and abs(p1d2[0] - p2d2[0]) > 1e-10:
        slope1 = (p1d1[1] - p2d1[1]) / (p1d1[0] - p2d1[0])
        slope2 = (p1d2[1] - p2d2[1]) / (p1d2[0] - p2d2[0])
        if abs(slope1 - slope2) < 1e-10:
            return np.array([np.inf, np.inf])
    
    return np.array([np.inf, np.inf]) 