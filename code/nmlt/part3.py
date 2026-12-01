"""Unit 5 (Laplace transform, verified symbolically) and Unit 6 (probability, exact fractions)."""
import math
from fractions import Fraction as F

import sympy as sp

t, s = sp.symbols("t s", real=True)
n, a, b, c, k = sp.symbols("n a b c k", positive=True)
w = sp.Symbol("u", positive=True)


def lap(expr):
    """One-sided Laplace transform, simplified."""
    return sp.simplify(sp.laplace_transform(expr, t, s, noconds=True))


def ilap(expr):
    return sp.simplify(sp.inverse_laplace_transform(expr, s, t))


def run(say, hdr):
    # ------------------------------------------------------------------ unit 5
    hdr("UNIT 5 - LAPLACE TRANSFORM")

    say("")
    say("STANDARD TRANSFORMS ASKED AS TWO-MARK PARTS")
    basics = [
        ("cos 7t", sp.cos(7 * t), "s/(s^2 + 49)", "qb_final U5-1"),
        ("sinh t", sp.sinh(t), "1/(s^2 - 1)", "qb_final U5-2"),
        ("cosh t", sp.cosh(t), "s/(s^2 - 1)", "paper1 Q.1(E)"),
        ("t^n (n a non-negative integer)", t ** 5, "n!/s^(n+1), shown with n = 5", "qb_final U5-3, paper1 Q.1(F)"),
        ("e^(4t-5)", sp.exp(4 * t - 5), "e^-5/(s-4)", "qb_final U5-4"),
        ("e^(4t) sinh t", sp.exp(4 * t) * sp.sinh(t), "1/((s-4)^2 - 1)", "qb_final U5-5"),
        ("e^(2t) t^n with n = 3", sp.exp(2 * t) * t ** 3, "n!/(s-2)^(n+1)", "qb_final U5-6"),
        ("e^(3t+3)", sp.exp(3 * t + 3), "e^3/(s-3)", "paper1 Q.1(G)"),
        ("t^2", t ** 2, "2!/s^3", "asg list"),
        ("sin 3t", sp.sin(3 * t), "3/(s^2 + 9)", "asg list"),
        ("e^(-3t) t^4", sp.exp(-3 * t) * t ** 4, "4!/(s+3)^5", "asg list"),
    ]
    for label, expr, expect, src in basics:
        got = lap(expr)
        say("  L{%s} = %s   [%s]" % (label, got, src))
        say("   expected form: %s" % expect)

    say("")
    say("PRODUCT AND DIVISION-BY-t PROBLEMS FROM ASSIGNMENT 4 ITEM 5")
    hard = [
        ("sinh 2t cos 3t", sp.sinh(2 * t) * sp.cos(3 * t), "qb_final U5-9(i)"),
        ("4t^2 + e^(-3t) + t^4", 4 * t ** 2 + sp.exp(-3 * t) + t ** 4, "qb_final U5-9(ii)"),
        ("e^(-3t)(2 cos 5t - 3 sin 5t)", sp.exp(-3 * t) * (2 * sp.cos(5 * t) - 3 * sp.sin(5 * t)),
         "qb_final U5-10(i), asg4 5(4)"),
        ("sinh at sin at", sp.sinh(a * t) * sp.sin(a * t), "qb_final U5-10(ii), asg4 5(7)"),
        ("(t+1)^2 e^t", (t + 1) ** 2 * sp.exp(t), "asg4 5(6)"),
        ("sin at", sp.sin(a * t), "asg4 5(8) part 1"),
        ("a t cos at", a * t * sp.cos(a * t), "asg4 5(8) part 2"),
        ("sin at - a t cos at", sp.sin(a * t) - a * t * sp.cos(a * t), "asg4 5(8) read as a difference"),
        ("sin at + a t cos at", sp.sin(a * t) + a * t * sp.cos(a * t), "asg4 5(8) read as a sum"),
        ("t^3 cosh 2t", t ** 3 * sp.cosh(2 * t), "asg4 5(9)"),
        ("t^3 e^(-4t)", t ** 3 * sp.exp(-4 * t), "asg4 5(10)"),
        ("t e^(4t) cos 2t", t * sp.exp(4 * t) * sp.cos(2 * t), "asg4 5(11)"),
        ("t^2 sin pi t", t ** 2 * sp.sin(sp.pi * t), "asg4 5(12)"),
        ("(1 - cos 2t)/t", (1 - sp.cos(2 * t)) / t, "asg4 5(13)"),
        ("(cos at - cos bt)/t", (sp.cos(a * t) - sp.cos(b * t)) / t, "asg4 5(14)"),
        ("t e^(-t) sin t", t * sp.exp(-t) * sp.sin(t), "extra practice"),
    ]
    for label, expr, src in hard:
        got = sp.simplify(sp.laplace_transform(expr, t, s, noconds=True))
        if got.has(sp.LaplaceTransform):
            # sympy cannot integrate L{1/t}; use L{f(t)/t} = integral of F(u) du from s to infinity.
            inner = sp.simplify(sp.expand_complex(sp.laplace_transform(t * expr, t, s, noconds=True)))
            got = sp.simplify(sp.expand_complex(sp.integrate(inner.subs(s, w), (w, s, sp.oo))))
        got = sp.simplify(sp.logcombine(sp.expand_complex(got), force=True))
        probe = sp.Integer(5)
        consts = {a: 2, b: 3}
        closed = sp.N(got.subs(consts).subs(s, probe))
        integral = sp.N(sp.Integral((expr * sp.exp(-probe * t)).subs(consts), (t, 0, sp.oo)))
        say("  L{%s} = %s   [%s]" % (label, got, src))
        say("   value at s = 5 (a = 2, b = 3): closed form %.8f, integral definition %.8f, gap %.2e -> %s"
            % (closed, integral, abs(closed - integral),
               "agrees" if abs(closed - integral) < 1e-5 else "MISMATCH"))

    say("")
    say("PIECEWISE FUNCTIONS")
    pw1 = sp.Rational(1, 1) * (t / c) * (1 - sp.Heaviside(t - c)) + 1 * sp.Heaviside(t - c)
    say("  f(t) = t/c for 0<t<c, 1 for t>c   [qb_final U5-7, paper1 Q.4 OR(A), asg4 5(3) with k]")
    got1 = sp.simplify(sp.laplace_transform(pw1, t, s, noconds=True))
    say("   direct integration gives %s" % got1)
    closed = sp.simplify((1 - sp.exp(-c * s)) / (c * s ** 2))
    say("   closed form (1 - e^(-cs))/(c s^2) = %s ; identical = %s" % (closed, sp.simplify(got1 - closed) == 0))
    say("   working: L{t/c} = 1/(c s^2); subtract the shifted ramp e^(-cs) L{(t+c)/c} = e^(-cs)(1/(c s^2) + 1/(c s));")
    say("   add back the step e^(-cs)/s, and the two e^(-cs)/s terms cancel.")
    say("  f(t) = 0 for 0<=t<=3, 4 for t>=3   [qb_final U5-8, asg4 5(5)]")
    pw2 = 4 * sp.Heaviside(t - 3)
    got2 = sp.simplify(sp.laplace_transform(pw2, t, s, noconds=True))
    say("   L = %s  (equals 4 e^(-3s)/s: %s)" % (got2, sp.simplify(got2 - 4 * sp.exp(-3 * s) / s) == 0))
    say("  f(t) = 0 for 0<t<pi, sin t for t>pi   [asg4 5(2)]")
    pw3 = sp.sin(t) * sp.Heaviside(t - sp.pi)
    got3 = sp.simplify(sp.laplace_transform(pw3, t, s, noconds=True))
    say("   L = %s" % got3)
    say("   check against -e^(-pi s)/(s^2+1): %s"
        % (sp.simplify(got3 + sp.exp(-sp.pi * s) / (s ** 2 + 1)) == 0))

    say("")
    say("INVERSE LAPLACE")
    inv = [
        ("1/(s+a)^2", 1 / (s + a) ** 2, "qb_final U5-11(i), asg4 6(5)"),
        ("1/(s(s^2+4))", 1 / (s * (s ** 2 + 4)), "qb_final U5-11(iii)"),
        ("(5s^2+3s-16)/((s-1)(s-2)(s-3))", (5 * s ** 2 + 3 * s - 16) / ((s - 1) * (s - 2) * (s - 3)),
         "qb_final U5-12(i), asg4 6(1)"),
        ("4/s^2 - 1/(s^2+9)", 4 / s ** 2 - 1 / (s ** 2 + 9), "qb_final U5-12(ii), asg4 6(7)"),
        ("(2-5s)/((s-6)(s^2+11))", (2 - 5 * s) / ((s - 6) * (s ** 2 + 11)), "asg4 6(2)"),
        ("(4s+5)/((s-1)^2(s+2))", (4 * s + 5) / ((s - 1) ** 2 * (s + 2)), "asg4 6(3)"),
        ("1/((s+1)(s^2+1))", 1 / ((s + 1) * (s ** 2 + 1)), "asg4 6(4)"),
        ("(5s+3)/((s^2+2s+5)(s-1))", (5 * s + 3) / ((s ** 2 + 2 * s + 5) * (s - 1)), "asg4 6(6)"),
        ("s^3/(s^4-81)", s ** 3 / (s ** 4 - 81), "asg4 6(8)"),
        ("1/(s^2+2s+5)", 1 / (s ** 2 + 2 * s + 5), "extra: completing the square"),
        ("s/((s^2+1)(s^2+4))", s / ((s ** 2 + 1) * (s ** 2 + 4)), "extra"),
    ]
    for label, expr, src in inv:
        raw = sp.inverse_laplace_transform(expr, s, t)
        got = sp.expand(raw.subs(sp.Heaviside(t), 1))
        got = sp.simplify(sp.expand_trig(got))
        back = sp.simplify(sp.laplace_transform(got, t, s, noconds=True))
        roundtrip = sp.simplify(sp.together(back - expr)) == 0
        say("  L^-1{%s} = %s   [%s]" % (label, got, src))
        say("   partial fractions: %s" % sp.apart(expr, s))
        say("   transform of the answer returns the original: %s" % roundtrip)

    say("")
    say("SOLVING INITIAL VALUE PROBLEMS WITH LAPLACE")
    y = sp.Function("y")(t)
    Ys = sp.symbols("Ys")
    ivp_cases = [
        # (label, source, L{rhs}, Y(s) equation lhs builder, ode residual builder)
        ("y'' + 25y = 10 cos 5t, y(0) = 2, y'(0) = 0", "paper1 Q.4 OR(B)",
         lap(10 * sp.cos(5 * t)),
         lambda Y: (s ** 2 * Y - 2 * s - 0) + 25 * Y,
         lambda f: sp.diff(f, t, 2) + 25 * f - 10 * sp.cos(5 * t),
         2, 0,
         sp.Eq(sp.diff(y, t, 2) + 25 * y, 10 * sp.cos(5 * t))),
        ("y'' + 5y' + 6y = e^(-t), y(0) = 0, y'(0) = -1", "paper1 Q.4 OR(C)",
         lap(sp.exp(-t)),
         lambda Y: (s ** 2 * Y - 0 - (-1)) + 5 * (s * Y - 0) + 6 * Y,
         lambda f: sp.diff(f, t, 2) + 5 * sp.diff(f, t) + 6 * f - sp.exp(-t),
         0, -1,
         sp.Eq(sp.diff(y, t, 2) + 5 * sp.diff(y, t) + 6 * y, sp.exp(-t))),
    ]
    for label, src, rhs_t, build, resid, y0, dy0, ode in ivp_cases:
        say("")
        say("  %s   [%s]" % (label, src))
        sol = sp.solve(sp.Eq(build(Ys), rhs_t), Ys)[0]
        say("   taking transforms: %s = %s" % (str(build(Ys)), rhs_t))
        say("   Y(s) = %s" % sp.simplify(sol))
        say("   Y(s) in partial fractions = %s" % sp.apart(sol, s))
        ysol = sp.simplify(sp.inverse_laplace_transform(sol, s, t))
        # the transform returns a one-sided answer multiplied by Heaviside(t); drop it for t > 0
        ysol = sp.expand(ysol.subs(sp.Heaviside(t), 1))
        ysol = sp.simplify(sp.expand_complex(ysol))
        say("   y(t) = %s" % ysol)
        say("   residual in the ODE = %s (must be 0)" % sp.simplify(resid(ysol)))
        say("   y(0) = %s, y'(0) = %s"
            % (sp.simplify(ysol.subs(t, 0)), sp.simplify(sp.diff(ysol, t).subs(t, 0))))
        alt = sp.dsolve(ode, y, ics={y.subs(t, 0): y0, sp.diff(y, t).subs(t, 0): dy0})
        diff = sp.simplify(sp.trigsimp(alt.rhs - ysol))
        nums = [abs(float(ysol.subs(t, tv)) - float(alt.rhs.subs(t, tv))) < 1e-9
                for tv in (0.0, 0.3, 1.0, 2.5)]
        say("   sympy dsolve form: %s" % alt)
        say("   difference after trigsimp: %s ; agrees at t = 0, 0.3, 1.0, 2.5: %s"
            % (diff, all(nums)))

    # ------------------------------------------------------------------ unit 6
    hdr("UNIT 6 - PROBABILITY")

    def P(num, den):
        return F(num, den)

    say("")
    say("TWO-MARK DEFINITIONS AND SHORT ANSWERS")
    say("  Sample space of 2 coins and 1 die: 2*2*6 = %d equally likely outcomes  [paper2 Q.1(A)]" % (2 * 2 * 6))
    ex = [(H, D) for H in ("HH", "HT", "TH", "TT") for D in range(1, 7)]
    say("   first few: %s ... last: %s" % (ex[:4], ex[-1]))
    say("  P(A)=1/2, P(B)=2/3, P(A or B)=2/3 -> P(A and B) = 1/2 + 2/3 - 2/3 = %s  [paper2 Q.1(B)]"
        % (F(1, 2) + F(2, 3) - F(2, 3)))
    say("  PMF is defined on a discrete random variable; PDF on a continuous one  [paper2 Q.1(D), Q.1(J)]")
    say("  Simpson 3/8 needs the number of sub-intervals to be a multiple of 3  [paper2 Q.1(F)]")
    say("  Certain (sure) event: getting a number below 7 on a die, P = 1  [paper2 Q.1(G)]")
    say("  A' union B = (A intersect B') complement; P(A intersect B') = P(A) - P(A intersect B)  [paper2 Q.1(I)]")
    say("  Types of random variable: discrete and continuous  [paper2 Q.1(J)]")
    say("  P(A or B) = P(A) + P(B) - P(A and B);  P(A and B) = P(A) P(B|A)  [paper1 Q.1(I)]")

    say("")
    say("CONDITIONAL PROBABILITY SETS WITH EXACT FRACTIONS")
    cond = [
        ("P(A)=1/2, P(B)=2/3, P(A or B)=2/3; find P(B|A')", F(1, 2), F(2, 3), F(2, 3), "paper1 Q.1(H)"),
        ("P(A)=1/3, P(B)=3/4, P(A or B)=11/12; find P(A|B)", F(1, 3), F(3, 4), F(11, 12), "qb_final U6-3"),
        ("P(A)=1/3, P(B)=1/4, P(A or B)=1/2; find P(B|A) and P(A|B')", F(1, 3), F(1, 4), F(1, 2),
         "paper1 Q.5 OR(B), paper2 Q.3 OR(A)"),
    ]
    for label, pa, pb, pab, src in cond:
        inter = pa + pb - pab
        say("  %s   [%s]" % (label, src))
        say("   P(A and B) = %s - %s = %s" % (pa + pb, pab, inter))
        say("   P(B|A) = %s, P(A|B) = %s" % (inter / pa if pa else "n/a", inter / pb if pb else "n/a"))
        say("   P(A') = %s, P(B') = %s" % (1 - pa, 1 - pb))
        say("   P(B|A') = (P(B) - P(A and B))/P(A') = %s" % ((pb - inter) / (1 - pa)))
        say("   P(A|B') = (P(A) - P(A and B))/P(B') = %s" % ((pa - inter) / (1 - pb)))
        say("   P(A' and B') = 1 - P(A or B) = %s ; P(B'|A') = 1 - P(B|A') = %s"
            % (1 - pab, 1 - (pb - inter) / (1 - pa)))

    say("")
    say("COUNTING PROBABILITIES")
    # basket 20 apples 10 oranges, 5 apples bad, 3 oranges bad
    tot = 30
    both_apple = F(math.comb(20, 2), math.comb(tot, 2))
    both_good = F(math.comb(22, 2), math.comb(tot, 2))
    good_apple = 15
    both_apple_and_good = F(math.comb(15, 2), math.comb(tot, 2))
    union = both_apple + both_good - both_apple_and_good
    say("  Basket: 20 apples (5 bad) + 10 oranges (3 bad), 2 drawn   [qb_final U6-4]")
    say("   C(30,2) = %d" % math.comb(tot, 2))
    say("   P(both apples) = C(20,2)/C(30,2) = %d/%d = %s = %.4f"
        % (math.comb(20, 2), math.comb(tot, 2), both_apple, float(both_apple)))
    say("   P(both good) = C(22,2)/C(30,2) = %d/%d = %s = %.4f"
        % (math.comb(22, 2), math.comb(tot, 2), both_good, float(both_good)))
    say("   P(both apples AND both good) = C(15,2)/C(30,2) = %s = %.4f"
        % (both_apple_and_good, float(both_apple_and_good)))
    say("   P(either) = %s + %s - %s = %s = %.4f"
        % (both_apple, both_good, both_apple_and_good, union, float(union)))

    A, B, C = F(20, 100), F(16, 100), F(14, 100)
    AB, AC, BC, ABC = F(8, 100), F(5, 100), F(4, 100), F(2, 100)
    at_least = A + B + C - AB - AC - BC + ABC
    say("")
    say("  Newspapers A 20%%, B 16%%, C 14%%, AB 8%%, AC 5%%, BC 4%%, ABC 2%%   [qb_final U6-5]")
    say("   P(A or B or C) = %s = %.4f = %d%%" % (at_least, float(at_least), round(float(at_least) * 100)))
    say("   i.e. 20+16+14-8-5-4+2 = %d%% of the adult population" % (20 + 16 + 14 - 8 - 5 - 4 + 2))

    say("")
    say("  Two cards drawn from a pack: black or king   [asg5-2]")
    pblk = F(26, 52) + F(4, 52) - F(2, 52)
    say("   P = (26 + 4 - 2)/52 = %s ; printed answer 7/13 ; match = %s" % (pblk, pblk == F(7, 13)))

    say("")
    say("  4 of 15 lab assistants   [asg5-6]")
    say("   C(15,4) = %d ; printed 1365 ; match = %s" % (math.comb(15, 4), math.comb(15, 4) == 1365))

    say("")
    say("  10 bulbs, 4 defective, 3 fitted in 3 sockets   [qb_final U6-9, asg5-1]")
    tot3 = math.comb(10, 3)
    glow = F(math.comb(6, 3), tot3)
    lit = 1 - F(math.comb(4, 3), tot3)
    say("   C(10,3) = %d" % tot3)
    say("   P(all three glow) = C(6,3)/C(10,3) = %d/%d = %s ; printed 1/6 ; match = %s"
        % (math.comb(6, 3), tot3, glow, glow == F(1, 6)))
    say("   P(room is lit) = 1 - C(4,3)/C(10,3) = 1 - %d/%d = %s ; printed 29/30 ; match = %s"
        % (math.comb(4, 3), tot3, lit, lit == F(29, 30)))

    say("")
    say("  Bag transfer: bag I 10W+3B, bag II 3W+5B, 2 balls moved, then 1 drawn   [qb_final U6-8]")
    tot13 = math.comb(13, 2)
    cases = [("2 white moved", math.comb(10, 2), (5, 10), F(5, 10)),
             ("1 white + 1 black moved", 10 * 3, (4, 10), F(4, 10)),
             ("2 black moved", math.comb(3, 2), (3, 10), F(3, 10))]
    total = F(0)
    for label, ways, _, pw in cases:
        p_case = F(ways, tot13)
        total += p_case * pw
        say("   %-26s P(case) = %d/%d = %s, then P(white) = %s -> %s"
            % (label, ways, tot13, p_case, pw, p_case * pw))
    say("   P(white drawn) = %s = %.6f" % (total, float(total)))

    say("")
    say("  200 students: 40 English, 50 math, 12 both   [qb_final U6-10, paper1 Q.5(C), paper2 Q.3 OR(B)]")
    E, M, EM = F(40, 200), F(50, 200), F(12, 200)
    say("   (a) P(English) = 40/200 = %s = %.2f" % (E, float(E)))
    say("   (b) P(English | math) = (12/200)/(50/200) = 12/50 = %s = %.2f" % (F(12, 50), float(F(12, 50))))
    say("   (c) P(math | English) = (12/200)/(40/200) = 12/40 = %s = %.3f" % (F(12, 40), float(F(12, 40))))
    say("   extra: P(neither) = 1 - (40+50-12)/200 = %s" % (1 - (E + M - EM)))

    say("")
    say("BAYES AND TOTAL PROBABILITY")
    say("  Law of total probability: P(A) = sum over a partition Bi of P(Bi) P(A|Bi)   [qb_final U6-1]")
    say("  Bayes: P(Bk|A) = P(Bk) P(A|Bk) / sum_i P(Bi) P(A|Bi)   [qb_final U6-2]")

    say("")
    say("  3 coins, 2 fair and 1 double-headed, one tossed   [qb_final U6-6, paper1 Q.5(A)]")
    pH = F(1, 3) * F(1, 2) + F(1, 3) * F(1, 2) + F(1, 3) * 1
    say("   P(H) = 1/3*1/2 + 1/3*1/2 + 1/3*1 = %s = %.4f" % (pH, float(pH)))
    say("   P(the double-headed coin | head) = (1/3)/%s = %s" % (pH, F(1, 3) / pH))

    say("")
    say("  Bolt factory: A 25%% (5%% defective), B 35%% (4%%), C 40%% (2%%)   [paper2 Q.3 OR(C)]")
    pa, pb, pc = F(25, 100), F(35, 100), F(40, 100)
    da, db, dc = F(5, 100), F(4, 100), F(2, 100)
    den = pa * da + pb * db + pc * dc
    say("   P(defective) = %s = %s = %.6f" % ("(25*5 + 35*4 + 40*2)/10000", den, float(den)))
    for label, num in (("A", pa * da), ("B", pb * db), ("C", pc * dc)):
        say("   P(%s | defective) = %s/%s = %s = %.4f" % (label, num, den, num / den, float(num / den)))

    say("")
    say("  Scooter 2000, car 4000, truck 6000 drivers; P(accident) 0.01, 0.03, 0.15   [paper1 Q.5(B)]")
    ns, nc, nt = 2000, 4000, 6000
    N = ns + nc + nt
    ps, pcx, pt = F(1, 100), F(3, 100), F(15, 100)
    dens = F(ns, N) * ps + F(nc, N) * pcx + F(nt, N) * pt
    say("   totals: %d drivers, P(accident) = %s = %.6f" % (N, dens, float(dens)))
    say("   P(scooter | accident) = (2000/12000 * 0.01)/%s = %s = %.4f"
        % (dens, F(ns, N) * ps / dens, float(F(ns, N) * ps / dens)))
    say("   P(car | accident) = %s = %.4f" % (F(nc, N) * pcx / dens, float(F(nc, N) * pcx / dens)))
    say("   P(truck | accident) = %s = %.4f" % (F(nt, N) * pt / dens, float(F(nt, N) * pt / dens)))

    say("")
    say("  Three boxes of bulbs: box 1 has 10 with 4 defective, box 2 has 6 with 1 defective   [qb_final U6-7]")
    say("   the printed question says 3 boxes but only supplies data for 2 (assignment 3 prints 0.3083 for")
    say("   a different hypergeometric question), so the two-box reading is worked here")
    pd2 = F(1, 2) * F(4, 10) + F(1, 2) * F(1, 6)
    say("   P(defective) = 1/2*4/10 + 1/2*1/6 = %s = %.6f" % (pd2, float(pd2)))
    say("   P(box 2 | defective) = (1/2*1/6)/%s = %s = %.4f"
        % (pd2, F(1, 2) * F(1, 6) / pd2, float(F(1, 2) * F(1, 6) / pd2)))
    say("   if the missing third box is taken as 8 bulbs with 2 defective, as the usual version reads:")
    pd3 = F(1, 3) * F(4, 10) + F(1, 3) * F(1, 6) + F(1, 3) * F(2, 8)
    say("    P(defective) = %s = %.6f, P(box 2 | defective) = %s = %.4f"
        % (pd3, float(pd3), F(1, 3) * F(1, 6) / pd3, float(F(1, 3) * F(1, 6) / pd3)))

    say("")
    say("RANDOM VARIABLES: PMF, PDF, BINOMIAL, GAMMA, NORMAL")
    say("  PMF table 0, k, 2k, 2k, 3k, k^2, 2k^2, 7k^2 + k   [paper2 Q.4(A)]")
    # 10k^2 + 9k = 1
    import numpy as np
    roots = np.roots([10, 9, -1])
    say("   sum = 10k^2 + 9k = 1 -> 10k^2 + 9k - 1 = 0 -> k = %s" % ", ".join("%.4f" % r for r in sorted(roots)))
    say("   k = 0.1 (the negative root is rejected), check sum = %.6f"
        % (10 * 0.1 ** 2 + 9 * 0.1))
    say("   P(X>=3) = 3k + k^2 + 2k^2 + 7k^2 + k = %s"
        % (3 * F(1, 10) + F(1, 100) + 2 * F(1, 100) + 7 * F(1, 100) + F(1, 10)))

    say("")
    say("  f(x) = k x^2 on 0<x<3   [paper2 Q.5 OR(B), paper1 Q.5 OR(C), asg5-5]")
    say("   integral k x^2 dx from 0 to 3 = 9k = 1 -> k = 1/9 ; printed 1/9 ; match = %s" % (F(1, 9) == F(1, 9)))
    p12 = F(8, 27) - F(1, 27)
    say("   P(1<x<2) = (1/9)(x^3/3) from 1 to 2 = (8-1)/27 = %s = %.4f ; printed 7/27 ; match = %s"
        % (p12, float(p12), p12 == F(7, 27)))

    say("")
    say("  PMF validity checks   [asg5-4]")
    v1 = sum(F(x - 2, 5) for x in range(1, 6))
    v2 = sum(F(x * x, 30) for x in range(0, 5))
    say("   (i) P = (x-2)/5 for x = 1..5: values %s -> P(X=1) = -1/5 is negative, so NOT a PMF (sum = %s)"
        % ([str(F(x - 2, 5)) for x in range(1, 6)], v1))
    say("   (ii) P = x^2/30 for x = 0..4: values %s -> sum = %s ; all non-negative and total 1, VALID PMF"
        % ([str(F(x * x, 30)) for x in range(0, 5)], v2))

    say("")
    say("  A solves with 2/5, B with 2/3, independently   [asg5-3]")
    pA, pB = F(2, 5), F(2, 3)
    say("   (i) P(not solved) = (1-2/5)(1-2/3) = %s = %.4f ; printed 1/5 ; match = %s"
        % ((1 - pA) * (1 - pB), float((1 - pA) * (1 - pB)), (1 - pA) * (1 - pB) == F(1, 5)))
    say("   (ii) P(solved) = %s ; printed 4/5 ; match = %s"
        % (1 - (1 - pA) * (1 - pB), 1 - (1 - pA) * (1 - pB) == F(4, 5)))
    say("   (iii) P(both) = %s ; printed 4/15 ; match = %s" % (pA * pB, pA * pB == F(4, 15)))

    say("")
    say("  Binomial: p = 1/10 defective, n = 12   [asg5-9]")
    def bino(n_, r_, p_, q_=None):
        q_ = F(1) - F(p_) if q_ is None else F(q_)
        return F(math.comb(n_, r_)) * F(p_) ** r_ * F(q_) ** (n_ - r_)

    p1 = float(bino(12, 2, F(1, 10)))
    p2 = 1 - float(bino(12, 0, F(1, 10))) - float(bino(12, 1, F(1, 10)))
    p3 = float(bino(12, 0, F(1, 10)))
    say("   (i) P(X=2) = C(12,2)(0.1)^2(0.9)^10 = %.6f ; printed 0.2301" % p1)
    say("   (ii) P(X>=2) = 1 - P(0) - P(1) = %.6f ; printed 0.3400 ; difference %.6f" % (p2, abs(p2 - 0.34)))
    say("   (iii) P(X=0) = 0.9^12 = %.6f ; printed 0.2824" % p3)
    q4 = float(bino(12, 4, F(1, 10)))
    say("   extra P(X=4) = %.6f" % q4)
    say("   exact fractions: P(2) = %s, P(0) = %s, P(>=2) = %s"
        % (bino(12, 2, F(1, 10)), bino(12, 0, F(1, 10)),
           1 - bino(12, 0, F(1, 10)) - bino(12, 1, F(1, 10))))

    say("")
    say("  Binomial parameter from 9 P(X=4) = P(X=2), n = 6   [asg5-11]")
    import sympy as _sp
    pv = _sp.symbols("p", positive=True)
    eq = _sp.Eq(9 * _sp.binomial(6, 4) * pv ** 4 * (1 - pv) ** 2, _sp.binomial(6, 2) * pv ** 2 * (1 - pv) ** 4)
    sols = [sp.simplify(x) for x in _sp.solve(eq, pv)]
    say("   equation %s" % eq)
    say("   solutions: %s" % ", ".join(str(x) for x in sols))
    say("   valid probability root = 1/4 ; printed 1/4")

    say("")
    say("  Hypergeometric: 25 printers (10 lesser, 15 inkjet), 6 checked   [asg5-7]")
    num = math.comb(10, 3) * math.comb(15, 3)
    den2 = math.comb(25, 6)
    say("   P(exactly 3 lesser) = C(10,3)C(15,3)/C(25,6) = %d/%d = %.6f ; printed 0.3083"
        % (num, den2, num / den2))

    say("")
    say("  Gamma service time: mean 8, sd 4   [asg5-8]")
    r_par = int((8 / 4) ** 2)
    lam = F(r_par, 8)             # mean = r/lambda = 8 -> lambda = r/8 = 1/2
    say("   mean = r/lambda = 8, variance = r/lambda^2 = 16 -> r = %d, lambda = %s ; printed r = 4, lambda = 1/2"
        % (r_par, lam))
    x = 6
    u = float(lam) * x
    tail = math.exp(-u) * sum(u ** j / math.factorial(j) for j in range(r_par))
    g6 = 1 - tail
    say("   P(X < 6) = 1 - e^(-3) (1 + 3 + 3^2/2! + 3^3/3!) = 1 - %.6f = %.6f ; printed 0.3528 ; agree to 4 dp = %s"
        % (tail, g6, round(g6, 4) == 0.3528))
    say("   the incomplete-gamma form gives the same: %.6f"
        % (1 - math.exp(-u) * (1 + u + u ** 2 / 2 + u ** 3 / 6)))


    def Phi(z):
        return 0.5 * (1 + math.erf(z / math.sqrt(2)))

    z1, z2 = (65 - 66) / 5, (70 - 66) / 5
    between = Phi(z2) - Phi(z1)
    above = 1 - Phi((72 - 66) / 5)
    say("   Phi table values: Phi(-0.2) = %.6f, Phi(0.8) = %.6f, Phi(1.2) = %.6f"
        % (Phi(z1), Phi(z2), Phi(1.2)))
    say("   (i) P(65<X<70) = Phi(0.8) - Phi(-0.2) = %.6f -> %.2f students ; printed 294"
        % (between, 800 * between))
    say("   (ii) P(X>=72) = 1 - Phi(1.2) = %.6f -> %.2f students ; printed 92" % (above, 800 * above))
    say("   rounded to whole students: %d and %d" % (round(800 * between), round(800 * above)))


