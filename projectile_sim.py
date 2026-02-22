import numpy as np
import matplotlib.pyplot as plt

# Constants
g = 9.81  # gravity (m/s^2)

# Initial conditions
v0 = 20          # initial velocity (m/s)
angle_deg = 45   # launch angle in degrees

# Convert angle to radians
angle = np.radians(angle_deg)

# Time of flight formula
t_flight = (2 * v0 * np.sin(angle)) / g

# Create time array
t = np.linspace(0, t_flight, 100)

# Equations of motion
x = v0 * np.cos(angle) * t
y = v0 * np.sin(angle) * t - 0.5 * g * t**2

# Plot
plt.plot(x, y)
plt.xlabel("Distance (m)")
plt.ylabel("Height (m)")
plt.title("Projectile Motion")
plt.show()






