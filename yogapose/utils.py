
import numpy as np
import math

class Config:
    # Google's MoveNet Lightning (Fastest for Edge/Web)
    # Using local or cached path if available, else TF Hub URL
    MOVENET_URL = "https://tfhub.dev/google/movenet/singlepose/lightning/4"
    # To use Thunder (more accurate, slower):
    # MOVENET_URL = "https://tfhub.dev/google/movenet/singlepose/thunder/4"
    
    INPUT_SIZE = 192 # 256 for Thunder
    CONFIDENCE_THRESHOLD = 0.3
    
    # Keypoint Indices in MoveNet
    KEYPOINT_DICT = {
        'nose': 0, 'left_eye': 1, 'right_eye': 2, 'left_ear': 3, 'right_ear': 4,
        'left_shoulder': 5, 'right_shoulder': 6, 'left_elbow': 7, 'right_elbow': 8,
        'left_wrist': 9, 'right_wrist': 10, 'left_hip': 11, 'right_hip': 12,
        'left_knee': 13, 'right_knee': 14, 'left_ankle': 15, 'right_ankle': 16
    }
    
    # Skeleton connections for drawing
    EDGES = [
        (0, 1), (0, 2), (1, 3), (2, 4), (0, 5), (0, 6), (5, 7), (7, 9),
        (6, 8), (8, 10), (5, 6), (5, 11), (6, 12), (11, 12), (11, 13),
        (13, 15), (12, 14), (14, 16)
    ]

def calculate_angle(a, b, c):
    """
    Calculates the interior angle at point 'b' (vertex) between 'a' and 'c'.
    Points are (y, x) or (x, y) - order matters for consistency, usually (y, x) from MoveNet.
    Returns angle in degrees.
    """
    a = np.array(a) # First
    b = np.array(b) # Vertex
    c = np.array(c) # End

    # Calculate vectors BA and BC
    # Note: If input is (y, x), index 0 is y, 1 is x.
    # arctan2(y, x) expects (y, x) delta.
    
    radians = np.arctan2(c[0]-b[0], c[1]-b[1]) - np.arctan2(a[0]-b[0], a[1]-b[1])
    angle = np.abs(radians * 180.0 / np.pi)
    
    if angle > 180.0:
        angle = 360 - angle
        
    return angle
