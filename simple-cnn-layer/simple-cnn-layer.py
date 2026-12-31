import numpy as np

def conv2d(x: list, W: list, b: list) -> np.ndarray:
    """
    Returns the convolved batch as a floating-point NumPy array.
    """
    # Write code here
    # print(x.shape)
    # print(W.shape)
    N, Cin, h, w = x.shape
    Cout, Cin, kh, kw = W.shape
    output = np.zeros((N, Cout, h-kh+1, w-kw+1))
    for n in range(N):
        for ch in range(Cout):
            for i in range(h-kh+1):
                for j in range(w-kw+1):
                    region = x[n, :, i:i+kh, j:j+kw]
                    output[n, ch, i, j] = np.sum(region * W[ch]) + b[ch]

    return output
    pass