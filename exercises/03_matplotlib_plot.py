import numpy as np
import matplotlib.pyplot as plt

"""
Task
- Generate a simple 2D trajectory (sine wave) and a 3D helical path
- Plot both; annotate start/end; save figures
"""

if __name__ == "__main__":
    t = np.linspace(0, 2*np.pi, 300)
    x = t
    y = np.sin(3*t)

    plt.figure(figsize=(6,3))
    plt.plot(x, y, label="sine path")
    plt.scatter([x[0], x[-1]], [y[0], y[-1]], c=["green","red"], s=40)
    plt.legend(); plt.tight_layout()
    plt.savefig("sine_2d.png", dpi=150)
    plt.close()

    # 3D helix
    from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
    z = np.linspace(0, 1, 400)
    x3 = np.cos(8*np.pi*z)
    y3 = np.sin(8*np.pi*z)

    fig = plt.figure(figsize=(4,4))
    ax = fig.add_subplot(111, projection='3d')
    ax.plot(x3, y3, z)
    ax.scatter([x3[0], x3[-1]], [y3[0], y3[-1]], [z[0], z[-1]], c=["green","red"], s=20)
    plt.tight_layout()
    plt.savefig("helix_3d.png", dpi=150)
    plt.close()
    print("Saved sine_2d.png and helix_3d.png")
