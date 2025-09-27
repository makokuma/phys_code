import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

#file list
files = ["orbit_1.txt", "orbit_2.txt","orbit_3.txt", "orbit_4.txt"]

#read data
trajectories = []
for fname in files:
    data = np.loadtxt(fname)
    x, y = data[:,1], data[:,2]
    trajectories.append((x, y))

frames = max(len(x) for x, y in trajectories)

#size
fig, ax = plt.subplots()
ax.set_xlim(-5, 5)
ax.set_ylim(-5, 5)
ax.set_aspect("equal", adjustable="box")


#color
colors = ["r", "b", "g", "m", "c"]
points = []
lines = []
for i, (x, y) in enumerate(trajectories):
    line, = ax.plot([], [], colors[i % len(colors)] + "-", lw=1)   #orbit
    point, = ax.plot([], [], colors[i % len(colors)] + "o", label=f"Orbit {i+1}")  #dot
    lines.append(line)
    points.append(point)

ax.legend()

def init():
    for p, l in zip(points, lines):
        p.set_data([], [])
        l.set_data([], [])
    return points + lines

def update(frame):
    for (x, y), p, l in zip(trajectories, points, lines):
        if frame < len(x):
            p.set_data(x[frame], y[frame])                #dot
            l.set_data(x[:frame+1], y[:frame+1])          #orbit
    return points + lines

#save
ani = FuncAnimation(fig, update, frames=frames, init_func=init, blit=False, interval=70)
ani.save("multi_orbit_line.gif", writer="imagemagick", fps=100)

