##
## EPITECH PROJECT, 2026
## Interstonar
## File description:
## shape
##

from dataclasses import dataclass
from src.utils import norm
import numpy as np

@dataclass
class Shape:
    name: str
    position: np.ndarray

@dataclass
class Sphere(Shape):
    radius: float

    def __str__(self) -> str:
        return f"Sphere of radius {self.radius:.2f} at position ({self.position[0]:.2f}, {self.position[1]:.2f}, {self.position[2]:.2f})"

    def sdf(self, v: np.ndarray) -> float:
        return (norm(v - self.position)) - self.radius

@dataclass
class Cylinder(Shape):
    radius: float
    height: float | None

    def __str__(self) -> str:
        heightStr = f"height {self.height:.2f}" if self.height else f"infinite height"
        return f"Cylinder of radius {self.radius:.2f} and {heightStr} at position ({self.position[0]:.2f}, {self.position[1]:.2f}, {self.position[2]:.2f})"

    def sdf(self, v: np.ndarray) -> float:
        p = v - self.position
        radial = (p[0] ** 2 + p[1] ** 2) ** 0.5 - self.radius

        if self.height is None:
            axial = 0
        else:
            axial = max(abs(p[2]) - self.height / 2, 0)

        return (radial ** 2 + axial ** 2) ** 0.5

@dataclass
class Box(Shape):
    sides: np.ndarray

    def __str__(self) -> str:
        return f"Box of dimensions ({self.sides[0]:.2f}, {self.sides[1]:.2f}, {self.sides[2]:.2f}) at position ({self.position[0]:.2f}, {self.position[1]:.2f}, {self.position[2]:.2f})"

    def sdf(self, v: np.ndarray) -> float:
        p = v - self.position

        half = self.sides / 2
        q = np.array([abs(p[0]), abs(p[1]), abs(p[2])]) - half

        max_q = np.array([max(q[0], 0), max(q[1], 0), max(q[2], 0)])

        outside = norm(max_q)
        inside = min(max(q[0], max(q[1], q[2])), 0)

        return outside + inside

@dataclass
class Torus(Shape):
    R: float
    r: float

    def __str__(self) -> str:
        return f"Torus of inner radius {self.r:.2f} and outer radius {self.R:.2f} at position ({self.position[0]:.2f}, {self.position[1]:.2f}, {self.position[2]:.2f})"

    def sdf(self, v: np.ndarray) -> float:
        p = v - self.position

        q_x = (p[0] ** 2 + p[1] ** 2) ** 0.5 - self.R
        q   = (q_x ** 2 + p[2] ** 2) ** 0.5

        return q - self.r