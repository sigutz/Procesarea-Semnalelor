import numpy as np
import matplotlib.pyplot as plt
import time

vec_f = [2**x for x in range(7, 14)]

def FFT (x):
    n = len(x)
    if n == 1:
        return [x[0]]
    
    X = np.zeros(n, dtype=complex)
    x_even = FFT(x[0::2])
    x_odd = FFT(x[1::2])

    for m in range (n//2):
        X[m] = x_even[m] + np.exp(-2j*np.pi*m/n)*x_odd[m]
        X[m+n//2] = x_even[m] - np.exp(-2j*np.pi*m/n)*x_odd[m]

    return X

def DFT(x):
    n = len(x)
    F = np.array([[np.exp(-2j*np.pi*k*m/n) for k in range(n)] for m in range(n)])
    X = F @ x
    return X


def semn(t):
    return np.sin(2*np.pi*5*t) + np.cos(2*np.pi*20*t) + np.sin(2*np.pi*49*t) + np.sin(2*np.pi*33*t)

timp_DFT = []
timp_FFT = []
timp_np_FFT = []


for n in vec_f:
    print(n)
    axa = np.linspace(0, 1, n, endpoint=False)
    x = semn(axa)

    start = time.time()
    X1 = DFT(x)
    fin = time.time()
    print(X1)


    timp_DFT.append(fin-start)

    start = time.time()
    X2 = FFT(x)
    fin = time.time()
    print(X2)

    timp_FFT.append(fin-start)

    start = time.time()
    X3 = np.fft.fft(x)
    fin = time.time()

    timp_np_FFT.append(fin-start)

fig, ax = plt.subplots(2)
ax[0].plot(vec_f, timp_DFT, color = "blue")
ax[0].plot(vec_f, timp_FFT, color = "red")
ax[0].plot(vec_f, timp_np_FFT, color = "green")


ax[1].plot(vec_f, timp_FFT, color = "red")
ax[1].plot(vec_f, timp_np_FFT, color = "green")

plt.show()
plt.savefig("./lab4/fig/ex1_lab4.pdf")  


