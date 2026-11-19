import numpy as np
import matplotlib.pyplot as plt

x = np.genfromtxt("./lab5/doc/Train.xls", delimiter=",")
x = np.array([m[2] for m in x[1:]])

fs = 1/3600 # se face la ora esantionul deci 1/3600s

X = np.fft.fft(x)
N = len(X)

axa_ore = np.arange(N)
fig, axs = plt.subplots(5)

axs[0].plot(axa_ore, x)
axs[0].set_xlabel("ore")
axs[0].set_ylabel("mașini")

X= abs(X/N)

axa_hz = np.linspace(0,fs,N)

axs[1].plot(axa_hz[:N//2], X[:N//2])
axs[1].set_xlabel("frecventa")

#e) are componenta continua pentru ca am vazut media semnaluilui in punctul 0

x = x - np.mean(x)
X = np.fft.fft(x)
X= abs(X/N)


axs[2].plot(axa_hz[:N//2], X[:N//2])
axs[2].set_xlabel("frecventa")

#f
top4 = sorted(X[:N//2], reverse=True)[:4]

print(*top4, sep=", ")

#g

prima_luni = 1056 # 08-10-2012

pas = 30*24 #30 zile x 24 esantioane

x_luna = x[prima_luni:prima_luni+pas]
x_luna = x_luna - np.mean(x_luna)

X_luna = np.fft.fft(x_luna)
X_luna = np.abs(X_luna/pas)

axa_hz_luna = np.linspace(0,fs,pas)

axs[3].plot(axa_hz_luna[:pas//2], X_luna[:pas//2])

#h
# metoda:
# 1. aflu ora de start uitandu-ma la minimul de trafic din noapte (pe la 3-4 dimineata) si varfurile de zi
# 2. aflu ziua saptamanii cautand tiparul de 5 zile cu trafic mare (luni-vineri) urmate de 2 zile cu trafic mic (weekend)
# 3. pentru data exacta (zi/luna/an) caut scaderi bruste de trafic in zile care ar trebui sa fie lucratoare, care ar putea fi sarbatori fixe (ex: Craciun, Revelion)
#    stiind in ce zi a saptamanii pica sarbatoarea aia pot sa deduc anul, si apoi numar inapoi orele pana la esantionul 0

# neajunsuri si factori de acuratete:
# - o scadere brusca poate sa fie de la vreme rea, un accident sau drum inchis, nu neaparat o sarbatoare
# - acelasi calendar se repeta la cativa ani, deci e greu sa fii 100% sigur de an doar din ziua saptamanii
# - acuratetea depinde de cat de lung e semnalul (daca ai macar 1 an), de zgomotul din date si de tara/zona (sarbatorile si programul de lucru difera)


# elimin frecventele mai mari decat 1/(12*3600), adica variatiile mai rapide de 12 ore (zgomotul), ca sa pastrez ciclul zilnic si saptamanal

X_filtrat = np.fft.fft(x)
frecvente = np.fft.fftfreq(N, d=3600)

prag = 1 / (12 * 3600)
X_filtrat[np.abs(frecvente) > prag] = 0

x_filtrat = np.fft.ifft(X_filtrat).real

axs[4].plot(axa_ore[prima_luni:prima_luni+pas], x[prima_luni:prima_luni+pas], alpha=0.5)
axs[4].plot(axa_ore[prima_luni:prima_luni+pas], x_filtrat[prima_luni:prima_luni+pas])
axs[4].set_xlabel("ore")
axs[4].set_ylabel("mașini")


plt.tight_layout()
plt.show()