import numpy as np
from   functions.zpfft         import zpfft
from   functions.nifft         import nifft

def power_cepstrum(sig, sr = 48000, win = 1023, lwin = 4096, wtype = np.hanning):
    """
        power_cepstrum(sig, sr = 48000, win = 1023, lwin = 4096, wtype = numpy.hanning)

        calculates the power cepstrum of a signal

        Arguments:

        * sig: input signal
        * sr:  sample rate (default: 48000)
        * win: size of the inner window - should be odd (default: 1023)
        * lwin: size of the outer zero-padded window - should be >= win, power-of-two (default: 4096)
        * wtype: window type (default: Von Hann)

        summary:
        - Cp = |F⁻¹{log(|F{f(t)}|²)}|², where:
          - f(t) is the signal
          - F is the Fourier transform
          - F⁻¹ is the inverse Fourier transform

        returns the power cepstrum of the signal and the quefrency space vector
    """
    #
    # Fourier decomposition
    #
    (spec, f) = zpfft(sig, wsize = win, lwsize = lwin, sr = sr, win=wtype) # scomposizone complessa
    #
    # squared absolute value (magnitude) of the spectrum (power spectrum)
    #
    power_spec = np.abs(spec)**2.0
    #
    # natural logarithm of the power spectrum
    #
    eps = 1e-12 # we add a very small constant to avoid log(0)
    log_power_spec = np.log(power_spec + eps)
    #
    # cepstrum (squared absolute value of the inverse Fourier transform of the log power spec
    #
    (ilogspec, quefrencies) = nifft(log_power_spec)
    cepstrum = np.abs(ilogspec)**2.0

    # normalize the output
    cepstrum = cepstrum / len(cepstrum)  # Normalize by FFT length

    return (cepstrum, quefrencies)
