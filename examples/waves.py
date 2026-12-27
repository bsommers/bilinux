"""Plot the interference pattern of two coherent point sources."""
import matplotlib.pyplot as plt
import numpy as np

x, y = np.meshgrid(np.linspace(-6, 6, 960), np.linspace(-4, 4, 640))
r1 = np.hypot(x - 2.2, y)
r2 = np.hypot(x + 2.2, y)
field = np.cos(9 * r1) + np.cos(9 * r2)
fig, ax = plt.subplots(figsize=(8, 5.6), facecolor="#0b1020")
ax.set_facecolor("#0b1020")
ax.contour(x, y, field, levels=[-1.5, -0.8, 0.8, 1.5],
           colors=["#b89bff", "#7766cc", "#269797", "#69f5cd"], linewidths=0.9)
ax.set_title("Two-source interference", color="white", loc="left", pad=16)
ax.set_aspect("equal")
ax.tick_params(colors="#b1bbd0")
for spine in ax.spines.values():
    spine.set_color("#394663")
fig.tight_layout(pad=2)
fig.savefig("waves.png", dpi=120)
