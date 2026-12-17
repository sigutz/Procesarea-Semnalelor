import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as sig

date = np.genfromtxt("./lab5/doc/Train.xls", delimiter=",", skip_header=1)
count = date[:, 2]  # coloana Count

# (a) 3 zile = 72 esantioane (1 esantion/ora)
start = 10000
x = count[start:start + 72]
t = np.arange(len(x))

# (b) medie alunecatoare
plt.figure(figsize=(10, 5))
plt.plot(t, x, label="brut")
for w in [5, 9, 13, 17]:
    y = np.convolve(x, np.ones(w), "valid") / w
    plt.plot(t[w - 1:], y, label=f"w = {w}")  # 'valid' scurteaza cu w-1
plt.title("Medie alunecatoare")
plt.xlabel("Timp [ore]")
plt.ylabel("Numar vehicule")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("./lab6/fig/ex6_b.pdf")
plt.show()

# (c) frecventa de taiere
fs = 1 / 3600  # Hz
T_taiere = 6  # ore, tai variatiile mai rapide de 6h
fc = 1 / (T_taiere * 3600)
Wn = fc / (fs / 2)  # normalizat la Nyquist
print(f"fc = {fc:.3e} Hz")
print(f"Wn = {Wn:.3f}")

# (d) proiectare filtre
N = 5
rp = 5  # dB
b_butter, a_butter = sig.butter(N, Wn, btype="low")
b_cheby, a_cheby = sig.cheby1(N, rp, Wn, btype="low")

# raspuns in frecventa
w_b, h_b = sig.freqz(b_butter, a_butter)
w_c, h_c = sig.freqz(b_cheby, a_cheby)
plt.figure(figsize=(10, 5))
plt.plot(w_b / np.pi, 20 * np.log10(np.abs(h_b)), label="Butterworth")
plt.plot(w_c / np.pi, 20 * np.log10(np.abs(h_c)), label=f"Chebyshev rp={rp}")
plt.axvline(Wn, color="k", linestyle="--", label="Wn")
plt.title("Raspuns in frecventa")
plt.xlabel("Frecventa normalizata")
plt.ylabel("Amplitudine [dB]")
plt.ylim(-80, 5)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("./lab6/fig/ex6_d.pdf")
plt.show()

# (e) filtrare
# filtfilt: dus-intors, fara intarziere, dar efectul (si rp) se aplica de 2 ori
x_butter = sig.filtfilt(b_butter, a_butter, x)
x_cheby = sig.filtfilt(b_cheby, a_cheby, x)

plt.figure(figsize=(10, 5))
plt.plot(t, x, label="brut")
plt.plot(t, x_butter, label="Butterworth")
plt.plot(t, x_cheby, label=f"Chebyshev rp={rp}")
plt.title(f"Filtrare, ordin {N}")
plt.xlabel("Timp [ore]")
plt.ylabel("Numar vehicule")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("./lab6/fig/ex6_e.pdf")
plt.show()

# (f) alte ordine si alte rp
fig, axs = plt.subplots(3, 1, figsize=(10, 12))

for n_ord in [2, 5, 9]:
    b, a = sig.butter(n_ord, Wn, btype="low")
    axs[0].plot(t, sig.filtfilt(b, a, x), label=f"N = {n_ord}")
axs[0].set_title("Butterworth, ordine diferite")

for n_ord in [2, 5, 9]:
    b, a = sig.cheby1(n_ord, rp, Wn, btype="low")
    axs[1].plot(t, sig.filtfilt(b, a, x), label=f"N = {n_ord}")
axs[1].set_title(f"Chebyshev rp={rp}, ordine diferite")  # ordin par: atenuare rp la 0 Hz

for rp_i in [0.5, 1, 5, 10]:
    b, a = sig.cheby1(N, rp_i, Wn, btype="low")
    axs[2].plot(t, sig.filtfilt(b, a, x), label=f"rp = {rp_i}")
axs[2].set_title(f"Chebyshev ordin {N}, rp diferit")

for ax in axs:
    ax.plot(t, x, "k", alpha=0.3, label="brut")
    ax.set_xlabel("Timp [ore]")
    ax.set_ylabel("Numar vehicule")
    ax.legend()
    ax.grid(True)

plt.tight_layout()
plt.savefig("./lab6/fig/ex6_f.pdf")
plt.show()
