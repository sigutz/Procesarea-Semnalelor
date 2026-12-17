import numpy as np
import scipy
import matplotlib.pyplot as plt
fv = [1,1.5,2,4]
axe_hz = [np.linspace(-3, 3, int(fs*6) + 1) for fs in fv ]
axa_real = np.linspace(-3,3, 100000)


def fx(t):
    return np.sinc(t)**2

def xt_2(t, t_esantioane, Ts):
    return sum(fx(tn) * np.sinc((t - tn) / Ts) for tn in t_esantioane)

fig, axs = plt.subplots(2,2)

fx_axa_real = fx(axa_real)

for i in range(4):
    ax = axs[i//2][i%2]
    Ts = 1 / fv[i]
    x_reconstruit = xt_2(axa_real, axe_hz[i], Ts)
    
    ax.set_title(f"Frecventa: {fv[i]}")
    ax.plot(axe_hz[i], fx(axe_hz[i]), color = "r")
    ax.stem(axe_hz[i], fx(axe_hz[i]))
    # axs[i//2][i%2].plot(axa_real, fx_axa_real, color = "blue", linestyle = "--")
    ax.plot(axa_real, x_reconstruit, color = "green", linestyle = "--")


plt.tight_layout()

plt.savefig("./lab6/fig/ex1.pdf")
plt.show()

