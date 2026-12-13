import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    # Write code here
    z = np.array(x) - np.array(y)
    z = z**2
    return np.sqrt(np.sum(z))
    pass