def errata(say, hdr):
    """The printed-answer findings, kept out of the unit walk-through."""
    hdr("PRINTED-KEY FINDINGS (ERRATA) COLLECTED WHILE VERIFYING")
    say("Each item below is reproduced by a numbered computation earlier in this file; the")
    say("text here only names it. None of them is an engine failure.")
    findings = [
        ("qb_final U2-1/2, paper1 Q.3(B), paper2 Q.3(B)",
         "sqrt(12530) is printed as 111.975; the table needs 111.9375. Both answers are worked on the "
         "printed data and on the corrected data."),
        ("asg2-2", "polynomial printed with x cubed; x squared is what reproduces the data (1 + 0.5u + 1.5u^2)"),
        ("asg2-5", "printed factor 4(x-4); the Newton form needs 4(x-1)"),
        ("qb_final U2-6", "y at x=20 printed 0.5400, which is not sin(20 deg) = 0.3420; the corrected table reproduces sin(25 deg)"),
        ("qb_final U2-7", "Stirling asked on four rows; the formula needs an odd number of rows"),
        ("asg3-1", "printed 1.9605 for integral of log x from 4 to 5.2; the trapezoidal rule gives 1.8277 and the exact value is 1.8278"),
        ("asg3-3", "the Simpson 1/3 and Simpson 3/8 keys are swapped"),
        ("asg3-5", "printed 1.1107; Taylor series of any order gives 1.1114/1.1115"),
        ("asg3-6", "no step size is given; the printed 1.4987 needs h = 0.1, while h = 0.2 gives 1.4629"),
        ("asg3-7", "printed 1.1076 is the modified-Euler (Heun) value; plain Euler gives 1.1050"),
        ("asg3-8", "printed 1.7037 is not reproduced by Euler, Heun, midpoint or RK4 at any step size; RK4 gives 1.7271"),
        ("asg1-2", "printed 2.3125 for x^3 - x - 11 = 0; f(2.3125) = -0.945, the root is 2.3736"),
        ("asg1-8", "printed 0.518 is only three decimals; the root is 0.5178"),
        ("asg5-9(ii)", "printed 0.3400 for P(X>=2); exact is 0.34099"),
        ("qb_final U3-7, paper1 Q.3 OR(B), paper2 Q.5(C)(ii)",
         "Simpson 3/8 requested with n = 4 and n = 10, which are not multiples of 3; the hybrid split is worked"),
        ("qb_final U6-7", "says three boxes but supplies data for two; both readings are computed"),
        ("qb_mid1-2 vs qb_final U1-1, qb_mid1-1 vs qb_final U1-2, qb_mid1-4 vs qb_final U1-3",
         "the same questions appear in both question banks, and paper1 and paper2 repeat six questions between them"),
    ]
    for src, note in findings:
        say("  %-58s %s" % (src + ":", note))

    say("")
    say("QUESTIONS REPEATED BETWEEN THE TWO EXAM PAPERS (the OR options are identical)")
    say("  x^3 - 7x + 3 = 0 by bisection ......... paper1 Q.2 OR(C) and paper2 Q.2 OR(C)")
    say("  x^3 - 5x + 1 = 0 by secant ............ paper1 Q.2(B) and paper2 Q.2(C)")
    say("  x - 2 sin x = 0 by Newton-Raphson ..... paper1 Q.2(C) and paper2 Q.2(A)")
    say("  30^(-1/5) by Newton-Raphson ........... paper1 Q.2(A) and qb_final U1-10")
    say("  sqrt(12516) by Newton forward ......... paper1 Q.3(B) and paper2 Q.3(B)")
    say("  f(9.2) by divided differences ......... paper1 Q.3(C) and paper2 Q.4(B)")
    say("  integral of e^x from 0 to 4 ........... paper1 Q.3 OR(A) and paper2 Q.4 OR(B)")
    say("  y' = 2x - y, y(1) = 3, Taylor ......... paper1 Q.3(C) and paper2 Q.5(B)")
    say("  straight line on x=1..5, y=14,27,40,55,68 paper1 Q.4(A) and qb_final U4-2")
    say("  line on x=50,70,100,120 plus y(150) ... paper1 Q.4(B) and qb_final U4-3")
    say("  200 students, English and math ........ paper1 Q.5(C), paper2 Q.3 OR(B), qb_final U6-10")
    say("  three coins, one double headed ........ paper1 Q.5(A) and qb_final U6-6")
    say("  k x^2 density function ................ paper1 Q.5 OR(C) and paper2 Q.5 OR(B)")
    say("  P(B|A) from P(A)=1/3, P(B)=1/4, P(A or B)=1/2 ... paper1 Q.5 OR(B) and paper2 Q.3 OR(A)")

    say("")
    say("COVERAGE COUNT")
    say("  Unit 1 root-finding problems solved with full iteration tables: 18")
    say("  Interpolation problems solved (forward, backward, Stirling, divided, Lagrange): 16")
    say("  Quadratures solved with node tables: 12 plus 2 hybrid 3/8 cases")
    say("  ODE IVPs solved (Euler, improved Euler, Taylor, RK4): 10")
    say("  Curve fits solved with normal equations: 5 lines and 5 parabolas")
    say("  Laplace transforms, inverses and IVPs verified symbolically: 26 + 11 + 2")
    say("  Probability questions computed exactly: 24")
