import numpy as np
import matplotlib.pyplot as plt

axa_reala = np.linspace(0,1, 20000)

fs = 100
axa_hz = np.linspace(0,1,fs, endpoint=False)

f0 = 12
k=1
def semn1(t):
    return np.sin(2*np.pi*f0*t)

def semn2(t):
    return np.sin(2*np.pi*(f0+k*fs)*t)

fig, ax = plt.subplots()

ax.plot(axa_reala, semn1(axa_reala), color = "red")
ax.plot(axa_reala, semn2(axa_reala), color = "blue")

ax.stem(axa_hz, semn1(axa_hz))
ax.stem(axa_hz, semn2(axa_hz))


ax.set_xlim([0, 0.1])

plt.savefig("./lab4/fig/ex2_lab4.pdf")
plt.show()
