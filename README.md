# Planet Simulation

A 2D gravitational simulation written in Python that visualizes orbital motion, collisions, and interactions between celestial bodies. The project demonstrates fundamental physics principles such as Newton’s Law of Universal Gravitation and numerical integration for motion updates.

---

## Table of Contents

1. [Overview](#overview)
2. [Features](#features)
3. [Requirements](#requirements)
4. [Installation](#installation)
5. [Usage](#usage)
6. [Configuration](#configuration)
7. [Physics and Implementation](#physics-and-implementation)
8. [Extending the Simulation](#extending-the-simulation)
9. [Limitations](#limitations)
10. [License](#license)

---

## Overview

**Planet Simulation** provides a simplified model of an n-body gravitational system.  
Each object (planet or star) is affected by the gravitational force exerted by every other object in the system.  
The simulation visualizes their trajectories in real time using the `pygame` library.

---

## Features

- Real-time 2D visualization of planetary motion using `pygame`
- Physics-based orbital mechanics using Newtonian gravity
- Adjustable gravitational constant, time step, and body properties
- Collision detection and handling between bodies
- Scaled rendering based on mass or radius
- Easily extendable for adding more celestial objects

---

## Requirements

- Python 3.8 or later
- `pygame` library
- `math` (standard library)

You can install dependencies with:

```bash
pip install pygame
