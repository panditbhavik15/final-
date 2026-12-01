"""Numerical methods used by the NMLT (2BTBS301) answer key.

Every worked number in Numerical_Methods_Laplace_2BTBS301_Question_Bank_Answer_Key.md
comes from these routines, so each answer is an executed result rather than a copied one.
Conventions follow the university papers: tables of iterations, 4-figure y values, and
"correct to k decimals" meaning two successive approximations agree to k decimals.
"""
import math
from fractions import Fraction
F = Fraction


# --------------------------------------------------------------- unit 1: roots
def bisection(f, a, b, tol=1e-4, maxit=60):
    """Return (root, rows). Rows are the a, b, mid, f(mid) table the exam wants."""
    fa, fb = f(a), f(b)
    assert fa * fb < 0, "bisection needs a sign change on [a, b]"
    rows, prev = [], None
    for _ in range(maxit):
        m = (a + b) / 2.0
        fm = f(m)
        rows.append((a, b, m, fm))
        if prev is not None and abs(m - prev) < tol:
            return m, rows
        if fa * fm < 0:
            b, fb = m, fm
        else:
            a, fa = m, fm
        prev = m
    return (a + b) / 2.0, rows


def false_position(f, a, b, tol=1e-5, maxit=80):
    rows, prev = [], None
    fa, fb = f(a), f(b)
    assert fa * fb < 0, "false position needs a sign change on [a, b]"
    for _ in range(maxit):
        x = (a * fb - b * fa) / (fb - fa)
        fx = f(x)
        rows.append((a, b, fa, fb, x, fx))
        if prev is not None and abs(x - prev) < tol:
            return x, rows
        if fa * fx < 0:
            b, fb = x, fx
        else:
            a, fa = x, fx
        prev = x
    return x, rows


def secant(f, x0, x1, tol=1e-6, maxit=40):
    rows = []
    f0, f1 = f(x0), f(x1)
    for _ in range(maxit):
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        rows.append((x0, x1, f0, f1, x2))
        if abs(x2 - x1) < tol:
            return x2, rows
        x0, f0, x1, f1 = x1, f1, x2, f(x2)
    return x1, rows


def newton(f, df, x0, tol=1e-7, maxit=40):
    rows = []
    x = x0
    for _ in range(maxit):
        fx, dfx = f(x), df(x)
        xn = x - fx / dfx
        rows.append((x, fx, dfx, xn))
        if abs(xn - x) < tol:
            return xn, rows
        x = xn
    return x, rows


def newton_kth_root(N, k, x0=None, tol=1e-9, maxit=40):
    """x = N^(1/k) through x_{n+1} = ((k-1)x_n + N/x_n^(k-1)) / k, the NR result."""
    if x0 is None:
        x0 = N / k if N > 1 else 1.0
    rows, x = [], x0
    for _ in range(maxit):
        xn = ((k - 1) * x + N / x ** (k - 1)) / k
        rows.append((x, xn))
        if abs(xn - x) < tol:
            return xn, rows
        x = xn
    return x, rows


def newton_reciprocal_power(N, k, x0, tol=1e-9, maxit=40):
    """1/N^(1/k) through x_{n+1} = x_n (k+1 - N x_n^k)/k, the NR result for x^-k = N."""
    rows, x = [], x0
    for _ in range(maxit):
        xn = x * (k + 1 - N * x ** k) / k
        rows.append((x, xn))
        if abs(xn - x) < tol:
            return xn, rows
        x = xn
    return x, rows


def newton_reciprocal(N, x0, tol=1e-12, maxit=40):
    """1/N through x_{n+1} = x_n (2 - N x_n)."""
    rows, x = [], x0
    for _ in range(maxit):
        xn = x * (2 - N * x)
        rows.append((x, xn))
        if abs(xn - x) < tol:
            return xn, rows
        x = xn
    return x, rows


# --------------------------------------------------------- unit 2: interpolation
def forward_table(xs, ys):
    """Return the difference rows: rows[k] holds Delta^k y values."""
    d = [list(ys)]
    while len(d[-1]) > 1:
        d.append([d[-1][i + 1] - d[-1][i] for i in range(len(d[-1]) - 1)])
    return d


def backward_table(xs, ys):
    """Backward-difference table written the way the papers lay it out (nabla at the end)."""
    d = [list(ys)]
    while len(d[-1]) > 1:
        d.append([d[-1][i] - d[-1][i - 1] for i in range(1, len(d[-1]))])
    return d


