import numpy as np
import matplotlib.pyplot as plt


# 1. Define the function
def f(x):
    return x**2


# 2. Define Trapezoidal Rule
def trapezoidal_rule(f, a, b, n):

    h = (b - a) / n

    x = np.linspace(a, b, n + 1)
    y = f(x)

    T = h * (0.5*y[0] + np.sum(y[1:-1]) + 0.5*y[-1])

    return T, x, y


# 3. Calculate the integral
a, b, n = 0, 1, 4

T, xs, ys = trapezoidal_rule(f, a, b, n)

exact_value = 1/3 

actual_error = abs(exact_value - T)

print("NUMERICAL INTEGRATION")
print("---------------------")
print(f"Approximate Integral = {T:.8f}")
print(f"Exact Integral       = {exact_value:.8f}")
print(f"Actual Error         = {actual_error:.8f}")


# 4. Calculate Error Bound
max_f2 = 2

h = (b - a) / n

error_bound = ((b - a) / 12) * h**2 * max_f2

print(f"Error Bound          = {error_bound:.8f}")


# 5. Plot the function and trapezoids
x_fine = np.linspace(a, b, 200)

plt.figure(figsize=(9, 5))

plt.plot(x_fine, f(x_fine), "k",
         label="Original Function")

plt.plot(xs, ys, "o-", color="orange",
         label="Trapezoidal Approximation")

plt.fill_between(xs, ys, alpha=0.25,
                 color="orange")

plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Trapezoidal Rule")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.show()
