import numpy as np

good_part = np.array([180, 180, 180, 180, 180])
bad_part  = np.array([180, 180,  40, 180, 180])

print("Good part average:", good_part.mean())
print("Bad part average:", bad_part.mean())

threshold = 150

if good_part.mean() < threshold:
    print("Good part: REJECT")
else:
    print("Good part: PASS")

if bad_part.mean() < threshold:
    print("Bad part: REJECT")
else:
    print("Bad part: PASS")