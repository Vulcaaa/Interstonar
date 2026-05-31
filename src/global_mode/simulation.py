##
## EPITECH PROJECT, 2025
## G-CNA-400-MPL-4-1-interstonar-2
## File description:
## global.py
##

from src.global_mode.body import CelestialBody
from src.global_mode.merge import handle_merge
from src.global_mode.euler import update_body
from src.global_mode.compute import *
from typing import List

MAX_STEP = 1000

def compute_bodies(bodies: List[CelestialBody], rock: CelestialBody, delta: int):
    """
    Computes and updates all celestial bodies in the system for one simulation step.

    Each body is updated based on:
    - The gravitational forces from all other bodies
    - The additional gravitational interaction with the external rock

    Parameters
    ----------
    bodies : List[CelestialBody]
        List of all celestial bodies in the simulation.
    rock : CelestialBody
        External object interacting gravitationally with the system.
    delta : int
        Time step used for numerical integration.

    Returns
    -------
    None
        Bodies are updated in-place.
    """    

    for i in range(len(bodies)):
        rock_force = compute_vector_force(bodies[i], rock)
        update_body(bodies[i], compute_force(bodies[i], bodies, i) + rock_force, delta)

def global_simulation(bodies: List[CelestialBody], rock: CelestialBody, delta: int) -> int:
    """
    Runs the full N-body simulation with an external rock object.

    The simulation:
    - Computes gravitational interactions between all bodies
    - Updates all bodies and the rock over time using Euler integration
    - Handles merging of bodies after each step
    - Detects collisions between the rock and celestial bodies
    - Prints the rock position at each timestep

    Parameters
    ----------
    bodies : List[CelestialBody]
        Initial list of celestial bodies in the system.
    rock : CelestialBody
        External object influenced by gravity.
    delta : int
        Time step for numerical integration.

    Returns
    -------
    int
        0 if the simulation ends (success or failure).

    Notes
    -----
    - A collision occurs when the distance between the rock and a body
      is less than or equal to the body's radius.
    - The simulation stops immediately upon collision (success case).
    - The simulation ends in failure if MAX_STEP is reached without collision.
    """    

    print("Rock coordinates (x y z) are:")

    print(F"t = 0: ({rock.position[0]:,.0f} {rock.position[1]:,.0f} {rock.position[2]:,.0f})")
    for i in range(1, MAX_STEP + 1):
        compute_bodies(bodies, rock, delta)
        bodies = handle_merge(bodies)

        update_body(rock, compute_force(rock, bodies, -1), delta)
        print(F"t = {i}: ({rock.position[0]:,.0f} {rock.position[1]:,.0f} {rock.position[2]:,.0f})")

        for body in bodies:
            if distance(rock.position, body.position) <= body.radius:
                print(F"Collision between rock and {body.name}")
                print("\nMission success")
                return 0

    print("\nMission failure")
    return 0
