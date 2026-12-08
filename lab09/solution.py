import numpy as np

arr = np.array([12, 27, 19, 30])
arr[arr > 25] = 25       # маска с одним условием
fahrenheit = arr * 9 / 5 + 32


def make_hours(): # -> list[int]
    return np.arange(0, 22, 3).tolist()
def vector_report(values: list[float]): #  -> dict
    return {
        'third': values[2],
        'last': values[-1],
        'middle': values[2:6],
        'every_second': values[::2],
        'reversed': values[::-1],
        }

def change_vector(values: list[float]): # -> list[float]
    if isinstance(values, np.ndarray):
        retvector = values.copy()
        retvector[2:5] = 99
        retvector[::2] = -1
        return retvector.tolist()

def cap_above(values: list[float], limit: float):  #-> list[float]
    retvalues = np.array(values).copy()
    retvalues[retvalues > limit] = limit
    return retvalues.tolist()

def celsius_to_fahrenheit(values):
    return (np.array(values) * (9/5) + 32).tolist()
