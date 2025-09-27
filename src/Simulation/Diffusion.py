import numpy as np
import matplotlib.pyplot as plt

# Parameters
house_length = 10  # Length of the house in meters
house_width = 10  # Width of the house in meters
num_particles = 1000  # Number of gas particles
num_steps = 1000  # Number of simulation steps
diffusion_coefficient = 0.1  # Diffusion coefficient

# Initialize particle positions
particles_x = np.random.uniform(0, house_length, num_particles)
particles_y = np.random.uniform(0, house_width, num_particles)

# Simulation loop
for step in range(num_steps):
    # Randomly move particles based on diffusion
    dx = np.random.normal(0, np.sqrt(2 * diffusion_coefficient))
    dy = np.random.normal(0, np.sqrt(2 * diffusion_coefficient))
    particles_x += dx
    particles_y += dy

    # Reflect particles at walls
    particles_x = np.clip(particles_x, 0, house_length)
    particles_y = np.clip(particles_y, 0, house_width)

# Plot final particle positions
plt.figure(figsize=(8, 6))
plt.scatter(particles_x, particles_y, s=5)
plt.xlim(0, house_length)
plt.ylim(0, house_width)
plt.title("Diffusion of Gas in a House")
plt.xlabel("House Length (m)")
plt.ylabel("House Width (m)")
plt.grid(True)
plt.show()
