import numpy as np
import matplotlib.pyplot as plt

fs = 1_000_000  # Samplingsfrekvens
t = np.arange(0, 1, 1/fs)  # 1 sekund
signal = np.sin(2*np.pi*100e3*t) + 0.5*np.sin(2*np.pi*200e3*t)

# FFT
fft = np.fft.fftshift(np.fft.fft(signal))
freqs = np.fft.fftshift(np.fft.fftfreq(len(fft), 1/fs))
power = 20 * np.log10(np.abs(fft))

plt.plot(freqs/1e3, power)
plt.title("Simulerad RF-signal (spectrum)")
plt.xlabel("Frekvens (kHz)")
plt.ylabel("Effekt (dB)")
plt.grid()
plt.show()