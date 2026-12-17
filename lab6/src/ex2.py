import numpy as np
import matplotlib.pyplot as plt

x = np.random.uniform(size=100)

# print(len(x))
# print(x)

fig, axs = plt.subplots(4)

for i in range(4):
    axs[i].plot(x)
    x = np.convolve(x,x)
    # axs[i].set_ylim([-10,10])


plt.tight_layout()
plt.show()

fig, axs = plt.subplots(4)

x2 = np.concatenate([np.ones(20), np.zeros(100)])

for i in range(4):
    axs[i].plot(x2)
    x2 = np.convolve(x2, x2)
    # axs[i].set_ylim([-10,10])


plt.tight_layout()
plt.show()