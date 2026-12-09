import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # return np.ndarray(A.T)
    # n = len(A)
    # m = len(A[0])
    n,m = np.shape(A)
    ans = np.empty((m, n))
    for i in range (0, m):
        for j in range (0, n):
            ans[i][j] = A[j][i]
    return ans
    pass
