import matplotlib.pyplot as plt
import numpy as np


def trapezoid(f, a, b, n):
    h = (b - a) / n
    x = a + h * np.arange(1, n)
    return h * ((f(a) + f(b)) / 2 + np.sum(f(x)))


def gauss(f, a, b, n):
    t, w = np.polynomial.legendre.leggauss(n)
    x = (b - a) / 2 * t + (a + b) / 2
    return (b - a) / 2 * np.sum(w * f(x))


def make_transformed_func(f):
    def g(t):
        t_arr = np.asarray(t, dtype=float)
        t_safe = np.where(t_arr == 0, 1e-12, t_arr)
        return f(1 / t_safe) / (t_safe ** 2)
    return g


def improper(f, a, n=16, method=trapezoid):
    g = make_transformed_func(f)
    return method(g, 0, 1 / a, n)


f = lambda x: 1 / (1 + x ** 2)
g = make_transformed_func(f)
a = 1.0
exact = np.pi / 4

print(f"exact = {exact:.8f}\n")
print("Trapezoid:")
for n in (4, 8, 16, 32):
    T = improper(f, a, n, trapezoid)
    print(f"  n={n:2d}  {T:.8f}  err={abs(T - exact):.1e}")

print("Gauss-Legendre:")
for n in (2, 3, 5):
    G = improper(f, a, n, gauss)
    print(f"  n={n:2d}  {G:.8f}  err={abs(G - exact):.1e}")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))

x_tail = np.linspace(a, 6, 400)
y_tail = f(x_tail)
ax1.plot(x_tail, y_tail, color="black", linewidth=2, label=r"$f(x) = \frac{1}{1+x^2}$")
ax1.fill_between(
    x_tail,
    y_tail,
    color="#b8f5b8",
    alpha=0.85,
    edgecolor="black",
    linewidth=0.8,
    label="Improper Area (x >= 1)",
)
ax1.set_title(r"Original Function: $\int_1^\infty \frac{dx}{1+x^2} = \frac{\pi}{4}$", fontsize=11, pad=10)
ax1.set_xlabel("x")
ax1.set_ylabel("f(x)")
ax1.set_xlim(1, 6)
ax1.set_ylim(0, max(y_tail) * 1.15)
ax1.legend(loc="upper right")

t_low, t_high = 0.0, 1.0 / a
t_fine = np.linspace(t_low, t_high, 400)
g_fine = g(t_fine)

n_trap = 4
t_nodes = np.linspace(t_low, t_high, n_trap + 1)
g_nodes = g(t_nodes)

for i in range(n_trap):
    xs = [t_nodes[i], t_nodes[i], t_nodes[i + 1], t_nodes[i + 1]]
    ys = [0, g_nodes[i], g_nodes[i + 1], 0]
    ax2.fill(
        xs,
        ys,
        facecolor="#ffd6e7",
        edgecolor="black",
        linewidth=1.0,
        alpha=0.9,
        label="Trapezoid (n=4)" if i == 0 else "",
    )

ax2.plot(t_fine, g_fine, color="black", linewidth=2, label=r"$g(t) = \frac{f(1/t)}{t^2}$")

t_gl, _ = np.polynomial.legendre.leggauss(3)
x_gl = (t_high - t_low) / 2 * t_gl + (t_high + t_low) / 2
ax2.scatter(x_gl, g(x_gl), color="#1f77b4", zorder=5, s=45, label="Gauss Nodes (n=3)")

ax2.set_title(r"Transformed Integral on $[0, 1]$", fontsize=11, pad=10)
ax2.set_xlabel("t")
ax2.set_ylabel("g(t)")
ax2.set_xlim(t_low, t_high)
ax2.set_ylim(0, max(g_fine) * 1.15)
ax2.legend(loc="lower left")

plt.tight_layout()
plt.show()