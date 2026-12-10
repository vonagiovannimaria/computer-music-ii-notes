import pdb
import sys,os
import numpy as np
import matplotlib.pyplot as plt

sys.path.append('..')
sys.path.append(os.path.join('..', 'smslat'))

from smslat.functions.zpfft       import zpfft
from smslat.functions.peak_detect import peak_detect
from smslat.objects.peak          import Peak
from smslat.objects.sound         import Sound

SOUND_PATH = os.path.join('..', 'smslat', 'test', 'fixtures')
sound = Sound(os.path.join(SOUND_PATH, 'gurgle.wav'))

wsize  = 1023
lwsize = 4096
binsize = float(sound.sr)/float(wsize)
offset = 10000
sfrag  = sound.samples[offset:offset+wsize]
frame_time = 0 # non è rilevante qui
threshold = -55

dft, freqs = zpfft(sfrag, wsize=wsize, lwsize=lwsize, win=np.hanning, sr=sound.sr)
dft_in_db = 20*np.log10(dft)

dpeaks = peak_detect(dft, threshold, sound.sr, frame_time)
cpeaks = peak_detect(dft, threshold, sound.sr, frame_time, binsz=binsize, wtype=np.hanning, clean=True)

ddots_x = [p.frequency() for p in dpeaks]
ddots_y = [p.amplitude() for p in dpeaks]
cdots_x = [p.frequency() for p in cpeaks]
cdots_y = [p.amplitude() for p in cpeaks]
thresh_fun = np.ones(len(freqs)) * threshold

plt.figure(1, figsize=(20, 14))
plt.plot(freqs, dft_in_db, markersize=2)
plt.plot(freqs, thresh_fun, 'g', linestyle='dashed')
plt.plot(ddots_x, ddots_y, 'r*', markersize=20)
plt.plot(cdots_x, cdots_y, 'b*', markersize=14)
plt.axis([0, 20000, None, None])
plt.show()
