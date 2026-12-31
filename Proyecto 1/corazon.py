

import matplotlib.pyplot as plt
import numpy as np


def dibujar_corazon():
    t = np.linspace(0, 2 * np.pi, 1000)
    x =  16 * np.sin(t) ** 3
    y =  (

     13 * np.cos(t)
    - 5 * np.cos(2 * t)
    - 2 * np.cos(3 * t)
    - np.cos(4 * t)
)
    plt.figure(figsize = (7, 7),  facecolor = ("red"))
    ax = plt.gca()
    ax.set_facecolor("red")