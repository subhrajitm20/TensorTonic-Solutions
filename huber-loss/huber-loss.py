import numpy as np

def huber_loss(y_true: list, y_pred: list, delta: float = 1.0) -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)
    err = np.abs(y_true - y_pred)
    huber_loss = np.where(err <= delta, 0.5*err*err, delta*err - 0.5*delta*delta)
    return np.mean(huber_loss)
    pass