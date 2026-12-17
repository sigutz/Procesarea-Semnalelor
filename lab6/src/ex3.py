import numpy as np
import time
rng = np.random.default_rng()

n = rng.integers(2, 100)

print(n)

p = np.array(rng.integers(1, n, size=n))

print(p)

q = rng.integers(1, n, size=n)
print(q)

t_start = time.time()
r_direct = np.zeros(2 * n - 1, dtype=np.int64)
for i in range(n):
    for j in range(n):
        r_direct[i + j] += p[i] * q[j]
t_fin = time.time()

print(r_direct)
print(t_fin-t_start)

q = np.append(q, np.zeros(n-1))
p = np.append(p, np.zeros(n-    1))

t_start = time.time()
P = np.fft.fft(p)
Q = np.fft.fft(q)

r_fft = np.rint(np.real(np.fft.ifft(P*Q))).astype(np.int64)
t_fin = time.time()


print(r_fft)
print(t_fin-t_start)