##
## EPITECH PROJECT, 2025
## G-CNA-400-MPL-4-1-interstonar-2
## File description:
## global.py
##

from src.global_mode.body import CelestialBody
from src.parser.parser_utils import get_3D_vector

def parseGlobal(data) -> list:
    bodies = []

    for body in data["body"]:
        if len(body) != 5:
            raise Exception("Invalid data")

        name = body.get("name")
        mass = body.get("mass")
        radius = body.get("radius")

        pos = get_3D_vector(body.get("position"))
        dir = get_3D_vector(body.get("direction"))

        if not name or not mass or not radius:
            raise Exception("Invalid data")

        newBody = CelestialBody(
            name     = name,
            position = pos,
            direction= dir,
            mass     = mass,
            radius   = radius,
        )
        bodies.append(newBody)

    return bodies
