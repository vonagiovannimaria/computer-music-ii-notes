import numpy as np

def dct_ii(sig):
    """
    Type-II Discrete Cosine Transform
    Used to decorrelate the filter bank energies
    """
    N = len(sig)
    n = np.arange(N)
    k = np.arange(N).reshape(-1, 1)
    
    # DCT-II basis
    basis = np.cos(np.pi * k * (2*n + 1) / (2 * N))
    
    # Apply scaling
    basis[0, :] *= np.sqrt(1/N)
    basis[1:, :] *= np.sqrt(2/N)
    
    return basis @ sig

def idct(sig):
    """
    Inverse DCT
    """
    N = len(sig)
    n = np.arange(N).reshape(-1, 1)
    k = np.arange(N)
    
    # Inverse DCT basis
    basis = np.cos(np.pi * n * (2*k + 1) / (2 * N))
    
    # Apply scaling
    basis[:, 0]  *= np.sqrt(1/N)
    basis[:, 1:] *= np.sqrt(2/N)
    
    return basis @ sig

