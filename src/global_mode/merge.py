##
## EPITECH PROJECT, 2025
## G-CNA-400-MPL-4-1-interstonar-2
## File description:
## merge.py
##

from src.global_mode.body import CelestialBody
from src.global_mode.compute import distance
from typing import List
import numpy as np

def weighted_mean(value1: float, velocity1: float,
                  value2: float, velocity2: float) -> float:
    """
    Computes the weighted mean of two values using their associated weights.

    Parameters
    ----------
    value1: float
        First value.
    velocity1: float
        Weight associated with the first value.
    value2: float
        Second value.
    velocity2: float
        Weight associated with the second value.

    Returns
    -------
    float
        The weighted mean of the two values.
    """
    
    num = (value1 * velocity1) + (value2 * velocity2)
    den = velocity1 + velocity2

    if den == 0:
        return 0

    return num / den

def merge_bodies_position(body1: CelestialBody, body2: CelestialBody) -> np.ndarray:
    """
    Computes the merged position of two celestial bodies using a weighted mean.
    The weights used are the direction components of each body.

    Parameters
    ----------
    body1: CelestialBody
        First celestial body.
    body2: CelestialBody
        Second celestial body.

    Returns
    -------
    np.ndarray
        The resulting merged position as a weighted average of both positions.
    """

    newX = weighted_mean(body1.position[0], body1.direction[0],
                         body2.position[0], body2.direction[0])
    
    newY = weighted_mean(body1.position[1], body1.direction[1],
                         body2.position[1], body2.direction[1])
    
    newZ = weighted_mean(body1.position[2], body1.direction[2],
                         body2.position[2], body2.direction[2])
    
    return np.array([newX, newY, newZ])

def merge_bodies_velocity(body1: CelestialBody, body2: CelestialBody) -> np.ndarray:
    """
    Computes the merged velocity of two celestial bodies using a mass-weighted mean.

    Parameters
    ----------
    body1: CelestialBody
        First celestial body.
    body2: CelestialBody
        Second celestial body.

    Returns
    -------
    np.ndarray
        The resulting velocity after merging both bodies.
    """
    
    newX = weighted_mean(body1.direction[0], body1.mass,
                         body2.direction[0], body2.mass)
    
    newY = weighted_mean(body1.direction[1], body1.mass,
                         body2.direction[1], body2.mass)
    
    newZ = weighted_mean(body1.direction[2], body1.mass,
                         body2.direction[2], body2.mass)
    
    return np.array([newX, newY, newZ])

def merge_bodies(body1: CelestialBody, body2: CelestialBody):
    name = body1.name + "-" + body2.name
    
    position = merge_bodies_position(body1, body2)
    velocity = merge_bodies_velocity(body1, body2)
    
    mass = body1.mass + body2.mass

    volume = body1.volume() + body2.volume()
    radius = ((3 * volume) / (4 * np.pi)) ** (1/3)

    return CelestialBody(name, position, velocity, mass, radius)

def handle_merge(bodies: List[CelestialBody]):
    merged = []
    removed = set()

    for i in range(len(bodies)):
        for j in range(i + 1, len(bodies)):
            if distance(bodies[i].position, bodies[j].position) <= \
               bodies[i].radius + bodies[j].radius:
                merged.append(merge_bodies(bodies[i], bodies[j]))
                removed.add(bodies[i].name)
                removed.add(bodies[j].name)

    new_bodies = []
    for body in bodies:
        if body.name not in removed:
            new_bodies.append(body)

    return new_bodies + merged
