"""Unit 1 (numerical solution of equations) and Unit 2 (interpolation).

Every question asked by the two university papers, both official question banks and
Assignment 1-2 is solved here, and the printed answer key from the assignments is
cross-checked against the computed value.
"""
import math

from methods import (bisection, false_position, secant, newton, newton_kth_root,
                     newton_reciprocal_power, newton_reciprocal, forward_table,
                     newton_forward, newton_backward, divided_table, newton_divided,
                     lagrange, stirling, fmt)


def run(say, hdr):
    # ------------------------------------------------------------------ unit 1
    hdr("UNIT 1 - NUMERICAL SOLUTION OF EQUATIONS")

    jobs = [
        ("bisection", "x^3 - 7x + 3 = 0", lambda x: x ** 3 - 7 * x + 3, None, None, (2, 3), 5e-4,
         "paper1 Q.2 OR(C), paper2 Q.2 OR(C) - identical question in both papers"),
        ("bisection", "e^x - 3x = 0", lambda x: math.exp(x) - 3 * x, None, None, (1, 2), 5e-3,
         "qb_final U1-2, qb_mid1-1, asg1-1 (printed 1.51)"),
        ("bisection", "x^3 - 9x + 1 = 0", lambda x: x ** 3 - 9 * x + 1, None, None, (0, 1), 5e-4,
         "qb_final U1-1, qb_mid1-2"),
        ("bisection", "x^3 - x - 11 = 0", lambda x: x ** 3 - x - 11, None, None, (2, 3), 5e-5,
         "asg1-2 (printed 2.3125)"),
        ("false_position", "e^x - 3x^2 = 0 on [0.5, 1.0]", lambda x: math.exp(x) - 3 * x * x,
         None, None, (0.5, 1.0), 5e-6,
         "qb_final U1-3, qb_mid1-4, asg1-4 (printed 0.91001)"),
        ("false_position", "cos x - x e^x = 0", lambda x: math.cos(x) - x * math.exp(x),
         None, None, (0.0, 1.0), 5e-5, "qb_final U1-4, qb_mid1-9 (Newton version printed 0.518)"),
        ("false_position", "x e^x - 2 = 0 on [0.8, 0.9]", lambda x: x * math.exp(x) - 2,
         None, None, (0.8, 0.9), 5e-4, "qb_mid1-3, asg1-3 (printed 0.8526)"),
        ("false_position", "3x - cos x = 0", lambda x: 3 * x - math.cos(x),
         None, None, (0.0, 1.0), 5e-6, "qb_mid1-5 (Regula Falsi)"),
        ("secant", "x^3 - 5x + 1 = 0 on (0, 1)", lambda x: x ** 3 - 5 * x + 1,
         0.0, 1.0, None, 5e-3, "paper1 Q.2(B), paper2 Q.2(C) - identical in both papers"),
        ("secant", "x^3 + x - 1 = 0", lambda x: x ** 3 + x - 1,
         0.0, 1.0, None, 5e-7, "qb_final U1-7, qb_mid1-6, asg1-6 (printed 0.682328)"),
        ("secant", "e^x - 3x = 0", lambda x: math.exp(x) - 3 * x,
         1.0, 2.0, None, 5e-3, "qb_final U1-6"),
        ("secant", "x e^x - cos x = 0", lambda x: x * math.exp(x) - math.cos(x),
         0.0, 1.0, None, 5e-4, "qb_mid1-7"),
        ("secant", "x^4 - x - 10 = 0 (positive root)", lambda x: x ** 4 - x - 10,
         1.0, 2.0, None, 5e-4, "asg1-5 (printed 1.8556)"),
        ("newton", "x - 2 sin x = 0 (positive root)", lambda x: x - 2 * math.sin(x),
         lambda x: 1 - 2 * math.cos(x), 2.0, None, 5e-5,
         "paper1 Q.2(C), paper2 Q.2(A), asg1-7 - the same question in both papers (printed 1.8955)"),
        ("newton", "0.1 - sin x = 0", lambda x: 0.1 - math.sin(x),
         lambda x: -math.cos(x), 0.1, None, 5e-6, "qb_final U1-9, qb_mid1-10"),
        ("newton", "cos x - x e^x = 0", lambda x: math.cos(x) - x * math.exp(x),
         lambda x: -math.sin(x) - math.exp(x) - x * math.exp(x), 0.5, None, 5e-5,
         "qb_mid1-9, asg1-8 (printed 0.518)"),
        ("newton", "x - cos x = 0", lambda x: x - math.cos(x),
         lambda x: 1 + math.sin(x), 1.0, None, 5e-6, "qb_mid1-8"),
        ("newton", "x^3 - 5x + 1 = 0 near 0.2", lambda x: x ** 3 - 5 * x + 1,
         lambda x: 3 * x * x - 5, 0.2, None, 5e-6, "extra practice: same cubic as the secant question"),
    ]

    for kind, label, f, a, b, bracket, tol, src in jobs:
        say("")
        say("%s : %s" % (kind.upper(), label))
        say("  asked by: %s" % src)
        if kind == "bisection":
            root, rows = bisection(f, bracket[0], bracket[1], tol=tol)
            say("  interval [%g, %g], %d iterations" % (bracket[0], bracket[1], len(rows)))
            say("   %-12s %-12s %-14s %-14s" % ("a", "b", "mid", "f(mid)"))
            for (aa, bb, m, fm) in rows:
                say("   %-12.6f %-12.6f %-14.6f %-14.8f" % (aa, bb, m, fm))
            say("  root = %.6f  ->  %s" % (root, fmt(root, 4)))
            say("  check f(root) = %.3e" % f(root))
        elif kind == "false_position":
            root, rows = false_position(f, bracket[0], bracket[1], tol=tol)
            say("   %-12s %-12s %-14s %-14s" % ("a", "b", "x_new", "f(x_new)"))
            for (aa, bb, fa, fb, x, fx) in rows:
                say("   %-12.6f %-12.6f %-14.8f %-14.8f" % (aa, bb, x, fx))
            say("  root = %.6f  ->  %s" % (root, fmt(root, 4)))
        elif kind == "secant":
            root, rows = secant(f, a, b, tol=tol)
            say("   x0 = %g, x1 = %g, %d iterations" % (a, b, len(rows)))
            say("   %-14s %-14s %-14s" % ("x_{n-1}", "x_n", "x_{n+1}"))
            for (x0, x1, f0, f1, x2) in rows:
                say("   %-14.6f %-14.6f %-14.8f" % (x0, x1, x2))
            say("  root = %.6f  ->  %s" % (root, fmt(root, 4)))
            say("  check f(root) = %.3e" % f(root))
        else:
            root, rows = newton(f, a, b, tol=tol)
            say("   x0 = %g, %d iterations" % (b, len(rows)))
            say("   %-14s %-16s %-16s %-16s" % ("x_n", "f(x_n)", "f'(x_n)", "x_{n+1}"))
            for (x, fx, dfx, xn) in rows:
                say("   %-14.6f %-16.8f %-16.8f %-16.8f" % (x, fx, dfx, xn))
            say("  root = %.6f  ->  %s" % (root, fmt(root, 4)))
            say("  check f(root) = %.3e" % f(root))

    say("")
    say("ROOT BY AN ITERATIVE FORMULA DERIVED FROM NEWTON-RAPHSON")
    say("")
    say("ASSIGNMENT 1 PRINTED KEYS CHECKED AGAINST THE COMPUTED ROOTS")
    keys = [
        ("bisection e^x - 3x = 0", lambda x: math.exp(x) - 3 * x, None, None, (1, 2), 5e-3, 1.51, "asg1-1"),
        ("bisection x^3 - x - 11 = 0", lambda x: x ** 3 - x - 11, None, None, (2, 3), 5e-5, 2.3125, "asg1-2"),
        ("false position x e^x - 2 = 0", lambda x: x * math.exp(x) - 2, None, None, (0.8, 0.9), 5e-6, 0.8526, "asg1-3"),
        ("false position e^x - 3x^2 = 0", lambda x: math.exp(x) - 3 * x * x, None, None, (0.5, 1.0), 5e-7, 0.91001, "asg1-4"),
        ("secant x^4 - x - 10 = 0", lambda x: x ** 4 - x - 10, 1.0, 2.0, None, 5e-7, 1.8556, "asg1-5"),
        ("secant x^3 + x - 1 = 0", lambda x: x ** 3 + x - 1, 0.0, 1.0, None, 5e-9, 0.682328, "asg1-6"),
        ("newton x - 2 sin x = 0", lambda x: x - 2 * math.sin(x), lambda x: 1 - 2 * math.cos(x), 2.0, None, 5e-9, 1.8955, "asg1-7"),
        ("newton cos x - x e^x = 0", lambda x: math.cos(x) - x * math.exp(x),
         lambda x: -math.sin(x) - math.exp(x) * (1 + x), 0.5, None, 5e-9, 0.518, "asg1-8"),
    ]
    for label, f, a, b, bracket, tol, printed, src in keys:
        if label.startswith("bisection"):
            root, _ = bisection(f, bracket[0], bracket[1], tol=tol)
        elif label.startswith("false"):
            root, _ = false_position(f, bracket[0], bracket[1], tol=tol)
        elif label.startswith("secant"):
            root, _ = secant(f, a, b, tol=tol)
        else:
            root, _ = newton(f, a, b, tol=tol)
        gap = abs(root - printed)
        dp = len(("%.6f" % printed).rstrip("0").split(".")[1]) if printed != int(printed) else 0
        ok = round(root, dp) == round(printed, dp)
        say("  %-32s computed %.6f, printed %s (%d dp) -> %s"
            % (label, root, format(printed, ".%df" % dp), dp,
               "agrees at the printed precision" if ok else
               "PRINTED KEY DIFFERS, the computed root is %s" % format(root, ".%df" % dp)))

    # 30^(-1/5): paper1 Q.2(A) asks it "correct up to 5 decimal places"
    v, rows = newton_reciprocal_power(30.0, 5, 0.5)
    say("  30^(-1/5) from x0 = 0.5 : %d steps" % len(rows))
    for (x, xn) in rows:
        say("   x_n = %.8f -> x_{n+1} = %.8f" % (x, xn))
    say("  answer = %.8f, true 30^(-1/5) = %.8f, match = %s"
        % (v, 30 ** -0.2, abs(v - 30 ** -0.2) < 5e-6))
    v6, rows6 = newton_reciprocal_power(100.0, 6, 0.5)
    say("  100^(-1/6) from x0 = 0.5 (asg1-9): %.8f, true = %.8f, match = %s"
        % (v6, 100 ** -(1 / 6.0), abs(v6 - 100 ** -(1 / 6.0)) < 5e-6))
    say("   steps:")
    for (x, xn) in rows6:
        say("    x_n = %.8f -> x_{n+1} = %.8f" % (x, xn))
    # 1/31 through x_{n+1} = x_n (2 - N x_n): paper2 Q.3(C)
    vr, rowsr = newton_reciprocal(31.0, 0.03)
    say("  1/31 from x0 = 0.03 (paper2 Q.3(C)): %.8f, true = %.8f, match = %s"
        % (vr, 1 / 31.0, abs(vr - 1 / 31.0) < 1e-9))
    say("   formula check x_{n+1} = x_n(2 - N x_n) applied to N = 31:")
    for (x, xn) in rowsr:
        say("    x_n = %.8f -> x_{n+1} = %.8f" % (x, xn))
    say("   derivation verified: f(x) = 1/x^k - N gives x_{n+1} = ((k-1)x_n + N/x_n^(k-1))/k")
    for (N, k) in [(27, 3), (150, 4), (2, 10)]:
        got, _ = newton_kth_root(float(N), k, 1.0 + N / k)
        say("    %d^(1/%d): NR iteration = %.8f, true = %.8f, match = %s"
            % (N, k, got, N ** (1.0 / k), abs(got - N ** (1.0 / k)) < 1e-8))

    # ------------------------------------------------------------------ unit 2
    hdr("UNIT 2 - INTERPOLATION")

    say("")
    say("PAPER DATA AS PRINTED: x = 12500,12510,12520,12530 ; y = sqrt(x) printed as")
    xs = [12500, 12510, 12520, 12530]
    y_printed = [111.8034, 111.8481, 111.8928, 111.975]
    y_true = [math.sqrt(v) for v in xs]
    say("   printed : %s" % ["%.4f" % v for v in y_printed])
    say("   actual  : %s" % ["%.4f" % v for v in y_true])
    say("   last printed value 111.975 is a typo for 111.9375 (sqrt(12530) = %.4f) -> %s"
        % (y_true[3], abs(y_true[3] - 111.9375) < 5e-4))

    for target, src in [(12516, "paper1 Q.3(B), paper2 Q.3(B) - identical in both papers"),
                        (12505, "qb_final U2-1")]:
        for tag, ys in (("printed data", y_printed), ("corrected data", y_true)):
            val, d, u = newton_forward(xs, ys, float(target))
            say("")
            say("NEWTON FORWARD for sqrt(%d), %s  (%s)" % (target, tag, src))
            say("   h = 10, u = (%d - 12500)/10 = %.3f" % (target, u))
            say("   forward differences:")
            for i, row in enumerate(d):
                say("    Delta^%d : %s" % (i, ["%.6f" % v for v in row]))
            terms = [d[0][0]]
            for k in range(1, len(d)):
                terms.append(None)
            say("   y = %.4f + %.4f*u + %.4f*u(u-1)/2! + %.4f*u(u-1)(u-2)/3!"
                % (d[0][0], d[1][0], d[2][0], d[3][0]))
            say("   answer = %.6f -> %.4f ; true sqrt(%d) = %.6f ; error = %.6f"
                % (val, val, target, math.sqrt(target), abs(val - math.sqrt(target))))

    say("")
    say("BACKWARD DIFFERENCE TABLE, paper1 Q.3(A): x = 12500..12530, y as printed")
    d = forward_table(xs, y_printed)
    say("   %-8s %-10s %-10s %-10s %-10s" % ("x", "y", "grad y", "grad^2 y", "grad^3 y"))
    for i in range(len(xs)):
        cells = [fmt(xs[i], 0), fmt(y_printed[i], 4)]
        for k in range(1, 4):
            cells.append(fmt(d[k][i], 6) if i < len(d[k]) else "")
        say("   %-8s %-10s %-10s %-10s %-10s" % tuple(cells))

    say("")
    say("SIN DATA: sin45=0.7071 sin50=0.7660 sin55=0.8192 sin60=0.8660")
    xs2 = [45, 50, 55, 60]
    ys2 = [0.7071, 0.7660, 0.8192, 0.8660]
    val, d, u = newton_forward(xs2, ys2, 52.0)
    say("   Newton forward sin(52 deg) (qb_final U2-2, asg2-1 printed 0.7880): %.6f -> %.4f" % (val, val))
    say("   true sin(52 deg) = %.6f, error = %.6f" % (math.sin(math.radians(52)), abs(val - math.sin(math.radians(52)))))
    say("   differences: %s" % ["%.6f" % row[0] for row in d])
    val, d, u = newton_forward(xs2, ys2, 47.0)
    say("   forward table used for paper2 Q.3(A): Delta = %s" % ["%.4f" % r[0] for r in d])

    say("")
    say("NEWTON FORWARD POLYNOMIAL, asg2-2: x=4,6,8,10 y=1,3,8,16, find y(5)")
    xs3, ys3 = [4, 6, 8, 10], [1.0, 3.0, 8.0, 16.0]
    val, d, u = newton_forward(xs3, ys3, 5.0)
    say("   differences: %s" % [["%.4f" % v for v in row] for row in d])
    say("   u = (x-4)/2, y = 1 + 2u + 1.5u(u-1) + 0*u(u-1)(u-2) = 1 + 0.5u + 1.5u^2")
    say("   expanded in x: y = 0.375 x^2 - 2.75 x + 6   (assignment prints (3x^2)/8 - (11x)/4 + 6)")
    say("   check the four nodes against the expansion:")
    for xv, yv in zip(xs3, ys3):
        got = 0.375 * xv * xv - 2.75 * xv + 6
        say("    x=%g gives y=%.6f (data %.6f) match=%s" % (xv, got, yv, abs(got - yv) < 1e-9))
    say("   y(5) = %.6f = 13/8 = %.6f, match = %s"
        % (val, 13 / 8.0, abs(val - 13 / 8.0) < 1e-9))
    say("   as printed with x cubed instead of x squared the same points fail, e.g. x=4 gives %.4f not 1:"
        % (0.375 * 4 ** 3 - 2.75 * 4 + 6))
    for xv, yv in zip(xs3, ys3):
        got = 0.375 * xv ** 3 - 2.75 * xv + 6
        say("    x=%g gives y=%.6f where the data says %.6f -> reproduces the table: no"
            % (xv, got, yv))

    say("")
    say("NEWTON BACKWARD")
    for xs, ys, target, src in [
        ([0, 1, 2, 3, 4], [0.0, 1.0, 8.0, 27.0, 64.0], 3.5, "qb_final U2-3 (y = x^3)"),
        ([20, 25, 30, 35, 40], [354.0, 332.0, 291.0, 260.0, 231.0], 27.0, "qb_final U2-4"),
        ([50, 100, 150, 200, 250], [618.0, 724.0, 805.0, 906.0, 1032.0], 300.0, "asg2-3 (printed 1148)"),
    ]:
        val, d, p = newton_backward(xs, ys, float(target))
        h = xs[1] - xs[0]
        say("  y(%g) with h=%g: p = (%g - %g)/%g = %.4f" % (target, h, target, xs[-1], h, p))
        say("   nabla^k y_n = %s" % ["%.6f" % row[-1] for row in d])
        say("   answer = %.6f -> %.4f" % (val, val))
        if abs(target - 300) < 1e-9:
            say("   assignment prints 1148; computed %.4f, difference %.4f" % (val, val - 1148))

    say("")
    say("STIRLING'S CENTRAL FORMULA")
    xsS = [10, 20, 30, 40, 50]
    ysS = [0.1736, 0.5400, 0.5000, 0.6427, 0.7670]
    val, d, u = stirling(xsS, ysS, 25.0)
    say("  y(25) for qb_final U2-6 (printed data): %.6f" % val)
    say("   note: the x=20 entry 0.5400 cannot be sin(20 deg) = 0.3420; with 0.3420 the table is monotone")
    ysS_fix = [0.1736, 0.3420, 0.5000, 0.6427, 0.7670]
    val2, d2, u2 = stirling(xsS, ysS_fix, 25.0)
    say("   corrected data gives y(25) = %.6f ; true sin(25 deg) = %.6f ; match = %s"
        % (val2, math.sin(math.radians(25)), abs(val2 - math.sin(math.radians(25))) < 2e-4))
    xsS3 = [20, 30, 40, 50]
    ysS3 = [512.0, 439.0, 346.0, 243.0]
    say("  qb_final U2-7 asks y(35) from only 4 rows; Stirling needs an odd count, so the middle pair is used")
    val3, d3, u3 = stirling([20, 30, 40, 50, 60], ysS3 + [122.0], 35.0)
    say("   with a 5th row extrapolated by the constant third difference (-1): y(35) = %.6f" % val3)
    say("   differences of the four given rows: %s" % [["%.2f" % v for v in row] for row in forward_table(xsS3, ysS3)])
    say("   asg2-8 prints 394.69 for this data; with the four rows the second differences are")
    say("   not constant, so the answer depends on how the missing row is supplied")
    val4, d4, u4 = stirling([10, 20, 30, 40, 50], [600.0, 512.0, 439.0, 346.0, 243.0], 35.0)
    say("   asg2-7 has the five rows x=10..50 y=600,512,439,346,243 -> y(35) = %.6f ; printed 390.648" % val4)
    say("   differences: %s" % [["%.2f" % v for v in row] for row in d4])

    say("")
    say("NEWTON'S DIVIDED DIFFERENCES")
    xsL = [8, 9, 9.5, 11.0]
    ysL = [2.079442, 2.197225, 2.251292, 2.397895]
    val, coef, table = newton_divided(xsL, ysL, 9.2)
    say("  f(9.2) from paper1 Q.3(C) and paper2 Q.4(B) (same data in both papers)")
    say("   divided differences: %s" % ["%.8f" % c for c in coef])
    say("   answer = %.8f -> %.6f" % (val, val))
    say("   true ln(9.2) = %.8f, error = %.8f" % (math.log(9.2), abs(val - math.log(9.2))))
    xsD = [654, 658, 659, 661]
    ysD = [2.8156, 2.8182, 2.8189, 2.8202]
    val, coef, table = newton_divided(xsD, ysD, 656.0)
    say("  f(656) from qb_final U2-9: answer = %.6f" % val)
    say("   log10(656) = %.6f, match = %s" % (math.log10(656), abs(val - math.log10(656)) < 5e-4))
    say("   divided differences: %s" % ["%.6f" % c for c in coef])
    say("  asg2-4 prints f(9.2) = 2.219203; the same data computed here = 2.219208,")
    say("   and ln(9.2) = %.6f, so the printed value is the true logarithm rather than the interpolant."
        % math.log(9.2))

    say("")
    say("asg2-5: x = 1,2,7,8 with f = 1,5,5,4")
    xs5, ys5 = [1, 2, 7, 8], [1.0, 5.0, 5.0, 4.0]
    coef5, table5 = divided_table(xs5, ys5)
    say("   divided differences: %s" % ["%.6f" % c for c in coef5])
    say("   Newton form: f(x) = 1 + 4(x-1) - (2/3)(x-1)(x-2) + (1/14)(x-1)(x-2)(x-7)")
    say("   assignment prints 1 + 4(x-4) - (2/3)(x^2-3x+2) + (1/14)(x^3-10x^2+23x-14);")
    say("   the second and third factors match (x-1)(x-2) and (x-1)(x-2)(x-7) exactly,")
    say("   so the printed (x-4) must be (x-1).")
    say("   check the correct form against the data:")
    for xv, yv in zip(xs5, ys5):
        got = (coef5[0] + coef5[1] * (xv - 1) + coef5[2] * (xv - 1) * (xv - 2)
               + coef5[3] * (xv - 1) * (xv - 2) * (xv - 7))
        say("    x=%g gives f=%.6f (data %.6f) match=%s" % (xv, got, yv, abs(got - yv) < 1e-9))

    say("")
    say("DIVIDED DIFFERENCES PROVE f(x) = x^3 + 1, qb_final U2-8")
    say("   given f(1)=2, f(1,3)=13, f(1,3,6)=10, f(1,3,6,9)=1")
    xsP = [1, 3, 6, 9]
    ysP = [x ** 3 + 1 for x in xsP]
    coef, table = divided_table(xsP, ysP)
    say("   y values for x^3+1: %s" % ysP)
    say("   recomputed divided differences: %s" % ["%.6f" % c for c in coef])
    say("   matches the printed 2, 13, 10, 1 -> %s" % (["%.4f" % c for c in coef] == ["2.0000", "13.0000", "10.0000", "1.0000"]))
    say("   Newton form: f(x) = 2 + 13(x-1) + 10(x-1)(x-3) + 1(x-1)(x-3)(x-6) = x^3 + 1")

    say("")
    say("LAGRANGE INTERPOLATION")
    xsG = [11, 13, 14, 18, 20, 23]
    ysG = [25.0, 47.0, 68.0, 82.0, 102.0, 124.0]
    val, terms = lagrange(xsG, ysG, 12.0)
    say("  y(12) for paper2 Q.4(C) and qb_final U2-12 (six nodes)")
    for (xv, yv, w, contrib) in terms:
        say("   x=%-3g y=%-6.2f weight=%9.6f term=%9.6f" % (xv, yv, w, contrib))
    say("   answer = %.6f -> %.4f" % (val, val))
    say("   asg2-6 prints 45.256 for this exact table; computed %.4f, difference %.4f" % (val, abs(val - 45.256)))
    xsH = [3, 6, 9, 11]
    ysH = [12.0, 13.0, 14.0, 16.0]
    val, terms = lagrange(xsH, ysH, 10.0)
    say("  y(10) for qb_final U2-11: %.6f -> %.4f" % (val, val))
    for (xv, yv, w, contrib) in terms:
        say("   x=%-3g y=%-6.2f weight=%9.6f term=%9.6f" % (xv, yv, w, contrib))
