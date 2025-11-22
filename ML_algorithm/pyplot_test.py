import numpy as np
import matplotlib.pyplot as plt

#plot 1
x = np.array([5, 10, 15, 20])
y = np.array([25, 100, 50, 75])

plt.plot(x, y, 'o-.b', ms = 15, mec = 'y', mfc = 'y')

plt.xlabel("x axis")
plt.ylabel("y axis")
plt.title("Graph")
plt.grid(color = 'g', ls = '--', lw = 0.5)

plt.show()