def binom(u, k):
    """Generalised binomial coefficient u(u-1)...(u-k+1)/k!."""
    p = 1.0
    for i in range(k):
        p *= (u - i)
    return p / math.factorial(k)


def binom_b(p, k):
    """p(p+1)...(p+k-1)/k! used by Newton's backward formula."""
    q = 1.0
    for i in range(k):
        q *= (p + i)
    return q / math.factorial(k)


def newton_forward(xs, ys, x):
    d = forward_table(xs, ys)
    h = xs[1] - xs[0]
    u = (x - xs[0]) / h
    total, terms = ys[0], [("u=%f" % u, 1.0, ys[0])]
    lead = [row[0] for row in d]
    for k in range(1, len(lead)):
        c = binom(u, k) * lead[k]
        total += c
    return total, d, u


def newton_backward(xs, ys, x):
    d = forward_table(xs, ys)          # same magnitudes, read from the last entry
    h = xs[1] - xs[0]
    p = (x - xs[-1]) / h
    # nabla^k y_n is the last element of the k-th forward-difference row
    lead_last = [row[-1] for row in d]
    total = lead_last[0]
    for k in range(1, len(lead_last)):
        total += binom_b(p, k) * lead_last[k]
    return total, d, p


def divided_table(xs, ys):
    """Return (diagonal coefficients, full table) for Newton's divided differences."""
    n = len(xs)
    f = [[0.0] * n for _ in range(n)]
    for i in range(n):
        f[i][0] = ys[i]
    for j in range(1, n):
        for i in range(n - j):
            f[i][j] = (f[i + 1][j - 1] - f[i][j - 1]) / (xs[i + j] - xs[i])
    return [f[0][j] for j in range(n)], f


def newton_divided(xs, ys, x):
    coef, table = divided_table(xs, ys)
    total, prod = coef[0], 1.0
    for k in range(1, len(coef)):
        prod *= (x - xs[k - 1])
        total += coef[k] * prod
    return total, coef, table


def lagrange(xs, ys, x):
    """Return (value, list of per-node terms) so the working can be shown."""
    n, total, terms = len(xs), 0.0, []
    for i in range(n):
        w = 1.0
        for j in range(n):
            if j != i:
                w *= (x - xs[j]) / (xs[i] - xs[j])
        terms.append((xs[i], ys[i], w, w * ys[i]))
        total += w * ys[i]
    return total, terms


def stirling(xs, ys, x):
    """Stirling's central formula. Needs an odd number of equally spaced rows."""
    n = len(xs)
    assert n % 2 == 1, "Stirling needs a middle row"
    h = xs[1] - xs[0]
    m = n // 2
    u = (x - xs[m]) / h
    d = forward_table(xs, ys)
    # y0 = ys[m]; Delta y_{-1} = ys[m]-ys[m-1]; Delta y_0 = ys[m+1]-ys[m]
    dy_m1 = ys[m] - ys[m - 1]
    dy_0 = ys[m + 1] - ys[m] if m + 1 < n else 0.0
    d2 = d[2][m - 1] if len(d) > 2 and m - 1 < len(d[2]) else 0.0
    total = ys[m] + u * (dy_m1 + dy_0) / 2.0 + (u ** 2 / 2.0) * d2
    if len(d) > 3:
        d3_a = d[3][m - 2] if m - 2 >= 0 and m - 2 < len(d[3]) else 0.0
        d3_b = d[3][m - 1] if m - 1 < len(d[3]) else 0.0
        total += u * (u ** 2 - 1) / 6.0 * (d3_a + d3_b) / 2.0
    if len(d) > 4:
        d4 = d[4][m - 2] if m - 2 >= 0 and m - 2 < len(d[4]) else 0.0
        total += u ** 2 * (u ** 2 - 1) / 24.0 * d4
    return total, d, u


# --------------------------------------------------- unit 3: integration and ODE
def trapezoid(f, a, b, n):
    h = (b - a) / n
    xs = [a + i * h for i in range(n + 1)]
    ys = [f(x) for x in xs]
    total = h * ((ys[0] + ys[-1]) / 2.0 + sum(ys[1:-1]))
    return total, xs, ys, h


def simpson13(f, a, b, n):
    assert n % 2 == 0, "Simpson 1/3 needs an even number of sub-intervals"
    h = (b - a) / n
    xs = [a + i * h for i in range(n + 1)]
    ys = [f(x) for x in xs]
    total = h / 3.0 * (ys[0] + ys[-1] + 4 * sum(ys[1:-1:2]) + 2 * sum(ys[2:-1:2]))
    return total, xs, ys, h


