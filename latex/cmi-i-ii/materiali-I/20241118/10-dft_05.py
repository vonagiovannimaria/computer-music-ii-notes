import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(-10, 10, 100)
f = np.linspace(-10,9.9, 200)

freq=1.02
z = np.e**(freq*2*np.pi*1j*t)

dft = np.zeros(len(f))
b = 0
for freq in f:
    a = np.e**(-2*np.pi*freq*1j*t)
    mul = a * z
    dft[b] = np.sum(mul) / len(t)
    b = b+1

plt.stem(f, dft)
plt.axis([-3, 3, -0.5, 1.2])
plt.show()
