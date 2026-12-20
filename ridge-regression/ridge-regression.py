import numpy as np

def ridge_regression(X: list, y: list, lam: float) -> list:
    """
    Returns the ridge-regression weight vector.
    """
    # Write code here
    X = np.asarray(X)
    y = np.asarray(y)
    w = (X.T @ X + lam * np.identity(X.shape[1]))
    w = np.linalg.inv(w) @ X.T @ y
    return w
    pass