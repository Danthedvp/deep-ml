import numpy as np

def oddness(value, readings):
    readings = np.asarray(readings)
    mid = np.median(readings)
    Mad = np.median(np.abs(readings - mid))
    if (Mad == 0): 
        return 0.0
    return 0.6745 * (value - mid) / Mad