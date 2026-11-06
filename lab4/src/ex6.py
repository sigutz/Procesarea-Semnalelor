import numpy as np
import matplotlib.pyplot as plt
import scipy.io.wavfile as scw
import sounddevice as sdd

rate, sd_array = scw.read("./lab4/sounds/vocale.wav")

n = len(sd_array)

fereastra = n//100
pas2 = fereastra//2

col_mat = []

for ind in range(0, n-fereastra+1, pas2):
    grup = sd_array[ind: ind + fereastra]

    fft_grup = np.fft.fft(grup)

    magnitudine = np.abs(fft_grup[:pas2])
    putere = magnitudine**2
    col_mat.append(putere)

mat_puteri = np.column_stack(col_mat)

P0 = np.max(mat_puteri)

mat_spect = 10 * np.log10(mat_puteri/P0)

plt.title('P = |X|^2 și 10*log10(P/P0)')

plt.imshow(
    mat_spect,
    aspect='auto',
    origin='lower'
)

plt.xlabel('Timp - s')
plt.ylabel('Frecvență - kHz')
plt.colorbar(label='Putere - dB')

plt.savefig("./lab4/fig/ex6_lab4.pdf")
plt.show()




# sdd.play(sd_array, fs)
# sdd.wait()
