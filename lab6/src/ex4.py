import numpy as np
rng = np.random.default_rng()



def f(t):
    return 2*np.sin(2*np.pi*100*t)

x = np.array(rng.uniform(size = 20))

x = f(x)

d = rng.integers(1,40)

y = np.zeros(20)
for i in range(20):
    y[i] = x[(i-d)%20]

r_d = np.fft.ifft(np.conj(np.fft.fft(x))*np.fft.fft(y))

print(f"d = {d}")
print(f"r_d = {np.argmax(np.real(r_d))}")

print(np.real(r_d))
r_d2 = np.fft.ifft(np.fft.fft(y)/np.fft.fft(x))

print(f"r_d impartire = {np.argmax(np.real(r_d2))}")
print(np.real(r_d2))