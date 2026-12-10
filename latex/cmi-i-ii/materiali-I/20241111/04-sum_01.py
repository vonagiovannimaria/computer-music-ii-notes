import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(-10, 10, 1000)


y1 = np.sin(t)
y2 = (1/2)*np.sin(2*t)
y3 = y1 + y2

plt.plot(t, y3)
plt.show()
