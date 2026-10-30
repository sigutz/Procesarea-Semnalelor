import math
import numpy as np
import matplotlib.pyplot as plt

n = 8

F =[]


for m in range (n):
    lin = []
    for k in range (n):
        lin.append(np.exp(-2j*np.pi*m*k/n))
    F.append(lin)

F = np.array(F)

fig, axs = plt.subplots(n)

for k in range(n):
    axs[k].plot(range(n), F[k].real)
    axs[k].plot(range(n), F[k].imag, "--")

plt.show()

plt.savefig("./lab3/fig/lab3_ex1.pdf")

print(np.allclose(F.conj().T @ F, n * np.eye(n)))
