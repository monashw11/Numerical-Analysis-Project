import numpy as np
import matplotlib.pyplot as plt

# Lecture example: nodes (-1, 0, 1) on [-2, 2]
nodes = [-1.0, 0.0, 1.0]
a, b = -2.0, 2.0

weights = []
for i, xi in enumerate(nodes):
    basis = np.poly1d([1.0])
    for j, xj in enumerate(nodes):
        if i != j:
            basis *= np.poly1d([1.0, -xj]) / (xi - xj)
    P = np.polyint(basis)
    weights.append(P(b) - P(a))

print("Lagrange weights c0, c1, c2:", [round(w, 6) for w in weights])

# Test with f(x) = x^2 (exact = 16/3) and f(x) = x^3 (exact = 0)
I_x2 = sum(w * (xi**2) for w, xi in zip(weights, nodes))
I_x3 = sum(w * (xi**3) for w, xi in zip(weights, nodes))
print("f(x) = x^2 ->", round(I_x2, 6), "| exact =", round(16 / 3, 6))
print("f(x) = x^3 ->", round(I_x3, 6), "| exact = 0")

# Tabulated data points
x_data = [1.0, 1.5, 2.0, 2.5, 3.0]
y_data = [2.1, 3.2, 3.4, 2.8, 2.7]
data_integral = sum(
    0.5 * (x_data[i + 1] - x_data[i]) * (y_data[i] + y_data[i + 1])
    for i in range(len(x_data) - 1)
)
print("Data integral =", round(data_integral, 6))

plt.plot(x_data, y_data, "o-")
plt.fill_between(x_data, y_data, alpha=0.3)
plt.title("Integration from Data Points")
plt.show()