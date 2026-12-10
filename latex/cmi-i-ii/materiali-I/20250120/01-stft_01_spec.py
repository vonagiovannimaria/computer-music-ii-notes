import pdb
#
# Con il bagaglio di conoscenze accumulato creiamo una funzione che faccia
# la giusta DFT reale e con quella organizziamo la STFT reale
#
import sys,os
sys.path.append('..')

import numpy as np
import matplotlib.pyplot as plt
from   matplotlib.colors import Colormap
import scipy.io.wavfile as siw
from   smslat.functions.zpfft import zpfft

(sr, suono) = siw.read('gurgle.wav')
#
# qui normalizziamo il segnale tra -1 e -1
#
maxamp = np.max(suono)
suono  = suono/float(maxamp)
dur = float(len(suono))/sr
#
#
#
sinc = 1/sr
offset = 0
winsize = 1023
lwinsize = 4096
hopsize = int(winsize/4.0)
stft = np.zeros((int(len(suono)/float(hopsize)), lwinsize))
freqs = None
nyq = sr/2

frame = 0
for k in range(0, len(suono)-(5*hopsize), hopsize):
    sig = suono[k:k+winsize]
    (stft[:][frame], freqs) = zpfft(sig, wsize=winsize, lwsize=lwinsize, sr=sr)
    frame += 1 

stftmax = np.max(stft)
stft /= stftmax

# for figno in range(1, 10):
#     fig = plt.figure(figno, figsize=(15, 15))
#     plt.plot(freqs, stft[:][1000+figno])
#     plt.axis([-3000, 3000, None, None])
# 
fig = plt.figure(1, figsize=(15, 15))
frames, bins = stft.shape
print(frames, bins)
plt.imshow(stft.T, origin='lower', aspect='auto', cmap='afmhot', norm='log')
fig = plt.figure(2, figsize=(15, 15))
plt.imshow(stft.T[:][int(bins/2):], origin='lower', aspect='auto', cmap='viridis', norm='log')
plt.axis([0, frames, None, None])
plt.show()
