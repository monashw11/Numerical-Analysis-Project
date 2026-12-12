import numpy as np
import matplotlib.pyplot as plt

nodes = [-1, 0, 1]
a, b = -2, 2

weights = []
basis_functions = []

for i, xi in enumerate(nodes):
    basis = np.poly1d([1.0])

    for j, xj in enumerate(nodes):
        if i != j:
            basis *= np.poly1d([1, -xj]) / (xi - xj)

    basis_functions.append(basis)

    P = np.polyint(basis)
    weights.append(P(b) - P(a))

print("Lagrange Weights:", weights)

x = np.linspace(a, b, 200)

plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)

for i, basis in enumerate(basis_functions):
    plt.plot(x, basis(x), label=f"L{i}(x)")

plt.scatter(nodes, [1, 1, 1], label="Nodes")
plt.axhline(0)
plt.title("Lagrange Basis Polynomials")
plt.xlabel("x")
plt.ylabel("L(x)")
plt.legend()
plt.grid()

plt.subplot(1, 2, 2)

plt.bar(["c0", "c1", "c2"], weights)
plt.title("Calculated Lagrange Weights")
plt.ylabel("Weight")
plt.grid(axis="y")

plt.tight_layout()
plt.show()