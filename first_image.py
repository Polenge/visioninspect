import numpy as np
import matplotlib.pyplot as plt

image = np.array([
    [  0, 128, 255],
    [ 50, 200, 100],
    [255,   0,  75]
])

print("Shape:", image.shape)

plt.imshow(image, cmap="gray", vmin=0, vmax=255)
plt.show()