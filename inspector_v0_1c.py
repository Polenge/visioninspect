import numpy as np
import matplotlib.pyplot as plt

part = np.full((10, 10), 180)
part[4:6, 4:6] = 40

print("Average:", part.mean())

threshold = 170
if part.mean() < threshold:
    print("REJECT")
else:
    print("PASS")

plt.imshow(part, cmap="gray", vmin=0, vmax=255)
plt.title("Part with defect")
plt.show()