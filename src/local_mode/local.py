##
## EPITECH PROJECT, 2026
## Interstonar
## File description:
## local
##

from src.global_mode.body import CelestialBody
from src.utils import normalize
import numpy as np

EPSILON = 0.1       # Distance required to intersects with an object
MAX_SDF = 1000.0    # Max sdf allowed bedore being considered out of scene.

def printHeader(rock: CelestialBody, bodies: list):
    print(rock)

    for body in bodies:
        print(body)

def checkResult(minSdf: float, name: str) -> bool:

    if minSdf <= EPSILON:
        print(f"\nResult: Intersection with {name}")
        return True
    elif minSdf > MAX_SDF:
        print(f"\nResult: Out of scene")
        return True
    return False

def printStep(step: int, rock: CelestialBody):
    print(f"Step {step}: ({rock.position[0]:.2f}, {rock.position[1]:.2f}, {rock.position[2]:.2f})")

def computeSdf(rock: CelestialBody, bodies: list) -> tuple[float, str]:
    sdfList = [(body.sdf(rock.position), body.name) for body in bodies]
    return min(sdfList)

# utiliser numpy type
def simulate(rock: CelestialBody, direction: np.ndarray, bodies: list, delta: int):
    print()
    direction = normalize(direction)

    for i in range(1, delta + 1):
        minSdf, shapeName = computeSdf(rock, bodies)

        rock.position = rock.position + (direction * minSdf)

        printStep(i, rock)
        if checkResult(minSdf, shapeName):
            return

    print("\nResult: Steps limit reached")
    return 0

def local_simulation(rock: CelestialBody, direction: np.ndarray, bodies: list, delta: int):
    printHeader(rock, bodies)
    simulate(rock, direction, bodies, delta)
    return 0