def simpson38(f, a, b, n):
    assert n % 3 == 0, "Simpson 3/8 needs a multiple of 3 sub-intervals"
    h = (b - a) / n
    xs = [a + i * h for i in range(n + 1)]
    ys = [f(x) for x in xs]
    total = 3 * h / 8.0 * (ys[0] + ys[-1] + 3 * sum(v for i, v in enumerate(ys[1:-1], 1) if i % 3) +
                           2 * sum(v for i, v in enumerate(ys[1:-1], 1) if i % 3 == 0))
    return total, xs, ys, h


def euler(f, x0, y0, x_target, h):
    rows, x, y = [], x0, y0
    while x < x_target - 1e-12:
        k = f(x, y)
        y_new = y + h * k
        rows.append((x, y, k, y_new))
        x, y = round(x + h, 10), y_new
    return y, rows


def rk4(f, x0, y0, x_target, h):
    rows, x, y = [], x0, y0
    while x < x_target - 1e-12:
        k1 = h * f(x, y)
        k2 = h * f(x + h / 2, y + k1 / 2)
        k3 = h * f(x + h / 2, y + k2 / 2)
        k4 = h * f(x + h, y + k3)
        y_new = y + (k1 + 2 * k2 + 2 * k3 + k4) / 6.0
        rows.append((x, y, k1, k2, k3, k4, y_new))
        x, y = round(x + h, 10), y_new
    return y, rows


# ------------------------------------------------------- unit 4: curve fitting
def least_square_line(xs, ys, intercept_first=True):
    """y = a + b x (intercept_first) or y = a x + b, matching how each question is worded."""
    n = len(xs)
    sx, sy = sum(xs), sum(ys)
    sxx = sum(v * v for v in xs)
    sxy = sum(a * b for a, b in zip(xs, ys))
    if intercept_first:                      # y = a + b x:  sum y = n a + b sum x
        b = (n * sxy - sx * sy) / (n * sxx - sx * sx)
        a = (sy - b * sx) / n
        return a, b, {"n": n, "sx": sx, "sy": sy, "sxx": sxx, "sxy": sxy}
    a = (n * sxy - sx * sy) / (n * sxx - sx * sx)   # y = a x + b
    b = (sy - a * sx) / n
    return a, b, {"n": n, "sx": sx, "sy": sy, "sxx": sxx, "sxy": sxy}


def least_square_parabola(xs, ys):
    """Fit y = a x^2 + b x + c by solving the three normal equations exactly.

    Row k (k = 0, 1, 2) is the equation obtained by multiplying the residual by x^(2-k),
    so its right-hand side is sum(x^(2-k) y) -- that is T[2 - k], not T[k].
    Fractions keep the ill-conditioned power-sum matrix exact.
    """
    n = len(xs)
    X = [F(str(v)) for v in xs]
    Y = [F(str(v)) for v in ys]
    S = [sum(v ** k for v in X) for k in range(5)]
    T = [sum(y * v ** k for v, y in zip(X, Y)) for k in range(3)]
    M = [[S[4], S[3], S[2]],
         [S[3], S[2], S[1]],
         [S[2], S[1], F(n)]]
    R = [T[2], T[1], T[0]]
    aug = [row[:] + [R[i]] for i, row in enumerate(M)]
    for i in range(3):
        piv = aug[i][i]
        aug[i] = [v / piv for v in aug[i]]
        for j in range(3):
            if j != i:
                fac = aug[j][i]
                aug[j] = [a - fac * b for a, b in zip(aug[j], aug[i])]
    a, b, c = (aug[0][3], aug[1][3], aug[2][3])
    res = [y - (a * v * v + b * v + c) for v, y in zip(X, Y)]
    return float(a), float(b), float(c), S, T, (a, b, c)


# ------------------------------------------------------------ unit 6: probability
def C(n, r):
    return math.comb(n, r)


def frac(x, limit=10 ** 6):
    return Fraction(x).limit_denominator(limit)


def fmt(v, nd=4):
    """Fixed-point text for the log, trimming trailing zeros the way a handwritten answer does."""
    if v is None:
        return "None"
    s = "%.*f" % (nd, v)
    return s.rstrip("0").rstrip(".") if "." in s else s
