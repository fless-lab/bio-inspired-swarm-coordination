# Bio-Inspired Swarm Coordination Simulator (Boids Algorithm)

A Python-based simulation demonstrating dynamic self-organization (Flocking/Boids) and coordinated engagement (Threat Encircling) for distributed systems. This forms the **Coordination Layer** (the "Brain") of a future Counter-UAS (C-UAS) Sensor Swarm.

## Key Features

  * **Decentralized Logic:** Implements the classic **Boids algorithm** (Separation, Alignment, Cohesion) to achieve stable, organic movement.
  * **Dynamic State Change:** Agents transition seamlessly from a passive **Patrol State** (flocking) to an active **Engagement State** (threat pursuit).
  * **Encircling Strategy:** When a threat is detected, the swarm coordinates to "encircle" the target, demonstrating resource allocation and collective decision-making.
  * **Visualization:** Real-time 2D visualization using `Pygame` for easy debugging and demonstration.

## Live Demonstration

The GIF below illustrates the logic: agents (blue) patrol, a threat (red dot) appears, and the closest agents transition to the Engagement State (orange) to converge and contain the target.

## Technology Stack

| Component | Technology | Role in Project |
| :--- | :--- | :--- |
| **Language** | Python 3.x | Core programming language. |
| **Visualization** | `Pygame` | Used for real-time 2D graphics and visual debugging. |
| **Mathematics** | `NumPy` | Vector operations for calculating steering forces (cohesion, separation, etc.). |

## Installation and Setup

1.  **Clone the Repository:**
    ```bash
    git clone https://github.com/fless-lab/bio-inspired-swarm-coordination.git
    cd bio-inspired-swarm-coordination
    ```
2.  **Install Dependencies:**
    ```bash
    pip install pygame numpy
    ```
3.  **Run the Simulation:**
    ```bash
    python main.py
    ```

## Core Algorithm Logic

The swarm operates using the rules of **Boids**, adapted for counter-threat operations:

| Rule Name | Mathematical Goal | Translation to C-UAS System (Real-World) |
| :--- | :--- | :--- |
| **Separation** | Avoid colliding with nearest neighbors. | **Resource Avoidance:** Prevents multiple nodes from redundantly performing the same task (e.g., two nodes should not attempt to be the leader for a single threat). |
| **Alignment** | Steer towards the average heading of local neighbors. | **Strategic Consensus:** Ensures neighboring nodes quickly adopt the same tactical decision (e.g., switching to the same countermeasure mode). |
| **Cohesion** | Steer towards the center of mass of local neighbors. | **Target Designation:** Directs agents to focus and converge their efforts on the calculated threat position. |

### Engagement Override

When a threat is within an agent's sensory range, the **Engagement Force** (steer towards the target) takes precedence over the standard **Cohesion** force, but **Separation** remains active to prevent stacking.

## Next Steps (Path to Final Project)

This simulation will be transferred to C++ and optimized using the **ARM CMSIS-DSP** library for deployment on the **STM32H7** microcontroller fleet.

The next phase involves integrating this coordination logic with:

1.  **TinyML RF Classification** (The "Eye")
2.  **Federated Learning** (The "Adaptation")
3.  **DSP Waveform Generation** (The "Fist")

-----

*Developed by Abdou-Raouf ATARMLA for Your MEng Electronics & Embedded Systems/2025.*