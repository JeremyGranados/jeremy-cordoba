

import matplotlib.pyplot as plt
import numpy as np

# Curva paramétrica del corazón
t = np.linspace(0, 2 * np.pi, 1000)
x = 16 * np.sin(t) ** 3
y = (
    13 * np.cos(t)
    - 5 * np.cos(2 * t)
    - 2 * np.cos(3 * t)
    - np.cos(4 * t)
)

# Ventana y fondo oscuro
plt.figure(figsize=(7, 7), facecolor="#121214")
ax = plt.gca()
ax.set_facecolor("#121214")

# Relleno y borde del corazón
plt.fill(x, y, color="#E63946", alpha=0.95, zorder=1)
plt.plot(x, y, color="#FF6B6B", linewidth=3, zorder=2)

# Texto centrado dentro del corazón
plt.text(
    0,
    0.8,
    "Jesus",
    color="white",
    fontsize=28,
    fontweight="bold",
    ha="center",
    va="center",
    zorder=3,
)
plt.text(
    0,
    -1.8,
    "loves you.",
    color="white",
    fontsize=22,
    ha="center",
    va="center",
    zorder=3,
)

# Ocultar ejes y mostrar
plt.axis("equal")
plt.axis("off")
plt.tight_layout()
plt.show()
