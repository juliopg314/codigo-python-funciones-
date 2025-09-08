import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-10, 10, 200)
plt.title("Función exponencial")
plt.plot(x, np.exp(x), color='Red', label='$exp(x)$')
plt.xlabel("x")
plt.ylabel("f(x)")

plt.annotate('Asintota', xy=(-5,0), xytext=(0,10000), arrowprops=dict(facecolor='black', width=0.5, headwidth=4))
plt.axhline(0, color='orange')
#plt.axvline(0, color='black')

plt.legend()
plt.grid()
plt.show()
