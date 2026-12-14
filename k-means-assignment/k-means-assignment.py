import numpy as np
def k_means_assignment(points: list, centroids: list) -> list:
    """
    Returns the nearest-centroid index for every point.
    """
    # Write code here
    points = np.asarray(points)
    centroids = np.asarray(centroids)
    ans = []
    for i in range (len(points)):
        dist = [np.linalg.norm(points[i] - centroids[j]) for j in range (len(centroids))]
        ans.append(np.argmin(dist))
    return ans
    pass