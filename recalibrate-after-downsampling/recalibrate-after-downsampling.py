import numpy as np

def recalibrate_after_downsampling(p: list, negative_keep_rate: float) -> np.ndarray:
    """
    Returns the corrected probabilities for a model trained after keeping only a fraction of the negatives.
    """
    p = np.asarray(p)
    p_prime = (1-p)/negative_keep_rate
    q = p/(p+p_prime)
    return q
    
    pass
