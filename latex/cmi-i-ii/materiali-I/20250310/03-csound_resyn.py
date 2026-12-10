import pdb
#
import sys,os
sys.path.append(os.path.join('..', 'smslat'))

import numpy as np
import matplotlib.pyplot as plt
from   matplotlib.colors import Colormap
import matplotlib as mpl

from   objects.stft            import Stft
from   objects.csounder        import Csounder

FIXTURE_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'smslat', 'test', 'fixtures'))

#
# STFT del segnale
#
winsize = 1023
lwinsize = 4096
hopsize = winsize/4.0
sin_stft  = Stft(os.path.join(FIXTURE_PATH, 'gurgle.wav'), winsize, lwinsize, hopsize, win=np.blackman)
dur = sin_stft.sound.dur()
nyq = sin_stft.sound.sr/2.0
binsize=sin_stft.sound.sr/lwinsize
#
# Peak Tracking
#
threshold = (-40.0, -90.0)                          # soglia esponenziale, in db
tolerance = 0.125                                   # un sedicesimo di tono
minimum_duration = 0.01                             # un centesimo di secondo
rw_stft  = Stft(os.path.join(FIXTURE_PATH, 'gurgle.wav'), winsize, lwinsize, hopsize)
#
# csound scoring
#
cs = Csounder(rw_stft, threshold, tolerance, min_dur=minimum_duration)
all_freqs = [pt.reference_frequency for pt in cs.peak_tracker.tracks]
lowest_freq = np.min(all_freqs)
lf_idx      = np.argmin(all_freqs)
all_psm_freqs   = [ps.min_freq() for ps in cs.peak_tracker.peak_segments]
lowest_psm_freq = np.min(all_psm_freqs)
lf_psm_idx      = np.argmin(all_psm_freqs)
print("N.di tracce: %d | N. di segmenti di picco: %d" % (len(cs.peak_tracker.tracks), len(cs.peak_tracker.peak_segments)))
print("Frequenza più bassa prima della segmentazione: %8.4f (picco n.%d)" % (lowest_freq, lf_idx))
print("Frequenza più bassa dopo  della segmentazione: %8.4f (picco n.%d)" % (lowest_psm_freq, lf_psm_idx))

score = cs.score()
with open('rw.sco', 'w') as fh:
   fh.write(score)
