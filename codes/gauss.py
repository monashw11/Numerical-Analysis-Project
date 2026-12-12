import math
import numpy as np
import matplotlib.pyplot as plt

def gauss_3pt(func, a, b):
    t = [-math.sqrt(0.6), 0.0, math.sqrt(0.6)]
    w = [5 / 9, 8 / 9, 5 / 9]
    mid = 0.5 * (a + b)
    half_len = 0.5 * (b - a)
    return half_len * sum(wi * func(mid + half_len * ti) for wi, ti in zip(w, t))

# 1) Gauss 3-point on [-2, 2] for x^2 (exact = 16/3)
res_quad = gauss_3pt(lambda x: x**2, -2, 2)
print("Gauss 3-pt on [-2, 2] for x^2 =", round(res_quad, 6), "| exact =", round(16 / 3, 6))

# 2) Improper integral: integral from 1 to inf of (1/x^2) dx using x = 1/t
# After substitution x = 1/t, integral becomes from 0 to 1 of 1 dt = 1
res_improper = gauss_3pt(lambda t: 1.0, 0.0, 1.0)
print("Improper integral of 1/x^2 on [1, inf) =", round(res_improper, 6), "| exact = 1")

xs = np.linspace(-2, 2, 200)
plt.plot(xs, xs**2, "k", label="x^2")
pts_x = [-2 * math.sqrt(0.6), 0.0, 2 * math.sqrt(0.6)]
plt.plot(pts_x, [x**2 for x in pts_x], "ro", label="Gauss nodes")
plt.legend()
plt.title("Gauss Quadrature")
plt.show()