import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0.01, 10, 100)

plt.title("Función logaritmo")
plt.plot(x, np.log(x), color='cyan', label='$ln(x)$')
plt.xlabel("x")
plt.ylabel("f(x)")

plt.annotate('Asíntota', xy=(0, -1), xytext=(6, 0.5), arrowprops=dict(facecolor='black', width=0.5, headwidth=4))
plt.axvline(0, color='orange')

plt.legend()
plt.grid()
plt.show()
