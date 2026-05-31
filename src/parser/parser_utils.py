##
## EPITECH PROJECT, 2025
## G-CNA-400-MPL-4-1-interstonar-2
## File description:
## parser_utils.py
##

import numpy as np

def convert_to_float(nb):
    if isinstance(nb, float):
        return nb
    elif isinstance(nb, int):
        return float(nb)
    raise Exception("Not a number")

def get_3D_vector(vect):
    if len(vect) != 3:
        raise Exception("Invalid data")

    x = vect["x"]
    y = vect["y"]
    z = vect["z"]

    x = convert_to_float(x)
    y = convert_to_float(y)
    z = convert_to_float(z)

    return np.array([x, y, z])
