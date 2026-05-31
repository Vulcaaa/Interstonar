##
## EPITECH PROJECT, 2025
## G-CNA-400-MPL-4-1-interstonar-2
## File description:
## body.py
##

from dataclasses import dataclass
import numpy as np

@dataclass
class CelestialBody:
    name: str
    position: np.ndarray
    direction: np.ndarray
    mass: float
    radius: int

    def volume(self) -> float:
        """
        Computes the volume of a spherical celestial body.

        Parameters
        ----------
        body: CelestialBody
            Celestial body with a defined radius.

        Returns
        -------
        float
            Volume of the body computed using the sphere formula:

            V = (4/3) * π * r^3
        """

        return (4 / 3) * np.pi * self.radius ** 3

    def __str__(self) -> str:
        return f"Rock thrown at the point ({self.position[0]:.2f}, {self.position[1]:.2f}, {self.position[2]:.2f}) and parallel to the vector ({self.direction[0]:.2f}, {self.direction[1]:.2f}, {self.direction[2]:.2f})"
