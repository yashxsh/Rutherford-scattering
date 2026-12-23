# Rutherford Scattering Simulation

A simple 2D numerical simulation of Rutherford (Coulomb) scattering in Python using NumPy and Matplotlib. It simulates charged particles fired at a fixed point charge at the origin using the Velocity Verlet method, plots their trajectories, and compares the numerical scattering angles with the analytical Rutherford formula.

## Files

- `code.py` – Core simulation functions (`scattering_angle` and `trajectory`) using vectorized NumPy arrays and Velocity Verlet integration.
- `trajectory.py` – Runs the simulation for 20 different impact parameters and plots the particle paths around the target charge.
- `graph.py` – Computes scattering angles for impact parameters from `-6` to `6` and compares them against the analytical solution.

## Physics & Method

Each particle starts at $x = -r_0$ with impact parameter $y = b$ and initial velocity $v_0$ along the $+x$ direction. The acceleration due to the repulsive Coulomb force is:

$$\vec{a} = \frac{k q_1 q}{m r^3} \vec{r}$$

Positions and velocities are updated using the **Velocity Verlet** algorithm with a timestep of `dt = 0.01`, and total mechanical energy ($E = \frac{1}{2}mv^2 + \frac{k q_1 q}{r}$) is tracked at each step to check energy conservation.

The numerical scattering angles are compared against the analytical Rutherford scattering angle:

$$\theta = 2 \arctan\left(\frac{k q_1 q}{m |b| v_0^2}\right)$$

## Results

### Particle Trajectories
![Particle Trajectories](trajectory_fig.png)

### Scattering Angle vs. Impact Parameter
![Scattering Angle vs Impact Parameter](angle_vs_b.png)

To plot the numerical vs. analytical scattering angle curve:

```bash
python graph.py
```
