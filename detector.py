import numpy as np


def detect_anomaly(data):
    data = np.array(data)
    median = np.median(data)
    std = np.std(data)

    result = []
    for x in data:
        if abs(x - median) > 2 * std:
            result.append("anomaly")
        else:
            result.append("normal")

    return result
