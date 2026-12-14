import numpy as np
import matplotlib.pyplot as plt

part = np.full((10, 20), 180)

print("Shape:", part.shape)
print("Average:", part.mean())

plt.imshow(part, cmap="gray", vmin=0, vmax=255)
plt.title("Good part")
plt.show()