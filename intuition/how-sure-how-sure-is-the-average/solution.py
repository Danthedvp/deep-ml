import numpy as np

def wobble_of_average(spread, n):
    spread = np.asarray(spread)
    return spread / (n ** 0.5)

