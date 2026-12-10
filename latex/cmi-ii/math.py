import numpy as np

def db_to_lin(db):
    """
    Covert Db to linear amplitude
    """
    return 10**(db/float(20))

def lin_to_db(lin):
    """
    Covert linear amplitude to Db
    """
    return 20*np.log10(lin)

def hz_to_mel(freq_hz):
    """
    Convert frequency in Hz to MEL scale
    The MEL scale approximates how humans perceive pitch
    """
    return 2595 * np.log10(1 + freq_hz / 700)

def mel_to_hz(mel):
    """
    Convert MEL scale back to Hz
    """
    return 700 * (10**(mel / 2595) - 1)
