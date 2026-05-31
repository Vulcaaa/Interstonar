# Interstonar

A space-navigation **simulator** written in **Python**, built for the **numerical analysis** module. Given a scene of celestial objects and a "rock" with an initial position and velocity, Interstonar computes its trajectory and tells you whether it reaches the goal or crashes. It has two complementary modes that exercise two different families of techniques.

## Features

- **Global mode — N-body gravitational simulation:** massive moving spheres pull on the rock; its motion is integrated step by step with **Euler integration** over a configurable time step (`--delta`). Bodies can collide and **merge**, and the simulation reports when the rock hits a body or escapes.
- **Local mode — ray marching:** the scene is made of motionless shapes described as **signed distance functions** (SDF); the rock's path is traced by **ray marching**, advancing by the distance to the nearest surface until it hits something or leaves the scene.
- **TOML scenes** — scenes are described in readable **TOML** config files (bodies/shapes, positions, masses, radii, goal), parsed into typed structures
- **Vector math with NumPy** — positions, velocities and forces are handled as vectors for clean, fast numerical code
- **Modular structure** — clear separation between parsing (`src/parser`), the global solver (`src/global_mode`) and the local solver (`src/local_mode`)

## Build

Requires Python 3 and NumPy.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install numpy
```

## Usage

```bash
./interstonar [--global | --local] CONFIG_FILE [-d TIME | --delta=TIME] Px Py Pz Vx Vy Vz
```

- `--global` / `--local` — choose the simulation mode
- `CONFIG_FILE` — TOML file describing the scene
- `-d`, `--delta` — (global only) time step used to update positions
- `Px Py Pz` — initial position of the rock
- `Vx Vy Vz` — initial velocity of the rock

Example:

```bash
./interstonar --global scene.toml -d 0.1 0 0 0 1 0 0
```

## Credits

Team project realized as part of the Epitech curriculum — **Computer Numerical Analysis** module.

- Mathys Aberkane
- Julie Vincent
