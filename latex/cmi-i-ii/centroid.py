import pdb
import numpy as np
import warnings
from   objects.stft import Stft

def centroid(stft):
    """
        centroid(stft):

        detect the centroid of the spectrum. The formula of the centroid
        is:

               ----
               \
               >    f(n)a(n)
               /
               ----
        C   = ----------------
               ----
               \
               >     a(n)
               /
               ----

        for 0 >= n < N where

        N is the total number 
        f(n) is the central frequency of the bin n
        a(n) the amplitude of the  bin n

        Arguments:

        * stft: the short time transformation function (linear real valued)

        Returns:

        the centroid function in an array
    """
    lwinsize = stft.large_winsize
    with warnings.catch_warnings():      # we avoid division by zero warnings in log calculation...
        warnings.simplefilter('ignore', RuntimeWarning)

    binsize  = float(stft.sound.sr)/lwinsize
    centroid = []

    for frame, frtime in stft.each_real_frame():
        nums = []
        dens = []
    
        for idx, mag in enumerate(frame):
            freq = (binsize*idx)+(binsize/2)   # approximate frequency
            nums.append(mag*freq)            # numerator component
            dens.append(mag)                 # denominator component
    
        centroid.append(((np.sum(nums) / np.sum(dens)), frtime))

    return centroid
