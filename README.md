# Numerical Integration — From Upper & Lower Sums to Gauss Quadrature

A comprehensive Numerical Methods project presenting the mathematical foundations, error analysis, Python implementations, and an interactive browser-based visualization studio for definite and improper numerical integration.

---

## Team `E'29` — Project Contributors

| # | Full Name |
|---|---|
| 1 | **Mona Gamal Elshahawy** |
| 2 | **Maryam Ahmed Motawea** |
| 3 | **Shrouk Amr Abduallah** |
| 4 | **Mohamed Elsayed Ayad** |
| 5 | **Eyad Hany Ahmed** |

---

## Repository Overview

This repository contains the complete academic deliverables for our Numerical Integration project:

1. **Lecture Presentation (`Numerical Integration Presentation.pptx`)**
   * A complete 34-slide presentation covering theoretical derivations, geometric interpretations, truncation error bounds, engineering applications (motion, mechanics, electricity, fluid flow), and comparative benchmarks.
2. **Numerical Integration Python Implementations**
   * Modular Python scripts implementing every method covered in the presentation, including discrete data integration and improper integral transformations.
3. **Interactive Visualization Studio (`methods' visualization.html`)**
   * A standalone, ready-to-run web application built with HTML5 Canvas and KaTeX that animates each numerical method step-by-step alongside real-time error metrics and mathematical formulas.
4. **Team Roster Card (`team members.jpg`)**
   * Visual title card listing the `E'29` team members.

---

## Covered Numerical Integration Methods

| # | Method Name | Script Reference | Mathematical Principle & Key Highlights |
|---|---|---|---|
| 1 | **Upper & Lower Riemann Sums** | `sums.py` | Partitions $[a, b]$ into $n$ subintervals to bound the exact integral ($L \le I \le U$) using minimum ($m_i$) and maximum ($M_i$) values, estimating $I \approx \frac{L+U}{2}$ with error bound $\frac{U-L}{2}$. |
| 2 | **Composite Trapezoidal Rule** | `trapezoid.py` | Approximates the curve with piece-wise linear segments ($O(h^2)$ accuracy) and computes theoretical error bounds via $|E_T| \le \frac{b-a}{12}h^2 \max|f''(x)|$. |
| 3 | **Tabulated Data Integration** | `trapezoid_ex.py` | Evaluates definite integrals directly from discrete or unequally spaced experimental measurements $(x_i, y_i)$ without requiring an explicit analytical function. |
| 4 | **Recursive Trapezoid & Romberg Integration** | `romberg.py` | Reuses previous grid evaluations by halving $h$ recursively and applies Richardson Extrapolation $R(n, m)$ to eliminate leading $O(h^{2m})$ error terms. |
| 5 | **Lagrange Interpolation Quadrature** | `lagrange_ex.py` | Constructs Lagrange basis polynomials $L_i(x) = \prod_{j \neq i}\frac{x-x_j}{x_i-x_j}$ and integrates them analytically to derive exact quadrature weights $c_i = \int_a^b L_i(x)\,dx$. |
| 6 | **Gauss-Legendre Quadrature** | `gauss.py` | Selects optimal Legendre polynomial roots ($t_i$) and weights ($w_i$) mapped from $[-1, 1]$ to $[a, b]$, achieving exact integration for polynomials up to degree $2n - 1$. |
| 7 | **Improper Integrals Transformation** | `improper.py` | Handles infinite integration limits ($\int_a^{\infty} f(x)\,dx$) using the variable substitution $x = \frac{1}{t}$, transforming the domain into $\int_0^{1/a} \frac{1}{t^2}f\!\left(\frac{1}{t}\right)dt$ before applying Trapezoidal or Gauss-Legendre rules. |
| 8 | **Comprehensive Method Benchmark** | `full_program.py` | Evaluates and compares accuracy, absolute error, and function-evaluation efficiency across all methods on $\int_0^{\pi/2} \sin(x)\,dx = 1$. |

---

## Getting Started & Usage

### 1. Launch the Interactive Visualization Studio
No installation or server setup is required:
1. Download or clone this repository to your local machine.
2. Open **`methods' visualization.html`** in any modern web browser (Google Chrome, Microsoft Edge, Firefox, or Safari).
3. Use the interactive controls or keyboard shortcuts to explore the algorithms:
   * `Space` — Play / Pause live animation
   * `←` / `→` — Step backward or forward through subintervals and iterations
   * `R` — Replay current method from formula derivation
   * `1` – `7` — Switch directly between visualization modules

### 2. Run the Python Implementations
Ensure Python 3 and the required scientific computing libraries are installed:
```bash
pip install numpy matplotlib
```
Execute any method script from your terminal:
```bash
python sums.py
python trapezoid.py
python romberg.py
python lagrange_ex.py
python gauss.py
python improper.py
python full_program.py
```

---

## Summary of Key Findings

* **Discrete / Experimental Data:** The Composite Trapezoidal Rule is ideal when working with measured data points or unequal step sizes.
* **Smooth Functions Requiring High Precision:** Romberg Integration achieves rapid convergence by reusing prior evaluations and extrapolating out truncation errors.
* **Expensive Function Evaluations:** Gauss-Legendre Quadrature delivers maximum polynomial accuracy ($2n - 1$) using minimal sample points.
* **Infinite Domains:** Applying the $x = 1/t$ substitution converts improper integrals into bounded intervals solvable with standard quadrature rules.
* ### 1. Interactive Visualization Studio
* **Live Studio Link:** [Launch Numerical Integration Visual Studio](https://monashw11.github.io/Numerical-Analysis-Project/methods'%20visualization.html)
* Open the live link above in your browser, or open **`methods' visualization.html`** locally in any modern web browser (Chrome, Edge, Firefox, Safari) with no installation required[cite: 1, 6, 7].
* **Interactive Controls:** Play/Pause, Next/Prev Step, Replay, Speed adjustment, Clean Stage toggle, and Fullscreen mode.
* **Keyboard Shortcuts:** `Space` (Play/Pause) · `← / →` (Prev/Next Step) · `R` (Replay) · `1–7` (Switch Tabs).
