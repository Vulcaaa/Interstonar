##
## EPITECH PROJECT, 2025
## G-CNA-400-MPL-4-1-interstonar-2
## File description:
## euler.py
##

from src.global_mode.body import CelestialBody
import numpy as np

def euler_update_method(value1: float, value2: float, delta: float) -> float:
    """
    Update a value using the Euler integration method.

    Parameters
    ----------
    value1: float
        The current value to update (position or velocity).
    value2: float
        The rate of change of the value:
        - velocity if updating position
        - acceleration if updating velocity
    delta: int
        The time step over which the update is computed.

    Returns
    -------
    float
        The updated value after applying the Euler step.

    Notes
    -------
    Euler method:
        new_value = value1 + (value2 * delta)
    """

    return value1 + (value2 * delta)

def update_body(body: CelestialBody, force: np.ndarray, delta: int):
    """
    Updates the state of a celestial body using Euler integration.

    The function updates both position and velocity (direction)
    based on the applied force and the time step.

    Parameters
    ----------
    body: CelestialBody
        The celestial body to update (modified in-place).
    force: np.ndarray
        The total force applied to the body.
    delta: int
        Time step used for the numerical integration.

    Returns
    -------
    None
        The function modifies the input body in-place.

    Notes
    -----
    The update is performed using Euler's method:

        position += velocity * dt
        velocity += acceleration * dt

    where acceleration is computed as:

        a = F / m
    """

    body.position[0] = euler_update_method(body.position[0], body.direction[0], delta)
    body.position[1] = euler_update_method(body.position[1], body.direction[1], delta)
    body.position[2] = euler_update_method(body.position[2], body.direction[2], delta)

    acceleration = force / body.mass

    body.direction[0] = euler_update_method(body.direction[0], acceleration[0], delta)
    body.direction[1] = euler_update_method(body.direction[1], acceleration[1], delta)
    body.direction[2] = euler_update_method(body.direction[2], acceleration[2], delta)
