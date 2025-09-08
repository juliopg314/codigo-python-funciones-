import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np

def softmax(x):
    expx = np.exp(x - np.max(x))
    return expx / expx.sum()

x = np.linspace(-10, 10, 200)

# Definimos una figura que contendrá 2 gráficas en un arreglo de 2x1:
fig2 = plt.figure(tight_layout=True)
gs2 = gridspec.GridSpec(2, 1)

ax = fig2.add_subplot(gs2[0, 0])
ax.set_title("Función softmax")
ax.plot(x, softmax(x), color='orange', label='$softmax(x)$')
ax.set_ylabel('$f(x)$')
ax.set_xlabel('$x$')
ax.legend()
ax.grid()

ax = fig2.add_subplot(gs2[1, 0])
ax.set_title("Función softmax a 2 elementos")
ax.plot(x, [softmax(np.array([0, i]))[1] for i in x],
        color='royalblue', label='$softmax(x)$')
ax.set_ylabel('$f(x)$')
ax.set_xlabel('$x$')
ax.legend()
ax.grid()

fig2.align_labels()
plt.show()
