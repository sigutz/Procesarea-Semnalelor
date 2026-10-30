import numpy as np
import matplotlib.pyplot as plt

n = 200
axa = np.linspace(0,1,n, endpoint=False)

def semn(t):
    return np.sin(2*np.pi*5*t) + np.cos(2*np.pi*20*t) + np.sin(2*np.pi*49*t) + np.sin(2*np.pi*33*t)

x = semn(axa)

F = np.array([[np.exp(-2j*np.pi*k*m/n) for m in range(n)] for k in range(n)])

X = F @ x

mod_X = np.abs(X)

fig, (axst, axdr) = plt.subplots(1, 2)

axst.plot(axa, x)
axst.set_xlabel("Timp (s)")
axst.set_ylabel("x(t)")

axdr.stem(range(n), mod_X)
axdr.set_xlabel("Frecventa (Hz)")
axdr.set_ylabel("|X(w)|")

plt.tight_layout()
plt.savefig("./lab3/fig/lab3_ex3.pdf")
plt.show()