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
```

---

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Fano1/PlanetSimulation.git
   cd PlanetSimulation
   ```

2. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate       # On macOS/Linux
   venv\Scripts\activate          # On Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

If there is no `requirements.txt`, simply install `pygame` manually as shown above.

---

## Usage

Run the main script:

```bash
python main.py
```

A simulation window will open, displaying planets orbiting or colliding based on their initial conditions.

You can modify planetary parameters such as:
- Mass
- Position (x, y)
- Velocity (vx, vy)
- Color
- Radius

These parameters are typically defined in the `Planet` class or initialization section of the script.

---

## Configuration

Key adjustable constants:

| Parameter | Description | Default / Example |
|------------|-------------|------------------|
| `G` | Gravitational constant | 6.67428e-11 |
| `AU` | Astronomical Unit (m) | 149.6e6 * 1000 |
| `WIDTH`, `HEIGHT` | Display window dimensions | 1400 × 800 |
| `MAX_FRAMERATE` | Maximum frames per second | 60 |
| `TIME_STEP` | Simulation step duration | 1 day or 0.01 depending on scaling |

Modify these constants in the script as needed for performance or accuracy.

---

## Physics and Implementation

1. **Gravitational Force**

   The gravitational force between two bodies A and B is given by:
   ![Formula](https://latex.codecogs.com/svg.image?F=G%20\frac{m_A%20m_B}{r^2})


   where:
   - \( G \) is the gravitational constant
   - \( m_A \) and \( m_B \) are the masses of the bodies
   - \( r \) is the distance between them

2. **Acceleration and Motion**

   Acceleration is computed for each body from the net force exerted by all others:

   \[
   a = \frac{F}{m}
   \]

   Positions and velocities are updated using basic numerical integration:

   ```python
   vx += ax * dt
   vy += ay * dt
   x += vx * dt
   y += vy * dt
   ```

3. **Collision Handling**

   When the distance between two planets is less than the sum of their radii, a collision occurs.  
   Depending on implementation, one or both bodies may be removed or merged.

4. **Visualization**

   `pygame` is used to render each body as a circle at its computed position.  
   Coordinates are converted from astronomical units to screen pixels using scaling factors.

---

## Extending the Simulation

This project can be expanded with the following features:

- Add orbital trails or trajectory paths
- Include a zoom or camera control system
- Add a user interface for runtime parameter adjustments
- Implement momentum-based collision merging
- Export simulation data for analysis
- Introduce external forces or custom gravity laws

---

## Limitations

- Simplified 2D system (no z-axis)
- No relativistic corrections
- Numerical integration may accumulate error over time
- Collisions are treated as simple contact events
- Performance decreases with large numbers of bodies (O(n²) force calculations)

---

## License

This project is released under the **MIT License**.  
See the `LICENSE` file for details.

---

## Author

Developed by **Fano**  
GitHub: [Fano1](https://github.com/Fano1)
