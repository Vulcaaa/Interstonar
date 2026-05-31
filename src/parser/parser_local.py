##
## EPITECH PROJECT, 2025
## G-CNA-400-MPL-4-1-interstonar-2
## File description:
## local.py
##

from src.local_mode.shape import Sphere, Cylinder, Box, Torus
from src.parser.parser_utils import get_3D_vector

def setDefaultName(nbSpheres: int, nbCylinder: int, nbBox: int, nbTorus: int, newBody):
    if newBody.name is None:
        if isinstance(newBody, Sphere):
            newBody.name = f"SPHERE_{nbSpheres}"
        elif isinstance(newBody, Cylinder):
            newBody.name = f"CYLINDER_{nbCylinder}"
        elif isinstance(newBody, Box):
            newBody.name = f"BOX_{nbBox}"
        elif isinstance(newBody, Torus):
            newBody.name = f"TORUS_{nbTorus}"
        else:
            raise Exception(F"Invalid type")

def parseLocal(data) -> list:
    bodies = []
    nbSpheres, nbCylinder, nbBox, nbTorus = 0, 0, 0, 0

    for body in data["body"]:
        args = len(body)
        if args < 2:
            raise Exception("Invalid data")

        name = body.get("name")
        type = body.get("type")
        position = get_3D_vector(body.get("position"))

        if not type:
            raise Exception("Invalid data")

        newBody = None
        if type == "sphere":
            if args < 3 or args > 4:
                raise Exception("Invalid data")
            
            radius = body.get("radius")
            if not radius:
                raise Exception("Invalid data")

            newBody = Sphere(name, position, radius)
            nbSpheres += 1
        elif type == "cylinder":
            if args < 3 or args > 5:
                raise Exception("Invalid data")

            height = body.get("height")
            radius = body.get("radius")
            if not radius:
                raise Exception("Invalid data")

            newBody = Cylinder(name, position, radius, height)
            nbCylinder += 1
        elif type == "box":
            if args < 3 or args > 4:
                raise Exception("Invalid data")

            sides = get_3D_vector(body.get("sides"))
            newBody = Box(name, position, sides)
            nbBox += 1
        elif type == "torus":
            if args < 4 or args > 5:
                raise Exception("Invalid data")

            R = body.get("inner_radius")
            r = body.get("outer_radius")
            if not r or not R or r >= R:
                raise Exception("Invalid data")

            newBody = Torus(name, position, R, r)
            nbTorus += 1
        else:
            raise Exception(F"Invalid type: {type}")
        
        setDefaultName(nbSpheres, nbCylinder, nbBox, nbTorus, newBody)
        bodies.append(newBody)

    return bodies
