import pdb
#
import sys,os
sys.path.append(os.path.join('..', '..', 'smslat'))

import numpy as np
import matplotlib.pyplot as plt

from functions.mel_filter_bank import mel_filter_bank
from functions.dct_ii          import dct_ii
from gens.addsyn               import addsyn

def frame_signal(signal, frame_size, hop_size):
    """
    Split signal into overlapping frames
    """
    frames = []
    for i in range(0, len(signal) - frame_size, hop_size):
        frames.append(signal[i:i + frame_size])
    return np.array(frames)

def apply_preemphasis(signal, alpha=0.97):
    """
    Apply pre-emphasis to boost high frequencies
    """
    return np.append(signal[0], signal[1:] - alpha * signal[:-1])

def compute_power_spectrum(frames, n_fft):
    """
    Compute power spectrum for each frame
    """
    # Apply Hanning window
    window = np.hanning(frames.shape[1])
    windowed_frames = frames * window
    
    # Compute FFT and power spectrum
    fft_frames = np.fft.rfft(windowed_frames, n=n_fft)
    power_spectrum = np.abs(fft_frames) ** 2
    
    return power_spectrum

def extract_mfcc(signal, sample_rate=48000, n_mfcc=13, n_fft=512, 
                 hop_length=160, n_filters=26, fmin=0, fmax=None):
    """
    Complete MFCC extraction pipeline
    """
    if fmax is None:
        fmax = sample_rate // 2
    
    # Step 1: Pre-emphasis
    emphasized_signal = apply_preemphasis(signal)
    
    # Step 2: Framing
    frame_length = n_fft
    frames = frame_signal(emphasized_signal, frame_length, hop_length)
    
    # Step 3: Power spectrum
    power_spectrum = compute_power_spectrum(frames, n_fft)
    
    # Step 4: MEL filter bank
    mel_filters, hz_edges = mel_filter_bank(sample_rate, n_fft, n_filters, fmin, fmax)
    
    # Step 5: Apply MEL filters
    mel_energies = np.dot(power_spectrum, mel_filters.T)
    
    # Step 6: Log compression (simulate human loudness perception)
    log_mel_energies = np.log(mel_energies + 1e-6)  # Add small value to avoid log(0)
    
    # Step 7: DCT to get MFCCs
    mfccs = np.array([dct_ii(frame) for frame in log_mel_energies])
    
    # Typically we keep only the first 12-13 coefficients
    return mfccs[:, :n_mfcc]

# Generate a test signal (simulating a vowel sound)
# Test our MFCC implementation
test_signal, time_line = addsyn(120)
mfccs = extract_mfcc(test_signal)

# Visualize the results
plt.figure(figsize=(15, 10))

# Plot 1: Original signal
plt.subplot(3, 2, 1)
plt.plot(test_signal[:1000])
plt.title('Original Signal (first 1000 samples)')
plt.xlabel('Samples')
plt.ylabel('Amplitude')
plt.grid(True)

# Plot 2: Power spectrum example
power_spectrum = compute_power_spectrum(
    frame_signal(apply_preemphasis(test_signal), 512, 160)[:1], 512)
freqs = np.linspace(0, 48000/2, 257)
plt.subplot(3, 2, 2)
plt.plot(freqs, power_spectrum[0])
plt.title('Power Spectrum of First Frame')
plt.xlabel('Frequency (Hz)')
plt.ylabel('Power')
plt.grid(True)

# Plot 3: MEL energies
mel_filters, _ = mel_filter_bank(48000, 512, 26)
mel_energies = np.dot(power_spectrum, mel_filters.T)
plt.subplot(3, 2, 3)
plt.plot(mel_energies[0])
plt.title('MEL Filter Bank Energies')
plt.xlabel('MEL Filter Index')
plt.ylabel('Energy')
plt.grid(True)

# Plot 4: Log MEL energies
log_mel_energies = np.log(mel_energies + 1e-6)
plt.subplot(3, 2, 4)
plt.plot(log_mel_energies[0])
plt.title('Log MEL Energies')
plt.xlabel('MEL Filter Index')
plt.ylabel('Log Energy')
plt.grid(True)

# Plot 5: MFCCs
plt.subplot(3, 2, 5)
plt.imshow(mfccs.T, aspect='auto', origin='lower', cmap='viridis')
plt.title('MFCC Features Over Time')
plt.xlabel('Frame Index')
plt.ylabel('MFCC Coefficient')
plt.colorbar()

# Plot 6: First few frames of MFCCs
plt.subplot(3, 2, 6)
for i in range(min(5, len(mfccs))):
    plt.plot(mfccs[i], label=f'Frame {i}')
plt.title('MFCCs for First Few Frames')
plt.xlabel('MFCC Coefficient Index')
plt.ylabel('Value')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()

print(f"Extracted {mfccs.shape[0]} frames with {mfccs.shape[1]} MFCC coefficients each")
