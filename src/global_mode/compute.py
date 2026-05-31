##
## EPITECH PROJECT, 2025
## G-CNA-400-MPL-4-1-interstonar-2
## File description:
## compute.py
##

from src.global_mode.body import CelestialBody
from src.utils import distance
from typing import List
import numpy as np

G = 6.674e-11
"""
Gravitational constant used in Newton's law of universal gravitation.
This constant defines the strength of the gravitational interaction between
two masses.

Units
-----
float
    Value expressed in m^3 · kg^-1 · s^-2.
"""

def compute_vector_force(body1: CelestialBody, body2: CelestialBody) -> np.ndarray:
    """
    Computes the gravitational force vector exerted between two celestial bodies
    using the First Newton's law of universal gravitation.

    Parameters
    ----------
    body1: CelestialBody
        The first body (the one on which the force is applied).
    body2: CelestialBody
        The second body (the one exerting the force).

    Returns
    -------
    np.ndarray
        The force vector applied to body1 due to body2. Its direction follows
        the vector from body1 to body2, and its magnitude is given by:
        F = G * (m1 * m2) / r^2.

        If both bodies are at the same position (zero distance), a zero vector
        is returned to avoid division by zero.

    Notes
    -----
    The vector form of the equation used is:

        F = G * (m1 * m2 / ||r||^3) * r

    where:
    - r is the position vector from body1 to body2
    - ||r|| is the distance between the two bodies
    - G is the gravitational constant
    """

    r = body2.position - body1.position
    dist = distance(body1.position, body2.position)

    if dist == 0:
        return np.array([0.0, 0.0, 0.0])

    num = body1.mass * body2.mass
    den = dist ** 3

    return G * (num / den) * r

def compute_force(body: CelestialBody, bodies: List[CelestialBody], idx: int) -> np.ndarray:
    """
    Computes the total gravitational force acting on a celestial body
    due to all other bodies in the system.

    Parameters
    ----------
    body : CelestialBody
        The target body on which forces are computed.
    bodies : List[CelestialBody]
        List of all celestial bodies in the system.
    idx : int
        Index of `body` inside the `bodies` list (used to exclude self-interaction).

    Returns
    -------
    np.ndarray
        The sum of all gravitational force vectors applied to the body.

    Notes
    -----
    The total force is computed as:

        F_total = Σ F(body, other_body)

    where self-interaction (j == idx) is ignored to avoid division by zero
    and non-physical behavior.
    """

    total_force = np.array([0.0, 0.0, 0.0])

    for j in range(len(bodies)):
        if (j != idx):
            total_force += compute_vector_force(body, bodies[j])

    return total_force
