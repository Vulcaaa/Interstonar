##
## EPITECH PROJECT, 2025
## G-CNA-400-MPL-4-1-interstonar-2
## File description:
## utils.py
##

import numpy as np

def norm(vect: np.ndarray):
    x = vect[0] ** 2
    y = vect[1] ** 2
    z = vect[2] ** 2

    return (x + y + z) ** 0.5

def normalize(vect: np.ndarray):
    m = norm(vect)
    return np.array([vect[0] / m, vect[1] / m, vect[2] / m])

def distance(pos1: np.ndarray, pos2: np.ndarray) -> float:
    """
    Computes the Euclidean distance between two 3D positions.

    Parameters
    ----------
    pos1: np.ndarray
        First position in 3D space.
    pos2: ndarray
        Second position in 3D space

    Returns
    -------
    float
        The Euclidean distance between pos1 and pos2.

    Notes
    -----
    The distance is computed as the norm of the difference vector:

        d = ||pos1 - pos2||
    """

    if len(pos1) != 3 or len(pos2) != 3:
        raise Exception("Error: not a 3D vector")

    new_pos = np.array(pos1 - pos2)
    return norm(new_pos)
