import numpy as np
import matplotlib.pyplot as plt

# Lecture example: integral of x^2 on [0, 1] with n = 4
def f(x):
    return x**2

a, b, n = 0, 1, 4
h = (b - a) / n

L = 0.0
U = 0.0
for i in range(n):
    x1 = a + i * h
    x2 = x1 + h
    xs = np.linspace(x1, x2, 100)
    m = np.min(f(xs))
    M = np.max(f(xs))
    L += m * h
    U += M * h
    plt.bar(x1, M, h, align="edge", color="pink", edgecolor="black")
    plt.bar(x1, m, h, align="edge", color="lightgreen", edgecolor="black")

estimate = 0.5 * (L + U)
error_bound = 0.5 * (U - L)

print("Lower sum L =", L)
print("Upper sum U =", U)
print("Integral estimate =", estimate)
print("Error <", error_bound)

xs_plot = np.linspace(a, b, 200)
plt.plot(xs_plot, f(xs_plot), "k", linewidth=2, label="f(x) = x^2")
plt.title("Lecture Example: Upper & Lower Sums on [0, 1]")
plt.legend()
plt.show()