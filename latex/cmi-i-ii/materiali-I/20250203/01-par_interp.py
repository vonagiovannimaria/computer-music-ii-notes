import numpy as np
import matplotlib.pyplot as plt

def parabola(x, factors):
    return (factors[0]*(x**2))+(factors[1]*x)+factors[2]
#
# define the three points
#
binsz = 11
nomfrq = 1500
amps = [60, 100, 12]
A1 = (nomfrq-binsz, amps[0])
A2 = (nomfrq, amps[1])
A3 = (nomfrq+binsz, amps[2])

solutions = np.array([[A1[1], A2[1], A3[1]]]).T
Mtrx = np.array([[A1[0]**2, A1[0], 1],[A2[0]**2, A2[0], 1],[A3[0]**2, A3[0], 1]])
InvMtrx = np.linalg.inv(Mtrx)
factors = np.dot(InvMtrx, solutions)

# print(solutions.shape)
# print(Mtrx.shape)
# print(factors.shape)
print(solutions)
print(Mtrx)
print(InvMtrx)
print(factors)

x = np.linspace(A1[0]-2, A3[0]+2, 1000)
y = parabola(x, factors)
#y = (factors[0]*(x**2)) + (factors[1]*x) + factors[2]

#
# The real peak is when the derivative of the function is eq to 0,
# so: 2 a x + b = 0. So: x = -b / 2 a
#
peak_frequency = -factors[1] / (2 * factors[0])
peak_amplitude = parabola(peak_frequency, factors)
print(peak_frequency)
print(peak_amplitude)

plt.figure(1, figsize=(20, 20))
plt.stem([n[0] for n in [A1, A2, A3]], [n[1] for n in [A1, A2, A3]])
plt.plot(x, y)
plt.plot(peak_frequency, peak_amplitude, '*', markersize=16)
plt.show()
