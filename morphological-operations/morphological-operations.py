import numpy as np
def morphological_op(image: list, kernel: list, operation: str) -> list:
    """
    Returns the eroded or dilated binary image.
    """
    # Write code here
    image = np.asarray(image)
    kernel = np.asarray(kernel)
    n, m = image.shape
    kh, kw = kernel.shape
    padded = np.pad(image, pad_width=((kh//2, kh//2), (kw//2, kw//2)))
    ero = np.ones((n, m))
    dil = np.zeros((n, m))
    tx = []
    ty = []
    for i in range (kh):
        for j in range (kw):
            if kernel[i][j]==1:
                tx.append(i)
                ty.append(j)

    n_p, m_p = padded.shape
    lx = 0
    for i in range (n):
        ly = 0
        for j in range (m):
            for k in range (len(tx)):
                # print(padded[i+tx[k]][j+ty[k]])
                if padded[i+tx[k]][j+ty[k]]==1:
                    dil[lx][ly]=1
                else:
                    ero[lx][ly]=0
            ly += 1
        lx += 1

    if operation=="dilate":
        return dil
    else:
        return ero
    pass