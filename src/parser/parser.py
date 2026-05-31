##
## EPITECH PROJECT, 2025
## G-CNA-400-MPL-4-1-interstonar-2
## File description:
## parser.py
##

from src.parser.parser_global import parseGlobal
from src.parser.parser_local import parseLocal
import numpy as np
import tomllib
import sys

def printUsage():
    filePath = './usage.txt'

    try:
        with open(filePath, 'r') as file:
            fileLines = file.readlines()

            for line in fileLines:
                print(line, end="")
    except FileNotFoundError:
        print(f"File '{filePath}' not found")

def check_delta(argv, mode):
    i = 3
    delta = 1000
    is_delta = False

    if argv[i].startswith("--delta="):
        delta = int(argv[i].split("=")[1])
        is_delta = True
        i += 1
    elif argv[i] == "-d":
        if i + 1 >= len(argv):
            raise Exception("Missing value for -d.")
        else:
            delta = int(argv[i + 1])
            is_delta = True
            i += 2

    if mode == "--local" and is_delta:
        raise Exception(F"Delta is invalid in mode: {mode}.")

    return delta, i

def parseArgs():
    argv = sys.argv

    # Usage
    if len(argv) >= 2 and argv[1] in ("-h", "--help"):
        printUsage()
        sys.exit(0)

    # First check of arguments number
    if len(argv) < 9:
        raise Exception(F"Not enough arguments. {len(argv)}")

    # Check the mode: --global or --local
    mode = argv[1]
    if mode not in ("--global", "--local"):
        raise Exception(F"Invalid mode: {mode}.")

    # Check of filepath extension (toml)
    filePath = argv[2]
    if not filePath.endswith(".toml"):
        raise Exception(F"Filepath isn't a '.toml': {filePath}.")

    # Check delta
    delta, i = check_delta(argv, mode)
    
    # Second check of arguments number
    if len(argv) - i < 6:
        raise Exception(F"Not enough arguments.")
    elif len(argv) - i > 6:
        raise Exception(F"Too many argument(s).")

    pos = np.array([float(argv[-6]), float(argv[-5]), float(argv[-4])])
    dir = np.array([float(argv[-3]), float(argv[-2]), float(argv[-1])])
    
    return mode, filePath, delta, pos, dir

def parseConfig(mode: str, filePath: str) -> list:
    try:
        with open(filePath, "rb") as f:
            data = tomllib.load(f)
    except FileNotFoundError:
        raise Exception(f"File '{filePath}' not found")

    try:
        if mode == "--global":
            return parseGlobal(data)
        elif mode == "--local":
            return parseLocal(data)
        else:
            raise Exception(F"Invalid mode: {mode}.")
        
    except Exception as e:
        raise Exception(F"{e} for '{filePath}'")
