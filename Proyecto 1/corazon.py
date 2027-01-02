

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

RUTA = Path("corazon.png")


def dibujar_corazon(ruta= RUTA):
    
    t = np.linspace(0, 2 * np.pi, 1000)
    x =  16 * np.sin(t) ** 3
    y =  (

     13 * np.cos(t)
    - 5 * np.cos(2 * t)
    - 2 * np.cos(3 * t)
    - np.cos(4 * t)
)
    plt.figure(figsize = (7, 7),  facecolor = ("white"))
    ax = plt.gca()
    ax.set_facecolor("white")
    plt.fill (x, y, color = "red")
    plt.plot(x, y, linewidth = 3, color= "red")
    
    plt.text (0, 0, "Jesus Loves You ", color = "white", fontsize=18, fontweight= "bold", fontname = "Arial", ha= "center", va= "center")
    
    plt.axis("equal")
    plt.axis ("off")
    plt.savefig (ruta)
    plt.show ()



if __name__== "__main__":
    dibujar_corazon (RUTA)