import math
import numpy as np
import matplotlib.pyplot as plt

# ---- Change only these 4 lines ----
def f(x):
    return x**2
a, b = 0, 1
exact = 1 / 3
# -----------------------------------

def sums_avg(n):
    h = (b - a) / n
    L = U = 0.0
    for i in range(n):
        xs = np.linspace(a + i * h, a + (i + 1) * h, 100)
        L += np.min(f(xs)) * h
        U += np.max(f(xs)) * h
    return 0.5 * (L + U)

def trapezoid(n):
    h = (b - a) / n
    return h * (0.5 * (f(a) + f(b)) + sum(f(a + i * h) for i in range(1, n)))

def romberg(N):
    R = [[0.0] * (N + 1) for _ in range(N + 1)]
    R[0][0] = 0.5 * (b - a) * (f(a) + f(b))
    for n in range(1, N + 1):
        h = (b - a) / (2**n)
        R[n][0] = 0.5 * R[n - 1][0] + h * sum(
            f(a + (2 * k - 1) * h) for k in range(1, 2**(n - 1) + 1)
        )
        for m in range(1, n + 1):
            R[n][m] = (4**m * R[n][m - 1] - R[n - 1][m - 1]) / (4**m - 1)
    return R[N][0], R[N][N]

def lagrange_int(nodes):
    total = 0.0
    for i, xi in enumerate(nodes):
        basis = np.poly1d([1.0])
        for j, xj in enumerate(nodes):
            if i != j:
                basis *= np.poly1d([1.0, -xj]) / (xi - xj)
        P = np.polyint(basis)
        total += (P(b) - P(a)) * f(xi)
    return total

def gauss_3pt():
    t = [-math.sqrt(0.6), 0.0, math.sqrt(0.6)]
    w = [5 / 9, 8 / 9, 5 / 9]
    mid = 0.5 * (a + b)
    half_len = 0.5 * (b - a)
    return half_len * sum(wi * f(mid + half_len * ti) for wi, ti in zip(w, t))

rec, rom = romberg(3)
results = {
    "Sums avg (n=8)": sums_avg(8),
    "Trapezoid (n=8)": trapezoid(8),
    "Recursive R(3,0)": rec,
    "Romberg R(3,3)": rom,
    "Lagrange (3 nodes)": lagrange_int([a, 0.5 * (a + b), b]),
    "Gauss (3 points)": gauss_3pt(),
}

print("Exact =", round(exact, 8))
for name, val in results.items():
    print(name, "=", round(val, 8), "| error =", abs(val - exact))

xs = np.linspace(a, b, 200)
plt.subplot(1, 2, 1)
plt.plot(xs, f(xs), "k")
plt.fill_between(xs, f(xs), alpha=0.3)
plt.title("f(x) and Area")

plt.subplot(1, 2, 2)
errors = [abs(v - exact) + 1e-17 for v in results.values()]
plt.barh(list(results.keys()), errors)
plt.xscale("log")
plt.title("Error of each method")

plt.tight_layout()
plt.show()