import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here
    y = np.asarray(y)
    _, counts = np.unique(y, return_counts=True)
    counts = counts/len(y)
    counts = counts * np.log2(counts)
    return -1 * np.sum(counts)
    pass