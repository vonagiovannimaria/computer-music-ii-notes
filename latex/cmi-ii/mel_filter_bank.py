import numpy as np
import matplotlib.pyplot as plt

from functions.math import hz_to_mel, mel_to_hz

def mel_filter_bank(sample_rate, wsize, n_filters=26, fmin=0, fmax=None):
    """
    Create a MEL filter bank
    - sample_rate: sampling rate of audio
    - wsize: FFT size
    - n_filters: number of MEL filters to create
    - fmin, fmax: frequency range
    """
    if fmax is None:
        fmax = sample_rate // 2
    
    # Convert frequency limits to MEL
    mel_min = hz_to_mel(fmin)
    mel_max = hz_to_mel(fmax)
    
    # Create equally spaced points in MEL scale
    mel_points = np.linspace(mel_min, mel_max, n_filters + 2)
    
    # Convert back to Hz
    hz_points = mel_to_hz(mel_points)
    
    # Convert to FFT bin indices
    fft_bins = np.floor((wsize + 1) * hz_points / sample_rate).astype(int)
    
    # Create filter bank
    filters = np.zeros((n_filters, wsize // 2 + 1))
    
    for i in range(n_filters):
        start = fft_bins[i]
        peak = fft_bins[i + 1]
        end = fft_bins[i + 2]
        
        # Rising slope
        if start != peak:
            filters[i, start:peak] = np.linspace(0, 1, peak - start)
        
        # Falling slope  
        if peak != end:
            filters[i, peak:end] = np.linspace(1, 0, end - peak)
    
    return filters, hz_points
