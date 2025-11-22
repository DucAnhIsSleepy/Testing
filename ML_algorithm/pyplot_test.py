import numpy as np
import matplotlib.pyplot as plt

#plot 1
y = np.array([4, 8, 2, 6])

plt.plot(y, 'o-.b', ms = 15, mec = 'y', mfc = 'y')

plt.xlabel("x axis")
plt.ylabel("y axis")
plt.title("Graph")
plt.grid(color = 'g', ls = '--', lw = 0.5)

plt.show()