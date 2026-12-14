import numpy as np

def majority_classifier(y_train: list, X_test: list) -> np.ndarray:
    """
    Returns a one-dimensional NumPy array.
    """
    # Write code here
    y_train = np.asarray(y_train)
    X_test = np.asarray(X_test)
    _, counts = np.unique(y_train, return_counts=True)
    return [y_train[np.argmax(counts)] for i in range(len(X_test))]
    pass