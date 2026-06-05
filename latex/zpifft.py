import numpy as np
from   functions.rescale_factor import rescale_factor

def zpifft(spec, sr = 48000, wtype = np.hanning, zpfactor = 1):
    """
        zpifft(spec, sr = 48000, wtype = numpy.hanning, zpfactor = 1)

        inverse fast fourier transform

        arguments:
        - spec:         spectrum window to be re-synthesized
        - sr:           the sampling rate of the signal (default: 48000)
        - wtype:        window type (default: Von Hann)
        - zpfactor:     zero-padding factor (default: 1 - no zero padding)

        summary:
        - we get the spectrum and we multiply the magnitude of the spectrum by
          e^(+i2pift) where
          - f is the frequency of the bin
          - t is the time which goes from 0 to T (the window)
        - we rescale the result to compensate for losses of energy due to the
          windowing of the signal and to zero padding in the direct Fourier transform

        returns the signal in the time domain and the time domain itself
    """
    wsize = len(spec)
    binsize = float(sr)/float(wsize)
    sinc  = 1.0/float(sr)
    fragdur = sinc * wsize

    sig  = np.zeros(wsize, dtype='complex')
    frqs = np.linspace(-float(sr)/2.0, float(sr)/2.0-binsize, wsize) 
    t    = np.linspace(-fragdur/2.0, fragdur/2.0 - sinc, wsize)
    rsc_factor = rescale_factor(wtype)

    sig = np.fft.ifft(spec)
    sig = np.fft.fftshift(sig)

    rsig = np.real((sig + np.conj(sig))/2.0)     # euler's formula to recover the real signal

    return [(rsig/rsc_factor)/float(zpfactor), t]
