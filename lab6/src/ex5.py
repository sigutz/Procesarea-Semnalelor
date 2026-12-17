import numpy as np
import matplotlib.pyplot as plt

def f_sin(t):
    return np.sin(2*np.pi*100*t)

def fer_drept(Nw):
    return np.ones(Nw)

def fer_hanning(Nw):
    n = np.arange(Nw)
    return 0.5 * (1 - np.cos(2 * np.pi * n / Nw))


Nw = 200
fs = 2000
t = np.arange(Nw) / fs
x = f_sin(t)

x_drept = x * fer_drept(Nw)
x_hann = x * fer_hanning(Nw)

fig, axs = plt.subplots(2)

axs[0].plot(t, x_drept, label="semnal cu fereastra")
axs[0].plot(t, fer_drept(Nw), "--", label="fereastra")
axs[0].set_title("Fereastra dreptunghiulara")


axs[1].plot(t, x_hann, label="semnal cu fereastra")
axs[1].plot(t, fer_hanning(Nw), "--", label="fereastra")
axs[1].set_title("Fereastra Hanning")

plt.tight_layout()
plt.savefig("./lab6/fig/ex5.pdf")
plt.show()

