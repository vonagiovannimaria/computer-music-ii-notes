import numpy as np

DEFAULT_SIZE = 1024
def rescale_factor(wtype):
    """
        rescale_factor(window_type)

        returns the rescale factor appropriate for a dft or an idft
        with windowing. Arguments are:

        * window_type: the type of window. Might be: numpy.hanning, numpy.hamming,
          numpy.blackman, numpy.bartlett, etc.
    """
    rescale_factor = float(DEFAULT_SIZE)/np.sum(wtype(DEFAULT_SIZE))

    return rescale_factor
