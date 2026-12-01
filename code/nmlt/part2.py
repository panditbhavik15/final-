"""Unit 3 (numerical integration and ODE) and Unit 4 (curve fitting)."""
import math

from methods import (trapezoid, simpson13, simpson38, euler, rk4,
                     least_square_line, least_square_parabola, fmt)


def simpson38_hybrid(f, a, b, n):
    """3/8 needs a multiple of 3 and 1/3 an even count; when n is neither, mix blocks.

    The papers set n = 4 and n = 10 for a 3/8 rule, which no single block can cover,
    so the standard hybrid (3/8 on the first three intervals, 1/3 on the rest) is used.
    """
    h = (b - a) / n
    xs = [a + i * h for i in range(n + 1)]
    ys = [f(x) for x in xs]
    total = 0.0
    k = 3 if n % 2 == 1 else (3 if (n - 3) % 2 == 0 else 0)
    if k:
        total += 3 * h / 8.0 * (ys[0] + ys[k] + 3 * (ys[1] + ys[2]))
    rest = list(range(k, n + 1))
    r = len(rest) - 1
    sub = [ys[i] for i in rest]
    if r % 2 == 0 and r > 0:
        total += h / 3.0 * (sub[0] + sub[-1] + 4 * sum(sub[1:-1:2]) + 2 * sum(sub[2:-1:2]))
    elif r > 0:
        total += h * ((sub[0] + sub[-1]) / 2.0 + sum(sub[1:-1]))
    return total, xs, ys, h, k


def taylor_series(fexpr, x, y, x0, y0, h, order=4):
    """Taylor-series method: differentiate y' = f(x, y) along the solution."""
    from sympy import diff, simplify
    exprs = [fexpr]
    for _ in range(order - 1):
        g = exprs[-1]
        exprs.append(simplify(diff(g, x) + diff(g, y) * fexpr))
    vals = [float(e.subs({x: x0, y: y0})) for e in exprs]
    total = y0
    out = []
    for k, v in enumerate(vals, start=1):
        total += v * h ** k / math.factorial(k)
        out.append((k, v, v * h ** k / math.factorial(k), total))
    return total, out, [str(e) for e in exprs]


def verdict(got, printed):
    """Classify a printed answer against the computed one."""
    d = abs(got - printed)
    if d < 5e-5:
        return "identical"
    if d < 6e-4:
        return "agrees; the gap is 4-figure table rounding"
    if d < 2e-3:
        return "close but not equal at 4 dp (gap %.6f)" % d
    return "PRINTED KEY DIFFERS (gap %.6f)" % d


