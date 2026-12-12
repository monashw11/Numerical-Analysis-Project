import math
import matplotlib.pyplot as plt

def recursive_trapezoid_table(func, a, b, N):
    R = [[0.0] * (N + 1) for _ in range(N + 1)]
    R[0][0] = 0.5 * (b - a) * (func(a) + func(b))

    for n in range(1, N + 1):
        h = (b - a) / (2**n)
        s = sum(func(a + (2 * k - 1) * h) for k in range(1, 2**(n - 1) + 1))
        R[n][0] = 0.5 * R[n - 1][0] + h * s

        for m in range(1, n + 1):
            R[n][m] = (4**m * R[n][m - 1] - R[n - 1][m - 1]) / (4**m - 1)
    return R

# 1) Lecture example: sin(x) on [0, pi/2], compute R(3,0) and error estimate
R_sin = recursive_trapezoid_table(math.sin, 0.0, math.pi / 2, 3)
print("1) sin(x) on [0, pi/2]: R(3,0) =", round(R_sin[3][0], 6))
print("   Estimated error |R(3,0) - R(2,0)| =", round(abs(R_sin[3][0] - R_sin[2][0]), 6))

# 2) Lecture example: x^2 on [0, 1] Romberg table
R_x2 = recursive_trapezoid_table(lambda x: x**2, 0.0, 1.0, 2)
print("\n2) Romberg table for x^2 on [0, 1]:")
for n in range(3):
    print([round(R_x2[n][m], 6) for m in range(n + 1)])

plt.plot(range(3), [R_x2[n][0] for n in range(3)], "o-", label="R(n,0)")
plt.plot(range(3), [R_x2[n][n] for n in range(3)], "s-", label="R(n,n)")
plt.axhline(1 / 3, color="gray", linestyle="--", label="Exact (1/3)")
plt.title("Romberg Table for x^2 on [0, 1]")
plt.legend()
plt.show()