import numpy as np
import matplotlib.pyplot as plt

fs = 1000

axa = np.linspace(0,1,fs)

f = 7

def f_sin(t):
    return np.sin(2*np.pi*f*t)

x = f_sin(axa)
y = np.empty(len(x), dtype=complex)


plt.subplot(121)
plt.plot(axa, x)


plt.subplot(122)

for k in range (len(x)):
    y[k] = x[k]*np.exp(-2j*np.pi*axa[k])

plt.plot(y.real, y.imag)

plt.grid(True)
plt.axis('equal')
plt.xlim(-1, 1)
plt.ylim(-1, 1)


plt.savefig("./lab3/fig/lab3_ex2_a.pdf")
plt.show()

omega = [3,5,7,11]
fig, axs = plt.subplots(2,2)


for w in range(len(omega)):
    c = w%2
    l = w//2

    for k in range (len(x)):
        y[k] = x[k]*np.exp(-2j*np.pi*omega[w]*axa[k])

    distanta = np.abs(y)
    axs[l][c].scatter(y.real, y.imag, c=distanta, cmap='viridis', s=3)
    axs[l][c].set_title(f"Omega = {omega[w]}")
    axs[l][c].grid(True)
    axs[l][c].set_xlim(-1, 1)
    axs[l][c].set_ylim(-1, 1)
    axs[l][c].set_aspect("equal")


plt.tight_layout()
plt.savefig(f"./lab3/fig/lab3_ex2_b.pdf")
plt.show()

omega = 11
y = x*np.exp(-2j*np.pi*omega*axa)
sdistanta = np.abs(y)

fig, (axst, axdr) = plt.subplots(1,2)

for k in range (0, len(x), 20):
    axst.scatter(axa[:k], x[:k], c=distanta[:k], cmap='viridis', s=3)
    axst.plot(axa[k], x[k], 'ro')
    
    axst.grid(True)
    axst.set_xlim(0, 1)
    axst.set_ylim(-1, 1)
    axst.set_aspect("equal")

    axdr.scatter(y.real[:k], y.imag[:k], c=distanta[:k], cmap='viridis', s=3)
    axdr.plot(y.real[k], y.imag[k], 'ro')
    
    axdr.grid(True)
    axdr.set_xlim(-1, 1)
    axdr.set_ylim(-1, 1)
    axdr.set_aspect("equal")

    plt.pause(0.01)

plt.savefig("./lab4/fig/lab3_ex2_c.pdf")
plt.show()