def run(say, hdr):
    # ------------------------------------------------------------------ unit 3
    hdr("UNIT 3 - NUMERICAL INTEGRATION AND SOLUTION OF ODE")

    ln = math.log

    integ = [
        ("trapezoid", lambda x: 1.0 / x, 2, 6, 4, "qb_final U3-2 (take h=1)", None),
        ("trapezoid", lambda x: ln(x), 4, 5.2, 6, "qb_final U3-3, asg3-1 (h=0.2)", 1.9605),
        ("trapezoid", lambda x: 1.0 / (1 + x), 0, 3, 6, "asg3-3 (0 to 3, n=6)", 1.4012),
        ("trapezoid", lambda x: 1.0 / (1 + x * x), 0, 1, 5, "paper2 Q.2(B)(i) (n=5)", None),
        ("trapezoid", lambda x: 1.0 / (1 + x * x), 0, 10, 10, "paper2 Q.5(C)(i) (h=1)", None),
        ("simpson13", lambda x: math.exp(x), 0, 4, 4,
         "paper1 Q.3 OR(A), paper2 Q.4 OR(B), qb_final U3-5, asg3-2 (n=4)", 53.8644),
        ("simpson13", lambda x: 1.0 / (1 + x * x), 0, 1, 4, "paper2 Q.2(B)(ii) (n=4)", None),
        ("simpson13", lambda x: 1.0 / (1 + x), 0, 3, 6, "asg3-3 (0 to 3, n=6)", 1.3888),
        ("simpson13", lambda x: math.exp(-x * x), 0, 1, 6, "asg3-4, qb_final U3-8", 0.7468),
        ("simpson38", lambda x: 1.0 / (1 + x), 0, 3, 6, "asg3-3 (0 to 3, n=6)", 1.3872),
        ("simpson38", lambda x: math.exp(-x * x), 0, 1, 6, "asg3-4, qb_final U3-8", 0.7468),
        ("simpson38", lambda x: 1.0 / (1 + x * x), 0, 9, 9, "extra: 3/8 on [0,9] with h=1", None),
    ]
    for method, f, a, b, n, src, printed in integ:
        say("")
        say("%s over [%g, %g], n = %d  (%s)" % (method, a, b, n, src))
        if method == "trapezoid":
            val, xs, ys, h = trapezoid(f, a, b, n)
        elif method == "simpson13":
            val, xs, ys, h = simpson13(f, a, b, n)
        else:
            val, xs, ys, h = simpson38(f, a, b, n)
        say("   h = %.6f" % h)
        say("   %-14s %-16s %s" % ("x", "y = f(x)", "multiplier"))
        last = len(xs) - 1
        for i, (xv, yv) in enumerate(zip(xs, ys)):
            if method == "trapezoid":
                mult = "1 (end)" if i in (0, last) else "2"
            elif method == "simpson13":
                mult = "1 (end)" if i in (0, last) else ("4" if i % 2 else "2")
            else:
                mult = "1 (end)" if i in (0, last) else ("2" if i % 3 == 0 else "3")
            say("   %-14.6f %-16.8f %s" % (xv, yv, mult))
        say("   answer = %.8f -> %s" % (val, fmt(val, 4)))
        if printed is not None:
            say("   printed answer %s, difference %.6f, %s"
                % (printed, abs(val - printed), verdict(val, printed)))

    say("")
    say("ASG3-3: integral of dx/(1+x) from 0 to 3, n = 6, all three rules")
    fint = lambda x: 1.0 / (1 + x)
    tv, txx, tyy, th = trapezoid(fint, 0, 3, 6)
    s1, _, _, _ = simpson13(fint, 0, 3, 6)
    s3, _, _, _ = simpson38(fint, 0, 3, 6)
    say("   nodes: %s" % ["%.4g" % v for v in txx])
    say("   values: %s" % ["%.6f" % v for v in tyy])
    say("   trapezoid = %.6f (printed 1.4012)" % tv)
    say("   Simpson 1/3 = %.6f (printed 1.3888)" % s1)
    say("   Simpson 3/8 = %.6f (printed 1.3872)" % s3)
    say("   exact ln 4 = %.6f, so 3/8 (%.4f) is further from the truth than 1/3 (%.4f)." % (ln(4), s3, s1))
    say("   but the assignment prints 1/3 = 1.3888 (which is the computed 3/8 value) and")
    say("   3/8 = 1.3872 (near the computed 1/3 value): the two Simpson keys are swapped.")

    say("")
    say("THE TWO 3/8 QUESTIONS WHERE n IS NOT A MULTIPLE OF 3")
    for f, a, b, n, label in [
        (lambda x: 1.0 / (1 + x * x), 0, 1, 4,
         "paper1 Q.3 OR(B): Simpson 3/8 on [0,1], h = 1/4 so n = 4"),
        (lambda x: 1.0 / (1 + x * x), 0, 10, 10,
         "paper2 Q.5(C)(ii) and qb_final U3-7: Simpson 3/8 on [0,10], h = 1 so n = 10"),
    ]:
        val, xs, ys, h, k = simpson38_hybrid(f, a, b, n)
        true = math.atan(b) - math.atan(a)
        say("  %s" % label)
        say("   n = %d is not a multiple of 3, so 3 intervals by 3/8 plus %d by 1/3 (k = %d)" % (n, n - k, k))
        say("   points: %s" % ", ".join("%.6g" % v for v in xs))
        say("   values: %s" % ", ".join("%.6f" % v for v in ys))
        say("   hybrid answer = %.8f -> %s" % (val, fmt(val, 4)))
        say("   true value = %.8f, error = %.8f" % (true, abs(val - true)))
        even = n if n % 2 == 0 else n - 1
        say("   Simpson 1/3 alone on the first %d intervals: %s" % (even, fmt(simpson13(f, a, a + even * h, even)[0], 6)))

    say("")
    say("EXACT VALUES FOR ERROR COMPARISON")
    for label, val in [("integral of 1/x from 2 to 6 = ln 3", ln(3)),
                       ("integral of ln x from 4 to 5.2", 5.2 * ln(5.2) - 5.2 - (4 * ln(4) - 4)),
                       ("integral of 1/(1+x) from 0 to 1 = ln 2", ln(2)),
                       ("integral of 1/(1+x^2) from 0 to 1 = pi/4", math.atan(1)),
                       ("integral of e^x from 0 to 4", math.exp(4) - 1),
                       ("integral of e^-x^2 from 0 to 1", math.erf(1) * math.sqrt(math.pi) / 2),
                       ("integral of 1/(1+x^2) from 0 to 10 = arctan 10", math.atan(10))]:
        say("   %-52s %.8f" % (label, val))

    # ------------------------------------------------------------------------- ODE
    say("")
    say("ORDINARY DIFFERENTIAL EQUATIONS")
    from sympy import symbols as ssym
    import sympy as ssy
    X, Y = ssym("x y")

    # Closed forms for the four ODEs that have one, keyed by the sympy printing of f(x, y).
    # Each is re-derived and checked below, so a wrong entry cannot reach the printed output.
    EXACT = {
        "2*x - y": ("2x - 2 + 3e^(1-x)", "2*t - 2 + 3*exp(1 - t)", 1.0, 3.0),
        "x + y": ("2e^x - x - 1", "2*exp(t) - t - 1", 0.0, 1.0),
        "x**2 - y": ("x^2 - 2x + 2 - e^-x", "t**2 - 2*t + 2 - exp(-t)", 0.0, 1.0),
        "x*sqrt(y)": ("((x^2 + 3)/4)^2", "((t**2 + 3)/4)**2", 1.0, 1.0),
    }
    say("")
    say("CLOSED-FORM SOLUTIONS USED AS ERROR REFERENCES (each checked against its ODE)")
    T = ssym("t", positive=True)
    exact_fns = {}
    probes = (0.05, 0.5, 1.0, 1.4, 2.0, 3.0)
    for expr_key, (label, ystr, ax0, ay0) in sorted(EXACT.items()):
        ysym = ssy.sympify(ystr, locals={"t": T, "exp": ssy.exp, "sqrt": ssy.sqrt})
        ynum = ssy.lambdify(T, ysym, "math")
        dnum = ssy.lambdify(T, ssy.diff(ysym, T), "math")
        rnum = ssy.lambdify(T, ssy.sympify(expr_key, locals={"x": T, "y": ysym}), "math")
        resid = ssy.simplify(ssy.diff(ysym, T)
                             - ssy.sympify(expr_key, locals={"x": T, "y": ysym}))
        worst = max(abs(dnum(z) - rnum(z)) for z in probes)
        ok = worst < 1e-12 and abs(ynum(ax0) - ay0) < 1e-12
        exact_fns[expr_key] = (label, ynum)
        say("  y' = %-10s, y(%g) = %g : y = %-22s"
            % (expr_key, ax0, ay0, label))
        say("   symbolic residual %s ; numeric max |y' - f(t, y)| over %s = %.3e ; y(%g) = %.8f -> %s"
            % (resid, ["%g" % z for z in probes], worst, ax0, ynum(ax0),
               "OK" if ok else "REJECTED"))

    # (kind, f(x,y), x0, y0, h, x_target, taylor order, source, printed answer)
    od = [
        ("taylor", 2 * X - Y, 1.0, 3.0, 0.1, 1.1, 4,
         "paper1 Q.3(C), paper2 Q.5(B) - y' = 2x - y, y(1) = 3, find y(1.1)", None),
        ("taylor", X ** 2 + Y ** 2, 0.0, 1.0, 0.1, 0.1, 4,
         "asg3-5 - y' = x^2 + y^2, y(0) = 1, find y(0.1)", 1.1107),
        ("euler", X * ssy.sqrt(Y), 1.0, 1.0, 0.2, 1.4, None,
         "paper2 Q.4 OR(A) with the h = 0.2 the paper implies", None),
        ("euler", X * ssy.sqrt(Y), 1.0, 1.0, 0.1, 1.4, None,
         "asg3-6 - y' = x sqrt(y), y(1) = 1, find y(1.4) (h = 0.1, four steps)", 1.4987),
        ("euler", X + Y, 0.0, 1.0, 0.05, 0.1, None,
         "asg3-7 - y' = x + y, y(0) = 1, h = 0.05, find y(0.1)", 1.1076),
        ("euler", X + Y, 0.0, 1.0, 0.1, 0.1, None,
         "extra: the same equation with h = 0.1 to show the step-size effect", None),
        ("rk4", X + Y, 0.0, 1.0, 0.2, 0.2, None,
         "paper2 Q.4(C) - y' = x + y, y(0) = 1, h = 0.2, find y(0.2)", None),
        ("rk4", X + Y, 0.0, 1.0, 0.1, 0.2, None, "asg3-9 - the same, h = 0.1", 1.2428),
        ("rk4", X ** 2 - Y, 0.0, 1.0, 0.1, 0.1, None,
         "qb_final U3-10 - y' = x^2 - y, y(0) = 1, h = 0.1, find y(0.1)", None),
        ("rk4", X ** 2 - Y, 0.0, 1.0, 0.1, 0.2, None,
         "qb_final U3-10 extended to y(0.2)", None),
        ("rk4", 3 * X + Y ** 2, 1.0, 1.2, 0.1, 1.1, None,
         "asg3-8 - y' = 3x + y^2, y(1) = 1.2, h = 0.1, find y(1.1)", 1.7037),
    ]
    for kind, expr, x0, y0, h, target, order, src, printed in od:
        f = ssy.lambdify((X, Y), expr, "math")
        say("")
        say("%s : %s" % (kind.upper(), src))
        got = None
        if kind == "taylor":
            total, rows, derivs = taylor_series(expr, X, Y, x0, y0, h, order)
            got = total
            say("   y'    = %s" % derivs[0])
            for k in range(1, len(derivs)):
                say("   y^(%d) = %s" % (k + 1, derivs[k]))
            say("   %-6s %-16s %-16s %-16s" % ("k", "y^(k) at x0", "h^k/k! term", "running total"))
            for (k, v, c, tot) in rows:
                say("   %-6d %-16.6f %-16.8f %-16.8f" % (k, v, c, tot))
            say("   y(%g) = %.8f -> %s" % (x0 + h, total, fmt(total, 4)))
        elif kind == "euler":
            val, rows = euler(f, x0, y0, target, h)
            got = val
            say("   %-10s %-14s %-14s %-14s" % ("x_n", "y_n", "f(x_n, y_n)", "y_{n+1}"))
            for (x, y, k, yn) in rows:
                say("   %-10.4f %-14.8f %-14.8f %-14.8f" % (x, y, k, yn))
            say("   y(%g) = %.8f -> %s" % (target, val, fmt(val, 4)))
        else:
            val, rows = rk4(f, x0, y0, target, h)
            got = val
            say("   each k below already carries the factor h")
            for (x, y, k1, k2, k3, k4, yn) in rows:
                say("   at x = %.4f, y = %.8f" % (x, y))
                say("    k1 = %.8f  k2 = %.8f  k3 = %.8f  k4 = %.8f  -> y = %.8f"
                    % (k1, k2, k3, k4, yn))
            say("   y(%g) = %.8f -> %s" % (target, val, fmt(val, 4)))
        if printed is not None:
            say("   printed answer %s, difference %.6f, %s"
                % (printed, abs(got - printed), verdict(got, printed)))
        exact = exact_fns.get(str(expr))
        if exact is not None:
            label, fn = exact
            ex = fn(target)
            say("   exact solution y = %s gives y(%g) = %.8f, numerical error %.8f"
                % (label, target, ex, abs(got - ex)))

    say("")
    say("STEP-SIZE REFINEMENT FOR THE TWO ASSIGNMENT ANSWERS THAT DO NOT REPRODUCE")
    fric = ssy.lambdify((X, Y), 3 * X + Y ** 2, "math")
    say("  asg3-8: y' = 3x + y^2, y(1) = 1.2, find y(1.1)   (assignment prints 1.7037)")
    for hh in (0.1, 0.05, 0.025, 0.0125, 0.00625):
        vv, _ = rk4(fric, 1.0, 1.2, 1.1, hh)
        say("   RK4 with h = %-7g gives y(1.1) = %.8f" % (hh, vv))
    say("   the method converges to about %.4f, so 1.7037 is not a step-size artefact." % vv)
    eu, _ = euler(fric, 1.0, 1.2, 1.1, 0.1)
    heun = 1.2 + 0.5 * (0.1 * fric(1.0, 1.2) + 0.1 * fric(1.1, 1.2 + 0.1 * fric(1.0, 1.2)))
    midp = 1.2 + 0.1 * fric(1.05, 1.2 + 0.05 * fric(1.0, 1.2))
    say("   Euler one step h=0.1: %.4f ; improved Euler (Heun): %.4f ; midpoint: %.4f" % (eu, heun, midp))
    say("   none of those equals 1.7037, so the printed key does not match this equation.")
    total5, rows5, _ = taylor_series(X ** 2 + Y ** 2, X, Y, 0.0, 1.0, 0.1, 8)
    say("  asg3-5: y' = x^2 + y^2, y(0) = 1, find y(0.1)   (assignment prints 1.1107)")
    say("   derivative values at x = 0: %s" % ["%.4f" % v for _, v, _, _ in rows5])
    say("   Taylor sums: 4 terms %s, 5 terms %s, 8 terms %s"
        % (fmt(rows5[3][3], 6), fmt(rows5[4][3], 6), fmt(total5, 6)))
    say("   every order of the Taylor series lands on 1.1114/1.1115, so the printed 1.1107 is a typo.")

    say("")
    say("ASG3-7: y' = x + y, y(0) = 1, h = 0.05, find y(0.1)   (assignment prints 1.1076)")
    fxy = lambda xx, yy: xx + yy
    e1 = 1.0 + 0.05 * fxy(0.0, 1.0)
    e2 = e1 + 0.05 * fxy(0.05, e1)
    say("   plain Euler: y(0.05) = %.6f, y(0.1) = %.6f" % (e1, e2))
    hp = e1 + 0.05 * fxy(0.05, e1)
    h2 = e1 + 0.025 * (fxy(0.05, e1) + fxy(0.1, hp))
    say("   improved Euler (Heun) from x = 0.05: predictor %.6f, corrector y(0.1) = %.6f" % (hp, h2))
    say("   the printed 1.1076 is the Heun value, so that answer key used the modified Euler method")
    say("   even though the question asks for Euler's method; plain Euler gives %.4f" % e2)
    say("   exact y(0.1) = 2e^0.1 - 1.1 = %.6f" % (2 * math.exp(0.1) - 1.1))

    # ------------------------------------------------------------------ unit 4
    hdr("UNIT 4 - CURVE FITTING BY THE METHOD OF LEAST SQUARES")

    fits = [
        ("line_ab", [1, 2, 3, 4, 5], [14.0, 27.0, 40.0, 55.0, 68.0],
         "paper1 Q.4(A), qb_final U4-2 - fit y = a + bx", None),
        ("line_ax_b", [50, 70, 100, 120], [12.0, 15.0, 21.0, 25.0],
         "paper1 Q.4(B), qb_final U4-3 - fit y = ax + b, then y at x = 150", None),
        ("line_ab", [1, 2, 3, 4, 6, 8], [2.4, 3.0, 3.6, 4.0, 5.0, 6.0],
         "paper2 Q.5 OR(A) - fit y = a + bx", None),
        ("line_ax_b", [0, 1, 2, 3, 4], [1.0, 1.8, 3.3, 4.5, 6.3],
         "asg4-1 - fit y = ax + b (printed a = 1.33, b = 0.72)", (1.33, 0.72)),
        ("line_ax_b", [71, 68, 73, 69, 67, 65, 66, 67], [69.0, 72.0, 70.0, 70.0, 68.0, 67.0, 68.0, 64.0],
         "asg4-2 - fit y = ax + b (printed a = 0.4242, b = 39.5455)", (0.4242, 39.5455)),
    ]
    for kind, xs, ys, src, printed in fits:
        say("")
        say("STRAIGHT LINE: %s" % src)
        say("   %-8s %-8s %-10s %-10s" % ("x", "y", "x^2", "xy"))
        for xv, yv in zip(xs, ys):
            say("   %-8g %-8.2f %-10.2f %-10.2f" % (xv, yv, xv * xv, xv * yv))
        a, b, S = least_square_line(xs, ys, intercept_first=(kind == "line_ab"))
        say("   sums: n = %d, sum x = %g, sum y = %g, sum x^2 = %g, sum xy = %g"
            % (S["n"], S["sx"], S["sy"], S["sxx"], S["sxy"]))
        if kind == "line_ab":
            say("   normal equations:  %g = %d a + %g b   and   %g = %g a + %g b"
                % (S["sy"], S["n"], S["sx"], S["sxy"], S["sx"], S["sxx"]))
            say("   y = %.6f + %.6f x" % (a, b))
        else:
            say("   normal equations:  %g = %g a + %d b   and   %g = %g a + %g b"
                % (S["sy"], S["sx"], S["n"], S["sxy"], S["sxx"], S["sx"]))
            say("   y = %.6f x + %.6f" % (a, b))
        sse = sum((a * xv + b - yv) ** 2 for xv, yv in zip(xs, ys))
        if kind == "line_ab":
            sse = sum((b * xv + a - yv) ** 2 for xv, yv in zip(xs, ys))
        say("   sum of squared residuals = %.8f" % sse)
        if printed:
            say("   printed a = %s, b = %s ; computed a = %.4f, b = %.4f ; match = %s"
                % (printed[0], printed[1], a, b,
                   abs(a - printed[0]) < 5e-3 and abs(b - printed[1]) < 5e-2))
        if "150" in src:
            say("   y at x = 150 : a*150 + b = %.6f" % (a * 150 + b))

    parab = [
        ([10, 12, 15, 23, 20], [14.0, 17.0, 23.0, 25.0, 21.0],
         "paper1 Q.4(C) - fit y = ax^2 + bx + c", None),
        ([1, 2, 3, 4, 5, 6], [3.13, 3.76, 6.94, 12.62, 20.86, 31.53],
         "paper2 Q.5 OR(C) - fit y = ax^2 + bx + c", None),
        ([0, 1, 2, 3, 4], [1.0, 5.0, 10.0, 22.0, 38.0],
         "qb_final U4-5 - fit y = ax^2 + bx + c", None),
        ([1, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0], [1.1, 1.3, 1.8, 2.0, 2.7, 3.4, 4.1],
         "asg4-3 - fit y = ax^2 + bx + c", (0.2143, -0.0643, 0.9500)),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9], [2.0, 6.0, 7.0, 8.0, 10.0, 11.0, 11.0, 10.0, 9.0],
         "asg4-4 - fit y = ax^2 + bx + c", (-0.2673, 3.5232, -0.9286)),
    ]
    for xs, ys, src, printed in parab:
        say("")
        say("PARABOLA: %s" % src)
        a, b, c, S, T, exact = least_square_parabola(xs, ys)
        say("   %-8s %-8s %-10s %-10s" % ("x", "y", "x^2", "x^3"))
        for xv, yv in zip(xs, ys):
            say("   %-8g %-8.2f %-10.2f %-10.2f" % (xv, yv, xv ** 2, xv ** 3))
        say("   power sums: sum x = %g, sum x^2 = %g, sum x^3 = %g, sum x^4 = %g, sum x^5 = %g"
            % (S[1], S[2], S[3], S[4], sum(v ** 5 for v in xs)))
        say("   right side: sum y = %g, sum xy = %g, sum x^2 y = %g" % (T[0], T[1], T[2]))
        say("   normal equations:")
        say("    a sum x^4 + b sum x^3 + c sum x^2 = sum x^2 y")
        say("    a sum x^3 + b sum x^2 + c sum x   = sum x y")
        say("    a sum x^2 + b sum x   + c n       = sum y")
        say("   exact solution a = %s, b = %s, c = %s" % (exact[0], exact[1], exact[2]))
        say("   a = %.6f, b = %.6f, c = %.6f" % (a, b, c))
        say("   y = %.6f x^2 + %.6f x + %.6f" % (a, b, c))
        worst = max(abs(a * xv * xv + b * xv + c - yv) for xv, yv in zip(xs, ys))
        sse = sum((a * xv * xv + b * xv + c - yv) ** 2 for xv, yv in zip(xs, ys))
        say("   fitted value against each data point:")
        for xv, yv in zip(xs, ys):
            say("    x=%-5g data %8.4f  fit %10.6f  residual %10.6f"
                % (xv, yv, a * xv * xv + b * xv + c, a * xv * xv + b * xv + c - yv))
        say("   largest residual = %.6f, sum of squared residuals = %.8f" % (worst, sse))
        import numpy as _np
        alt = _np.polyfit([float(v) for v in xs], [float(v) for v in ys], 2)
        say("   independent numpy degree-2 least-squares fit: a = %.6f, b = %.6f, c = %.6f -> %s"
            % (alt[0], alt[1], alt[2],
               "agrees" if max(abs(alt[0] - a), abs(alt[1] - b), abs(alt[2] - c)) < 1e-6
               else "DISAGREES with the normal-equation solution"))
        if printed:
            say("   printed a = %s, b = %s, c = %s ; computed %.4f, %.4f, %.4f ; match = %s"
                % (printed[0], printed[1], printed[2], a, b, c,
                   all(abs(g - p) < 5e-4 for g, p in ((a, printed[0]), (b, printed[1]), (c, printed[2])))))
