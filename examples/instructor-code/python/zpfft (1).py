import numpy as np
from   functions.rescale_factor import rescale_factor

def zpfft(sig, wsize = 511, lwsize = 1024, win = np.hanning, sr = 48000):
    """
        zpfft(sig, wsize=511, lwsize=1024, win=hanning, sr=48000):

        argomenti:
        - sig:          il segnale da analizzare
        - wsize:        la dimensione della finestra di segnale (default: 511)
        - lwsize:       la dimensione della finestra zero-padded del segnale (default: 1024)
        - win:          il tipo di finestra (default: hanning)
        - sr:           la frequenza di campionamento del segnale (default: 48000)

        sommario:
        - finestra il segnale secondo la finestra in argomento
        - costruisce la finestra larga per lo zero-padding
        - salva il segnale finestrato nel mezzo della finestra larga
        - inverte le metà della finestra larga
        - fa la discrete fourier transform
        - ritorna la discrete fourier transform appena fatta e il vettore delle frequenze di analisi
    """
    hbw = int(sr/2.0)
    sinc = 1.0/sr
    hsig = sig * win(wsize)
    lwinsize = lwsize
    largewin = np.zeros(lwinsize)
    fragdur = float(lwinsize)/sr
    zplargewin = np.zeros(len(largewin))
    hszdiff = int(lwinsize/2.0)
    largewin[hszdiff:hszdiff+wsize] = hsig
    hlwsize = int(np.round(lwinsize/2.0))
    zplargewin[0:hlwsize] = largewin[hlwsize:None]
    zplargewin[hlwsize:None]  = largewin[0:hlwsize]
    binsize = float(sr)/len(largewin)
    freqs = np.linspace(-hbw, hbw-binsize, lwinsize)
    rsc_factor = rescale_factor(win)

    dft = np.fft.fft(zplargewin, n=lwinsize)
    dft = (np.abs(dft)/wsize)*rsc_factor # compensate the loss of energy due to windowing
    dft = np.fft.fftshift(dft)

    return [dft, freqs]
