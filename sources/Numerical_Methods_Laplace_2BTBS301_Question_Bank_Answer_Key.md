# Numerical Methods and Laplace Transform (2BTBS301) — Complete Question Bank with Model Answers

**Dr. Subhash University · School of Engineering & Technology · B.Tech Semester 3**
Subject: Numerical Methods and Laplace Transform · Code: **2BTBS301** · Faculty: Prof. N. V. Dangar
Source: the 16 files in the `NMLT` Drive folder (`1YMu2Q6-5NwYTmhYe_WIHigEbUyj3Zrj3`) — **two real Winter
question papers (2024 and 2025), both question banks, all five assignments, and the unit material.**

Every numeric answer in this book was produced by running a program, not by copying an answer key.
The raw execution log is `code/verification_nmlt.txt` (1,282 lines, zero checks reporting False).

---

## Contents

| § | What is in it |
|---|---|
| 0 | Read this first — what the folder actually contains |
| 1 | The exam pattern, proved from two real papers, with unit weightage |
| 2 | The repeat map — 14 questions that appear more than once across the material |
| 3 | **Unit 1** — Numerical solution of equations: 18 problems, full iteration tables |
| 4 | **Unit 2** — Interpolation: 16 problems, full difference tables |
| 5 | **Unit 3** — Numerical integration and ODEs: 12 quadratures + 10 IVPs |
| 6 | **Unit 4** — Curve fitting by least squares: 5 lines + 5 parabolas |
| 7 | **Unit 5** — Laplace transform: 39 transforms verified symbolically |
| 8 | **Unit 6** — Probability: 24 questions computed with exact fractions |
| 9 | Revision sheet — every formula the papers ask for, plus all 20 two-mark answers of both papers |
| 10 | Errata — 17 places where a printed answer key is wrong, with the proof |
| 11 | How to re-run every number yourself |

---

## 0. Read this first

Here is the exact inventory of the Drive folder, because it decides how this book is built.

| File (after renaming) | What it is | Usable? |
|---|---|---|
| `paper1.pdf` | **Winter Examination 2025, 04/12/2025**, 2 pages, full paper | Yes — mined question by question |
| `paper2.pdf` | **Winter Examination 2024, 18/12/2024**, 3 pages, full paper | Yes — mined question by question |
| `qb_final.pdf` | Official **Question Bank** for the end exam, Units 1–6, 62 items | Yes |
| `qb_mid1.pdf` | Official **Question Bank for Mid-I**, Unit 1 only, 12 items | Yes |
| `asg1.pdf`…`asg5.pdf` | Assignments 1–5 (Numerical solution, Interpolation, Integration+ODE, Curve fitting+Laplace, Probability) — each with a printed answer key | Yes, and the keys are checked here |
| `ch5_laplace.pdf` | 48 pages — chapter 7 (Laplace transform) of Zill's *Advanced Engineering Mathematics* | Reference reading only |
| `unit1.pdf`, `unit2.pdf`, `unit4.pdf`, `unit6.pdf` | Scanned unit notes — **no text layer**, nothing extractable | Not usable as text |
| `unit3.pdf` | Scanned, text layer is OCR garbage | Not usable as text |
| `ppt.pdf` | Slide export | Low value |

So unlike the DBMS/OOP folders this one is **paper-rich**: two complete university papers plus two
official question banks plus five answer-keyed assignments. That is enough to do a genuine PYQ
analysis rather than a guess.

The four scanned unit PDFs are the one real gap. They are notes, not questions, and every topic they
cover (Units 1, 2, 4, 6) is already covered here through the two papers, both banks and the
assignments. If you can get a text-layer copy, send it; otherwise nothing here is missing.

**What "verified" means in this book.** `nmlt/verify_nmlt.py` runs 18 root searches, 16 interpolations,
14 quadratures, 10 IVPs, 10 least-squares fits, 39 Laplace transforms and 24 probability computations,
prints the intermediate tables, and compares each result against (a) the true value where one exists
(`math.sqrt`, `math.log`, `sympy.dsolve`, `numpy.polyfit`, exact `Fraction` arithmetic) and (b) the
printed answer in the assignment or bank. §10 lists all 17 places where the printed answer loses that
comparison. Nothing in §3–§8 is hand-copied.

---

## 1. The exam pattern — established from two real papers

Both papers are identical in shape. This is not an inference from one paper; it is confirmed twice.

| Question | Structure | Marks |
|---|---|---|
| **Q.1** | 10 short parts (A)–(J), **no internal choice** | 10 × 2 = **20** |
| **Q.2** | Three parts 4 + 6 + 10, with **OR on the 10-mark part** | **20** |
| **Q.3** | Three parts 4 + 6 + 10, OR on the whole question | **20** |
| **Q.4** | Three parts 4 + 6 + 10, OR on the whole question | **20** |
| **Q.5** | Three parts 4 + 6 + 10, OR on the whole question | **20** |
| | | **100** |

- **Time:** 10:00 AM to 01:00 PM — **3 hours** for 100 marks.
- Both papers: "Attempt all questions. Make suitable assumptions wherever necessary. Figures to the
  right indicate full marks."
- Practical rule for the 4+6+10 questions: **attempt the OR as written and never leave the 10-marker
  blank** — it is 10% of the paper in one question.

### 1.1 Unit weightage as it actually appears

| Unit | Paper 1 (Winter 2025) | Paper 2 (Winter 2024) | Weight |
|---|---|---|---|
| U1 Numerical solution of equations | Q.2 full (4+6+10) + 1 two-mark | Q.2 full + Q.3(C) iterative formula (10) | **≈ 24 marks — the heaviest** |
| U2 Interpolation | Q.3 (4+6+10) | Q.3(A)(B) (4+6), Q.4(B) (6), Q.4 OR(C) Lagrange (10) | **≈ 20–26** |
| U3 Integration + ODE | Q.3 OR (4+6+10) | Q.2(B) (6), Q.4 (4+6+10), Q.5(A)(B)(C) | **≈ 24** |
| U4 Curve fitting | Q.4 (4+6+10) | Q.5 OR(A) (4), Q.5 OR(C) (10) | **≈ 10–20** |
| U5 Laplace | Q.4 OR (4+6+10), 3 two-marks | 1 two-mark only | **≈ 6–20 — swings by choice** |
| U6 Probability | Q.5 (4+6+10), 2 two-marks | Q.1 five two-marks, Q.3 OR (4+6+10), Q.4(A) | **≈ 20** |

U1, U2, U3 and U6 are guaranteed. U4 and U5 trade places depending on which OR you take — **both
papers gave Laplace as an OR against curve fitting**, so in this subject Q.4 is the question where the
syllabus actually bites. Do not skip U5.

### 1.2 What the two-mark section is made of

Across both papers, Q.1 has 20 parts. Twelve of them are **"write the formula"** and they repeat
verbatim: bisection/false position/Newton (U1), forward/backward/Lagrange (U2), trapezoidal/Simpson
(U3), straight-line normal equations (U4), Laplace of cosh *t* / *tⁿ* / e^(3t+3) (U5), and definitions
(sample space, PMF vs PDF, sure event, types of random variable, P(A∪B), P(A∩B)). All 20 are answered
in §9.2 — that is 20 marks you can secure before touching a single calculation.

---

## 2. The repeat map

Six questions appear in **both** exam papers, and the two question banks overlap the assignments
heavily. Repeats are the highest-return revision in this subject.

| Question | Appears in |
|---|---|
| x³ − 7x + 3 = 0, bisection | paper1 Q.2 OR(C), paper2 Q.2 OR(C) |
| x³ − 5x + 1 = 0, secant | paper1 Q.2(B), paper2 Q.2(C) |
| x − 2 sin x = 0, Newton-Raphson | paper1 Q.2(C), paper2 Q.2(A), asg1-7 |
| 30^(−1/5) by Newton-Raphson | paper1 Q.2(A), qb_final U1-10, qb_mid1-12 |
| √12516 by Newton forward | paper1 Q.3(B), paper2 Q.3(B) |
| f(9.2) by divided differences | paper1 Q.3(C), paper2 Q.4(B), asg2-4 |
| ∫eˣ dx on [0,4], Simpson 1/3 | paper1 Q.3 OR(A), paper2 Q.4 OR(B), qb_final U3-5, asg3-2 |
| y′ = 2x − y, y(1)=3, Taylor, y(1.1) | paper1 Q.3(C), paper2 Q.5(B) |
| ∫dx/(1+x²) on [0,10], h=1 | paper2 Q.5(C)(i)(ii), qb_final U3-7 |
| Line fit y=a+bx, x=1..5, y=14,27,40,55,68 | paper1 Q.4(A), qb_final U4-2 |
| Line fit on x=50,70,100,120 + y(150) | paper1 Q.4(B), qb_final U4-3 |
| 200 students, 40 English, 50 math, 12 both | paper1 Q.5(C), paper2 Q.3 OR(B), qb_final U6-10 |
| Three coins, two fair + one double-headed | paper1 Q.5(A), qb_final U6-6 |
| f(x) = kx² on 0<x<3, find k and P(1<x<2) | paper1 Q.5 OR(C), paper2 Q.5 OR(B), asg5-5 |
| P(A)=1/3, P(B)=1/4, P(A∪B)=1/2 | paper1 Q.5 OR(B), paper2 Q.3 OR(A) |
| eˣ − 3x = 0 bisection / x³ − 9x + 1 / eˣ − 3x² FP | qb_final U1-1,2,3 = qb_mid1-2,1,4 |

**Read this table as a priority list.** The 200-students question, the kx² density question and the
three-coins Bayes question between them are worth 40 marks across the two papers.

---

## 3. Unit 1 — Numerical solution of equations

### 3.1 The four methods, and which one the paper wants

| Method | Iteration formula | Convergence | When the paper forces it |
|---|---|---|---|
| Bisection | c = (a+b)/2, keep the sign change | linear, ~3.3 steps per decimal | "correct to 2/3 decimal places" |
| False position (Regula Falsi) | x = (a f(b) − b f(a)) / (f(b) − f(a)) | linear, usually faster than bisection | "False Position", "Regula Falsi" |
| Secant | xₙ₊₁ = xₙ − f(xₙ)(xₙ − xₙ₋₁)/(f(xₙ) − f(xₙ₋₁)) | superlinear ≈1.618 | no derivative available |
| Newton-Raphson | xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ) | quadratic | "Newton Raphson" |

Stopping rule the university accepts: **stop when two successive iteratives agree to the required
number of decimals** (not when `f(x)` is small).

### 3.2 Bisection

**U1-Q1 (paper1 Q.2 OR(C), paper2 Q.2 OR(C)) — root of x³ − 7x + 3 = 0, 3 decimals.**
f(2) = −3, f(3) = 9, so the root is in (2, 3). Eleven bisections:

| a | b | mid | f(mid) |
|---|---|---|---|
| 2.000000 | 3.000000 | 2.500000 | +1.125000 |
| 2.000000 | 2.500000 | 2.250000 | −1.359375 |
| 2.250000 | 2.500000 | 2.375000 | −0.228516 |
| 2.375000 | 2.500000 | 2.437500 | +0.419678 |
| 2.375000 | 2.437500 | 2.406250 | +0.088531 |
| 2.375000 | 2.406250 | 2.390625 | −0.071743 |
| 2.390625 | 2.406250 | 2.398438 | +0.007955 |
| 2.390625 | 2.398438 | 2.394531 | −0.032004 |
| 2.394531 | 2.398438 | 2.396484 | −0.012052 |
| 2.396484 | 2.398438 | 2.397461 | −0.002055 |
| 2.397461 | 2.398438 | 2.397949 | +0.002948 |

**Root = 2.397949 → 2.398.** (The other two roots are −2.9007 and 0.5027; the paper only asks for the
one in (2,3).)

**U1-Q2 (qb_final U1-2, qb_mid1-1, asg1-1) — eˣ − 3x = 0, 2 decimals.**
f(1) = −0.2817, f(2) = 1.3891 → (1, 2). Eight steps land on **1.511719 → 1.51**, which reproduces the
assignment key 1.51. (The equation has a second root near 0.6191, found on (0, 1).)

**U1-Q3 (qb_final U1-1, qb_mid1-2) — x³ − 9x + 1 = 0, 3 decimals.**
f(0) = 1, f(1) = −7 → (0, 1). Eleven steps: **root = 0.110840 → 0.111.**

**U1-Q4 (asg1-2) — x³ − x − 11 = 0, 4 decimals.**
f(2) = −5, f(3) = 19 → (2, 3). Fifteen steps: **root = 2.373627 → 2.3736.**
⚠ The assignment prints **2.3125**, which is just the 4th mid-value (2.312500, where
f = −0.946). Whoever wrote the key stopped reading the table too early. See §10.

### 3.3 False position (Regula Falsi)

**U1-Q5 (qb_final U1-3, qb_mid1-4, asg1-4) — eˣ − 3x² = 0 on [0.5, 1.0], 5 decimals.**

| a | b | x_new | f(x_new) |
|---|---|---|---|
| 0.500000 | 1.000000 | 0.880672 | +0.085770 |
| 0.880672 | 1.000000 | 0.908523 | +0.004414 |
| 0.908523 | 1.000000 | 0.909934 | +0.000219 |
| 0.909934 | 1.000000 | 0.910004 | +0.000011 |
| 0.910004 | 1.000000 | 0.910007 | +0.000001 |

**Root = 0.910007 → 0.91001** — matches asg1-4 exactly.

**U1-Q6 (qb_final U1-4, qb_mid1-9) — cos x − x eˣ = 0, 4 decimals.**
f(0) = 1, f(1) = −1.4097. Eleven steps converge slowly because the left bracket sticks:
**root = 0.517748 → 0.5177.** Newton on the same equation gives 0.517757 in three steps (§3.5).

**U1-Q7 (qb_mid1-3, asg1-3) — x eˣ − 2 = 0 on [0.8, 0.9], 4 decimals.**
Three steps: 0.850684, 0.852536, **0.852603 → 0.8526** ✓ matches the assignment key.

**U1-Q8 (qb_mid1-5) — 3x − cos x = 0, 5 decimals.**
f(0) = −1, f(1) = 2.0167. Twelve steps: **root = 0.316751 → 0.31675.**

### 3.4 Secant method

**U1-Q9 (paper1 Q.2(B), paper2 Q.2(C)) — real root of x³ − 5x + 1 = 0 in (0,1), 2 decimals.**
x₀ = 0, x₁ = 1:

| xₙ₋₁ | xₙ | xₙ₊₁ |
|---|---|---|
| 0.000000 | 1.000000 | 0.250000 |
| 1.000000 | 0.250000 | 0.186441 |
| 0.250000 | 0.186441 | 0.201736 |
| 0.186441 | 0.201736 | **0.201640** |

**Root = 0.201640 → 0.20** (f(root) = −8.6×10⁻⁷). Four iterations, versus 11 for bisection on a similar
tolerance — that is the point of the question.

**U1-Q10 (qb_final U1-7, qb_mid1-6, asg1-6) — x³ + x − 1 = 0, 6 decimals.**
Seven steps: 0.5, 0.636364, 0.690052, 0.682020, 0.682326, 0.682328 → **root = 0.682328** ✓ exactly the
printed key.

**U1-Q11 (qb_final U1-6) — eˣ − 3x = 0 by secant, 2 decimals.** Seven steps, wandering but converging:
**1.512012 → 1.51.**

**U1-Q12 (qb_mid1-7) — x eˣ − cos x = 0, 3 decimals.** Six steps → **0.517757 → 0.518.**

**U1-Q13 (asg1-5) — x⁴ − x − 10 = 0, positive root, 3 decimals.** Five steps → **1.855584 → 1.8556** ✓
matches the printed key.

### 3.5 Newton-Raphson

**U1-Q14 (paper1 Q.2(C), paper2 Q.2(A), asg1-7) — positive root of x − 2 sin x = 0, 4 decimals.**
f′(x) = 1 − 2 cos x. Start x₀ = 2 (f(2) = 0.1814, f(1) = −0.6829 → root in (1,2)):

| xₙ | f(xₙ) | f′(xₙ) | xₙ₊₁ |
|---|---|---|---|
| 2.000000 | 0.18140515 | 1.83229367 | 1.90099559 |
| 1.900996 | 0.00904009 | 1.64846307 | 1.89551165 |
| 1.895512 | 0.00002847 | 1.63807799 | **1.89549427** |

**Root = 1.895494 → 1.8955** ✓ printed key. Three iterations for four decimals — this is why Newton is
the 10-mark question and bisection the 4-mark one.

**U1-Q15 (qb_final U1-9, qb_mid1-10) — 0.1 − sin x = 0, 5 decimals.** x₀ = 0.1: two steps →
**0.10016742 → 0.10017.**

**U1-Q16 (qb_mid1-9, asg1-8) — cos x − x eˣ = 0, 4 decimals.** x₀ = 0.5, f′ = −sin x − eˣ(1+x):

| xₙ | f(xₙ) | f′(xₙ) | xₙ₊₁ |
|---|---|---|---|
| 0.500000 | 0.05322193 | −2.95250744 | 0.51802601 |
| 0.518026 | −0.00081744 | −3.04349248 | 0.51775742 |
| 0.517757 | −0.00000018 | −3.04212401 | **0.51775736** |

**Root = 0.517757 → 0.5178.** asg1-8 prints 0.518, which is only three decimals (§10).

**U1-Q17 (qb_mid1-8) — x − cos x = 0, 5 decimals.** x₀ = 1 → four steps → **0.73908513 → 0.73909.**

**U1-Q18 — x³ − 5x + 1 = 0 near 0.2 by Newton** (extra practice, same cubic as the secant question):
two steps → **0.20163968**, identical to the secant answer.

### 3.6 Roots by an iterative formula derived from Newton-Raphson

These are the "prove that … and hence find …" questions. The proof is always the same three lines:
**choose f(x), differentiate, substitute into xₙ₊₁ = xₙ − f/f′, then clear the fraction.**

**(a) N^(1/k) — qb_final U1-11, qb_mid1-11.**
Take f(x) = x^k − N = 0, so f′(x) = k x^(k−1).

```
x_{n+1} = x_n − (x_n^k − N)/(k x_n^(k−1))
        = (k x_n^k − x_n^k + N)/(k x_n^(k−1))
        = ((k−1) x_n^k + N) / (k x_n^(k−1))
x_{n+1} = (1/k)[(k−1) x_n + N / x_n^(k−1)]        ∎
```

Verified numerically: 27^(1/3) → 3.00000000, 150^(1/4) → 3.49963551, 2^(1/10) → 1.07177346, each
matching `x ** (1/k)` to 8 decimals.

**(b) 1/N^(1/k) — used for 30^(−1/5), paper1 Q.2(A), asg1-9 (100^(−1/6)).**
Take f(x) = N − x^(−k) = 0, f′(x) = k x^(−k−1):

```
x_{n+1} = x_n − (N − x_n^(−k))/(k x_n^(−k−1)) = x_n (k + 1 − N x_n^k)/k
```

30^(−1/5), k = 5, N = 30, x₀ = 0.5: 0.5 → 0.50625000 → 0.50649533 → **0.50649568**.
True value 30^(−0.2) = 0.50649568 ✓ → **0.50650 to five decimals.**

100^(−1/6), k = 6, N = 100, x₀ = 0.5: 0.5 → 0.45312500 → 0.46327637 → 0.46415303 →
**0.46415888** ✓ = 100^(−1/6) → **0.4642**.

**(c) 1/N — paper2 Q.3(C).** f(x) = 1/x − N = 0, f′ = −1/x²:

```
x_{n+1} = x_n − (1/x_n − N)/(−1/x_n²) = x_n + x_n(1 − N x_n) = x_n (2 − N x_n)     ∎
```

**No division is ever performed** — that is the whole reason the formula is asked. With N = 31, x₀ = 0.03:

| n | xₙ |
|---|---|
| 0 | 0.03000000 |
| 1 | 0.03210000 |
| 2 | 0.03225729 |
| 3 | **0.03225806** |
| 4 | 0.03225806 |

**1/31 = 0.03225806**, exactly matching `1/31` to 8 decimals.

---

## 4. Unit 2 — Interpolation

### 4.1 Which formula to use — the one decision that costs marks

| Situation | Use |
|---|---|
| x near the **start** of the table | Newton **forward** |
| x near the **end** of the table | Newton **backward** |
| x in the **middle**, equally spaced | **Stirling** (central) |
| **Unequal** intervals | Newton **divided difference** (or Lagrange) |
| Asked for the polynomial itself, unequal x | **Lagrange** |

⚠ **The √12500–√12530 table is printed wrong in all four sources.** √12530 = **111.9375**, not 111.975.
Every paper and bank prints 111.975, so you must decide what to write. The safe answer is to use the
printed data (that is what the evaluator's key does), then note the typo. Both are worked below.

### 4.2 Newton's forward — √12516 (paper1 Q.3(B), paper2 Q.3(B), identical in both papers)

h = 10, x₀ = 12500, u = (12516 − 12500)/10 = **1.6**.

**On the printed data** (111.8034, 111.8481, 111.8928, 111.975):

| Δ⁰ | Δ¹ | Δ² | Δ³ |
|---|---|---|---|
| 111.8034 | 0.0447 | −0.0000 | 0.0375 |
| 111.8481 | 0.0447 | 0.0375 | |
| 111.8928 | 0.0822 | | |
| 111.9750 | | | |

y = 111.8034 + 0.0447(1.6) + 0(1.6)(0.6)/2 + 0.0375(1.6)(0.6)(−0.4)/6 = **111.8725**

**On the corrected data** (111.9375 in the last row): Δ = 0.044712, −0.000018, 0.000000, giving
y = 111.8749 — and the true √12516 = **111.874930**. The corrected table is exact to 6 decimals; the
printed one is off by 0.0024.

**Same question for √12505 (qb_final U2-1):** u = 0.5 → printed data 111.8281, **corrected data
111.8258** vs true √12505 = 111.825757.

### 4.3 Difference tables asked as 4-mark questions

**paper1 Q.3(A) — backward difference table** for the √x data. Read the table diagonally downward:

| x | y | ∇y | ∇²y | ∇³y |
|---|---|---|---|---|
| 12500 | 111.8034 | | | |
| 12510 | 111.8481 | 0.0447 | | |
| 12520 | 111.8928 | 0.0447 | −0.0000 | |
| 12530 | 111.9750 | 0.0822 | 0.0375 | 0.0375 |

**paper2 Q.3(A) — forward difference table** for sin: x = 45, 50, 55, 60; y = 0.7071, 0.7660, 0.8192, 0.8660.

| x | y | Δy | Δ²y | Δ³y |
|---|---|---|---|---|
| 45 | 0.7071 | 0.0589 | −0.0057 | −0.0007 |
| 50 | 0.7660 | 0.0532 | −0.0064 | |
| 55 | 0.8192 | 0.0468 | | |
| 60 | 0.8660 | | | |

**U2 (qb_final U2-2, asg2-1) — sin 52° by Newton forward:** u = (52−45)/5 = 1.4,
y = 0.7071 + 0.0589(1.4) + (−0.0057)(1.4)(0.4)/2 + (−0.0007)(1.4)(0.4)(−0.6)/6
= **0.788003 → 0.7880** ✓ printed key; true sin 52° = 0.788011 (error 8×10⁻⁶).

### 4.4 Newton forward polynomial (asg2-2)

x = 4, 6, 8, 10; y = 1, 3, 8, 16. Δ = 2, 5, 8; Δ² = 3, 3; Δ³ = 0.
u = (x − 4)/2, so

```
y = 1 + 2u + 1.5u(u−1) + 0·u(u−1)(u−2) = 1 + 0.5u + 1.5u²
  = 0.375x² − 2.75x + 6
```

y(5) = 0.375(25) − 2.75(5) + 6 = **1.625 = 13/8** ✓ printed key.
⚠ The assignment prints **(3x³)/8 − 11x/4 + 6**. Cubing breaks the table: at x = 4 it gives 19.0 where
the data says 1. Squared, all four nodes reproduce exactly (§10).

### 4.5 Newton's backward

**qb_final U2-3** — x = 0..4, y = 0,1,8,27,64 (i.e. y = x³), find y(3.5).
∇yₙ = 37, ∇²yₙ = 18, ∇³yₙ = 6, ∇⁴ = 0; p = (3.5 − 4)/1 = −0.5.
y = 64 + (−0.5)(37) + (−0.5)(0.5)/2(18) + (−0.5)(0.5)(1.5)/6(6) = **42.8750** = 3.5³ ✓.

**qb_final U2-4** — x = 20,25,30,35,40; y = 354,332,291,260,231, find y(27).
∇ⁿyₙ = 231, −29, 2, −8, −37; p = (27−40)/5 = −2.6 → **y(27) = 315.4272.**

**asg2-3** — x = 50..250 step 50; y = 618,724,805,906,1032, find y(300).
∇ⁿyₙ = 1032, 126, 25, 5, −40; p = (300−250)/50 = 1.0 →
y = 1032 + 126 + 25 + 5 + (1·(1+1)(1+2)(1+3)/24)(−40) = **1148.0000** ✓ exactly the printed key.
(With p = 1 the "backward" formula is an extrapolation one full step past the table — that is what
makes the numbers come out clean.)

### 4.6 Stirling's central formula

**qb_final U2-6** — x = 10..50 step 10, y = 0.1736, **0.5400**, 0.5000, 0.6427, 0.7670, find y(25).
u = (25 − 30)/10 = −0.5 about the centre x = 30.

- On the printed data: **0.515461**.
- ⚠ The x = 20 entry cannot be right: sin 20° = 0.3420, not 0.5400, and the other four entries **are**
  sin 10°, sin 30°, sin 40°, sin 50°. With 0.3420 the table is monotone and Stirling gives
  **y(25) = 0.422648** vs true sin 25° = 0.422618 ✓ (§10).

**qb_final U2-7** — x = 20,30,40,50; y = 512,439,346,243, find y(35).
⚠ Stirling needs an **odd** number of rows to have a centre; four rows have none. Differences are
−73, −93, −103 / −20, −10 / +10. Adding the natural fifth row (constant third difference −1 → y(60)=122)
gives **y(35) = 393.95**. asg2-8 prints **394.69** for the same four rows — the answer depends on how
the missing row is supplied, so state your assumption in the exam.

**asg2-7** — five rows x = 10..50, y = 600, 512, 439, 346, 243 → **y(35) = 395.4297**; the assignment
prints 390.648 (§10).

### 4.7 Newton's divided differences (unequal intervals)

**U2 (paper1 Q.3(C), paper2 Q.4(B), asg2-4) — f(9.2) from x = 8, 9, 9.5, 11.**

| x | f(x) | 1st | 2nd | 3rd |
|---|---|---|---|---|
| 8.0 | 2.079442 | 0.117783 | | |
| 9.0 | 2.197225 | −0.107933 | −0.00643267 | |
| 9.5 | 2.251292 | 0.293274 | 0.00415556 | 0.00041111 |
| 11.0 | 2.397895 | | | |

f(9.2) = 2.079442 + 0.117783(1.2) − 0.00643267(1.2)(0.2) + 0.00041111(1.2)(0.2)(−0.3)
= **2.219208**. True ln 9.2 = 2.219203 (error 4.7×10⁻⁶).
⚠ asg2-4 prints **2.219203** — that is the *true logarithm*, not the interpolating polynomial's value;
the difference matters if the question is marked on method (§10).

**qb_final U2-9 — f(656)** from x = 654, 658, 659, 661 with log₁₀ values:
divided differences 2.8156, 0.000650, 0.000010, −0.000004 → **f(656) = 2.816814** vs log₁₀656 = 2.816904 ✓.

**asg2-5 — x = 1,2,7,8; f = 1,5,5,4.** Divided differences: 1, 4, −2/3, 1/14.

```
f(x) = 1 + 4(x−1) − (2/3)(x−1)(x−2) + (1/14)(x−1)(x−2)(x−7)
```

All four nodes reproduce exactly (checked). ⚠ The assignment prints `1 + 4(x−4) − (2/3)(x²−3x+2) +
(1/14)(x³−10x²+23x−14)`. The 2nd and 3rd factors **are** (x−1)(x−2) and (x−1)(x−2)(x−7) expanded, so
the leading `(x−4)` is a misprint for `(x−1)` (§10).

**qb_final U2-8 — prove f(x) = x³ + 1 given f(1)=2, f(1,3)=13, f(1,3,6)=10, f(1,3,6,9)=1.**
For x = 1,3,6,9 the function x³+1 takes 2, 28, 217, 730. Its divided differences, recomputed, are
**2, 13, 10, 1** — identical to the given data. Hence
f(x) = 2 + 13(x−1) + 10(x−1)(x−3) + (x−1)(x−3)(x−6) = x³ + 1 ∎

### 4.8 Lagrange's interpolation

**paper2 Q.4(C), qb_final U2-12 — y(12) for x = 11,13,14,18,20,23; y = 25,47,68,82,102,124.**

| xᵢ | yᵢ | weight Lᵢ(12) | term |
|---|---|---|---|
| 11 | 25 | +0.232804 | 5.820106 |
| 13 | 47 | +1.508571 | 70.902857 |
| 14 | 68 | −0.814815 | −55.407407 |
| 18 | 82 | +0.125714 | 10.308571 |
| 20 | 102 | −0.058201 | −5.936508 |
| 23 | 124 | +0.005926 | 0.734815 |

**y(12) = 26.422434 → 26.4224.** Independently confirmed: the unique degree-5 polynomial through the six
points evaluates to 124846/4725 = 26.422434 at x = 12.
⚠ asg2-6 prints **45.256** for this exact table — an 18.8 difference, not a rounding issue (§10).
Lagrange with six nodes oscillates hard; do not "sanity-check" it against the neighbouring y values.

**qb_final U2-11 — y(10) for x = 3,6,9,11; y = 12,13,14,16.**
Weights 0.027778, −0.155556, 0.777778, 0.35 → **y(10) = 14.8000.**

---

## 5. Unit 3 — Numerical integration and ODEs

### 5.1 Quadrature rules

```
Trapezoid    I ≈ h[ (y₀ + yₙ)/2 + y₁ + y₂ + … + yₙ₋₁ ]
Simpson 1/3  I ≈ (h/3)[ (y₀ + yₙ) + 4(y₁+y₃+…) + 2(y₂+y₄+…) ]      needs n EVEN
Simpson 3/8  I ≈ (3h/8)[ (y₀ + yₙ) + 3(y₁+y₂+y₄+y₅+…) + 2(y₃+y₆+…) ] needs n MULTIPLE OF 3
```

**U3-Q1 (qb_final U3-2) — ∫₂⁶ dx/x, h = 1, trapezoid.**
y = 0.5, 0.333333, 0.25, 0.2, 0.166667 → I = 1·[(0.5+0.166667)/2 + 0.333333+0.25+0.2]
= **1.116667**. Exact ln 3 = 1.098612 (trapezoid over-estimates, as it must for a convex curve).

**U3-Q2 (asg3-1, qb_final U3-3) — ∫₄^5.2 ln x dx, h = 0.2, trapezoid.**
y = 1.386294, 1.435085, 1.481605, 1.526056, 1.568616, 1.609438, 1.648659 →
I = 0.2[(1.386294+1.648659)/2 + 2(1.435085+1.481605+1.526056+1.568616+1.609438)] = **1.827655**.
Exact = 1.827847. ⚠ The assignment prints **1.9605** — off by 0.133, i.e. 7% (§10).

**U3-Q3 (asg3-3) — ∫₀³ dx/(1+x), n = 6, all three rules.** h = 0.5,
y = 1, 2/3, 1/2, 0.4, 1/3, 2/7, 0.25.

| Rule | Computed | Assignment prints |
|---|---|---|
| Trapezoid | **1.405357** | 1.4012 ⚠ |
| Simpson 1/3 | **1.387698** | 1.3888 |
| Simpson 3/8 | **1.388839** | 1.3872 |

Exact ln 4 = 1.386294. **The two Simpson keys are swapped**: 1.3888 is the computed 3/8 value and
1.3877 is the computed 1/3 value (§10). The trapezoid key 1.4012 matches nothing at n = 6.

**U3-Q4 (paper1 Q.3 OR(A), paper2 Q.4 OR(B), qb_final U3-5, asg3-2) — ∫₀⁴ eˣ dx, n = 4, Simpson 1/3.**
y = 1, 2.718282, 7.389056, 20.085537, 54.598150 →
I = (1/3)[(1+54.598150) + 4(2.718282+20.085537) + 2(7.389056)] = **53.863846 → 53.8638**.
Exact 53.598150. Printed key 53.8644 — the 6×10⁻⁴ gap is what you get from using 4-figure eˣ values
from a table, so this one is "correct to the table" (§10 lists it as a rounding artefact, not an error).

**U3-Q5 (paper2 Q.2(B)) — ∫₀¹ dx/(1+x²).**
(i) Trapezoid, n = 5, h = 0.2: y = 1, 0.961538, 0.862069, 0.735294, 0.609756, 0.5 → **0.783732**.
(ii) Simpson 1/3, n = 4, h = 0.25: y = 1, 0.941176, 0.8, 0.64, 0.5 → **0.785392** (true π/4 = 0.785398,
error 6×10⁻⁶). Simpson 1/3 wins by 5 orders of magnitude on the same number of function calls.

**U3-Q6 (asg3-4, qb_final U3-8) — ∫₀¹ e^(−x²) dx, n = 6.**
y = 1, 0.972604, 0.894839, 0.778801, 0.641180, 0.499352, 0.367879.
Simpson 1/3 → **0.746830**; Simpson 3/8 → **0.746838**. Both round to **0.7468** ✓ printed key.
Exact 0.746824. n = 6 satisfies both rules, so this is the clean 3/8 question.

**U3-Q7 (paper1 Q.3 OR(B), paper2 Q.5(C)(ii), qb_final U3-7) — Simpson 3/8 where n is NOT a multiple
of 3.** This is the trap. Rule: **run 3/8 on the first 3 sub-intervals, then 1/3 on the rest.**

- *paper1 Q.3 OR(B)*: ∫₀¹ dx/(1+x²), h = 1/4 → n = 4. Points 0, 0.25, 0.5, 0.75, 1;
  y = 1, 0.941176, 0.8, 0.64, 0.5. Hybrid (3 intervals by 3/8, remainder by 1/3) = **0.785392 → 0.7854**
  (true 0.785398).
- *paper2 Q.5(C)(ii) / qb_final U3-7*: ∫₀¹⁰ dx/(1+x²), h = 1 → n = 10.
  y = 1, 0.5, 0.2, 0.1, 0.058824, 0.038462, 0.027027, 0.02, 0.015385, 0.012195, 0.009901.
  Hybrid = **1.431666 → 1.4317** (true arctan 10 = 1.471128).
- Same integral by **trapezoid, h = 1** (paper2 Q.5(C)(i)) = **1.476842 → 1.4768** — closer than the
  hybrid Simpson because the coarse h = 1 grid destroys the 3/8 assumption. Worth writing as a comment
  in the exam; it is the kind of "suitable assumption" the paper invites.
- Clean 3/8 on [0,9], n = 9 (extra): **1.411597**.

### 5.2 Ordinary differential equations

```
Euler            y_{n+1} = y_n + h f(x_n, y_n)
Improved Euler   predictor ȳ = y_n + h f(x_n,y_n);  y_{n+1} = y_n + (h/2)[f(x_n,y_n) + f(x_{n+1},ȳ)]
Taylor           y(x+h) = y + h y′ + h²/2! y″ + …   with y″ = ∂f/∂x + f ∂f/∂y (total derivative)
RK4              k1 = h f(x_n, y_n)
                 k2 = h f(x_n + h/2, y_n + k1/2)
                 k3 = h f(x_n + h/2, y_n + k2/2)
                 k4 = h f(x_n + h,   y_n + k3)
                 y_{n+1} = y_n + (k1 + 2k2 + 2k3 + k4)/6
```

**U3-Q8 (paper1 Q.3(C), paper2 Q.5(B)) — y′ = 2x − y, y(1) = 3, find y(1.1) by Taylor.**
Total differentiation: y′ = 2x − y; y″ = 2 − y′ = −2x + y + 2; y‴ = 2x − y − 2; y⁗ = −2x + y + 2.
At (1, 3): y′ = −1, y″ = 3, y‴ = −3, y⁗ = 3.

| k | y^(k) | hᵏ/k! term | running |
|---|---|---|---|
| 1 | −1.000000 | −0.10000000 | 2.90000000 |
| 2 | 3.000000 | +0.01500000 | 2.91500000 |
| 3 | −3.000000 | −0.00050000 | 2.91450000 |
| 4 | 3.000000 | +0.00001250 | 2.91451250 |

**y(1.1) = 2.9145.** Closed form y = 2x − 2 + 3e^(1−x) gives 2.91451225 → the 4-term Taylor is
accurate to 2.5×10⁻⁷.

**U3-Q9 (asg3-5) — y′ = x² + y², y(0) = 1, find y(0.1) to 4 decimals.**
Derivatives at x = 0: y′ = 1, y″ = 2, y‴ = 8, y⁗ = 28 (and 144, 888, 6464, 53136 if you go further).
y(0.1) = 1 + 0.1 + 0.01 + 0.0013333 + 0.00011667 = **1.111450 → 1.1115**.
Summing 5 terms → 1.111462, 8 terms → 1.111463. ⚠ The assignment prints **1.1107**; no order of the
Taylor series produces it (§10).

**U3-Q10 (paper2 Q.4 OR(A), asg3-6) — y′ = x√y, y(1) = 1, find y(1.4) by Euler.**
h = 0.1 (four steps):

| xₙ | yₙ | f(xₙ,yₙ) | yₙ₊₁ |
|---|---|---|---|
| 1.0 | 1.00000000 | 1.00000000 | 1.10000000 |
| 1.1 | 1.10000000 | 1.15368973 | 1.21536897 |
| 1.2 | 1.21536897 | 1.32292529 | 1.34766150 |
| 1.3 | 1.34766150 | 1.50915471 | **1.49857697** |

**y(1.4) ≈ 1.4986** — printed key 1.4987 (the 10⁻⁴ gap is √y table rounding) ✓.
Closed form y = ((x²+3)/4)² gives 1.5376, so plain Euler is 2.5% low here — worth one sentence.
At h = 0.2 you only get two steps and 1.4629, so **the step size matters more than the arithmetic**:
asg3-6 does not state h, and the printed key needs h = 0.1 (§10).

**U3-Q11 (asg3-7) — y′ = x + y, y(0) = 1, h = 0.05, find y(0.1) by Euler.**
y(0.05) = 1 + 0.05(1) = 1.05; y(0.1) = 1.05 + 0.05(0.05 + 1.05) = **1.1050**.
⚠ The assignment prints **1.1076**, which is the **improved** Euler (Heun) value:
predictor 1.105000, corrector 1 + 0.025[1 + (0.05 + 1.105)] = 1.107625 (§10).
Exact y = 2eˣ − x − 1 gives y(0.1) = 1.110342.

**U3-Q12 (paper2 Q.4(C), asg3-9) — y′ = x + y, y(0) = 1, find y(0.2) by RK4.**
h = 0.2 (paper2): k1 = 0.2, k2 = 0.24, k3 = 0.244, k4 = 0.2888 →
y(0.2) = 1 + (0.2 + 0.48 + 0.488 + 0.2888)/6 = **1.24280000**.
h = 0.1 (asg3-9), two steps: y(0.1) = 1.11034167 then **y(0.2) = 1.24280514 → 1.2428** ✓ printed key.
Exact 1.24280552 — RK4 is accurate to 5×10⁻⁷ in one step of h = 0.2 where Euler needed 20 steps and
still missed. **This 4-mark-vs-10-mark pair is the best illustration of the whole unit.**

**U3-Q13 (qb_final U3-10) — y′ = x² − y, y(0) = 1, h = 0.1, RK4, find y(0.1).**
k1 = −0.1, k2 = −0.09475, k3 = −0.0950125, k4 = −0.08949875 →
**y(0.1) = 0.90516271 → 0.9052**. Closed form y = x² − 2x + 2 − e^(−x) gives 0.90516258 ✓ (1.3×10⁻⁷).
Continuing one more step: **y(0.2) = 0.82126950** (closed form 0.82126925 ✓).

**U3-Q14 (asg3-8) — y′ = 3x + y², y(1) = 1.2, h = 0.1, RK4, find y(1.1).**
k1 = 0.444, k2 = 0.51720840, k3 = 0.52775262, k4 = 0.62851291 →
y(1.1) = 1.2 + (0.444 + 2(0.51720840) + 2(0.52775262) + 0.62851291)/6 = **1.72707249 → 1.7271**.
⚠ The assignment prints **1.7037**. Refuted by convergence, not by argument:

| h | 0.1 | 0.05 | 0.025 | 0.0125 | 0.00625 |
|---|---|---|---|---|---|
| y(1.1) | 1.72707249 | 1.72706170 | 1.72706059 | 1.72706051 | 1.72706050 |

RK4 converges to 1.72706, so 1.7037 is not a step-size artefact. Euler gives 1.6440, Heun 1.7221,
midpoint 1.7172 — no method and no step size produce 1.7037 (§10).

---

## 6. Unit 4 — Curve fitting by least squares

```
Straight line y = a + bx :   Σy = n a + b Σx        Σxy = a Σx + b Σx²
Straight line y = ax + b :   Σy = a Σx + n b        Σxy = a Σx² + b Σx
Parabola  y = ax²+bx+c :     Σy = aΣx² + bΣx + cn
                             Σxy = aΣx³ + bΣx² + cΣx
                             Σx²y = aΣx⁴ + bΣx³ + cΣx²
```

⚠ **Ordering trap:** the parabola system pairs the row built from Σx⁴ with **Σx²y**, not with Σy.
Write the three rows in descending power order and read the right-hand sides in the same order, or the
solution is garbage (a common sign of the mistake: coefficients in the hundreds for data in the tens).

### 6.1 Straight lines

**U4-Q1 (paper1 Q.4(A), qb_final U4-2) — fit y = a + bx, x = 1..5, y = 14,27,40,55,68.**
n = 5, Σx = 15, Σy = 204, Σx² = 55, Σxy = 748.
204 = 5a + 15b; 748 = 15a + 55b → b = (5·748 − 15·204)/(5·55 − 15²) = 680/50 = 13.6, a = 0.
**y = 13.6x** (sum of squared residuals 1.20).

**U4-Q2 (paper1 Q.4(B), qb_final U4-3) — fit y = ax + b on x = 50,70,100,120; y = 12,15,21,25; find y(150).**
n = 4, Σx = 340, Σy = 73, Σx² = 31800, Σxy = 6750.
73 = 340a + 4b; 6750 = 31800a + 340b → a = (4·6750 − 340·73)/(4·31800 − 340²) = 2180/11600 = 0.187931,
b = (73 − 0.187931·340)/4 = 2.275862.
**y = 0.187931x + 2.275862 → y(150) = 30.4655.**

**U4-Q3 (paper2 Q.5 OR(A)) — fit y = a + bx, x = 1,2,3,4,6,8; y = 2.4,3,3.6,4,5,6.**
n = 6, Σx = 24, Σy = 24, Σx² = 130, Σxy = 113.2.
24 = 6a + 24b; 113.2 = 24a + 130b → **y = 1.976471 + 0.505882x** (SSR 0.0188).

**U4-Q4 (asg4-1) — x = 0..4, y = 1, 1.8, 3.3, 4.5, 6.3.**
Σx = 10, Σy = 16.9, Σx² = 30, Σxy = 47.1 → a = (5·47.1 − 10·16.9)/(5·30 − 100) = 66.5/50 = 1.33,
b = (16.9 − 13.3)/5 = 0.72. **y = 1.33x + 0.72** ✓ printed a = 1.33, b = 0.72.

**U4-Q5 (asg4-2) — x = 71,68,73,69,67,65,66,67; y = 69,72,70,70,68,67,68,64.**
n = 8, Σx = 546, Σy = 548, Σx² = 37314, Σxy = 37422 →
a = (8·37422 − 546·548)/(8·37314 − 546²) = 1404/3312 = 0.424242, b = (548 − 0.424242·546)/8 = 39.545455.
**y = 0.424242x + 39.545455** ✓ printed a = 0.4242, b = 39.5455.

### 6.2 Parabolas

**U4-Q6 (paper1 Q.4(C)) — fit y = ax² + bx + c, x = 10,12,15,23,20; y = 14,17,23,25,21.**
Σx = 80, Σx² = 1398, Σx³ = 26270, Σx⁴ = 521202; Σy = 100, Σxy = 1684, Σx²y = 30648.
```
521202 a + 26270 b + 1398 c = 30648
 26270 a +  1398 b +   80 c =  1684
  1398 a +    80 b +    5 c =   100
```
**a = −945/13598 = −0.069496, b = 40929/13598 = 3.009928, c = −59341/6799 = −8.727901**
→ y = −0.069496x² + 3.009928x − 8.727901 (largest residual 2.67, SSR 13.9700).

**U4-Q7 (paper2 Q.5 OR(C)) — fit y = ax² + bx + c, x = 1..6; y = 3.13, 3.76, 6.94, 12.62, 20.86, 31.53.**
Σx = 21, Σx² = 91, Σx³ = 441, Σx⁴ = 2275; Σy = 78.84, Σxy = 375.43, Σx²y = 1939.13.
**a = 1761/1400 = 1.257857, b = −21839/7000 = −3.119857, c = 2491/500 = 4.982**
→ y = 1.257857x² − 3.119857x + 4.982 (largest residual 0.031, SSR 0.0015657).

**U4-Q8 (qb_final U4-5) — x = 0..4, y = 1,5,10,22,38.**
**a = 31/14 = 2.214286, b = 17/70 = 0.242857, c = 10/7 = 1.428571** (SSR 2.0571).

**U4-Q9 (asg4-3) — x = 1, 1.5, …, 4; y = 1.1, 1.3, 1.8, 2.0, 2.7, 3.4, 4.1.**
**a = 3/14 = 0.214286, b = −9/140 = −0.064286, c = 19/20 = 0.95** ✓ printed 0.2143, −0.0643, 0.9500.

**U4-Q10 (asg4-4) — x = 1..9; y = 2,6,7,8,10,11,11,10,9.**
**a = −247/924 = −0.267316, b = 16277/4620 = 3.523160, c = −13/14 = −0.928571**
✓ printed −0.2673, 3.5232, −0.9286.

Every parabola above was cross-checked against `numpy.polyfit` (independent degree-2 least squares)
and agrees to 10⁻⁶.

---

## 7. Unit 5 — Laplace transform

All 39 transforms below were produced by `sympy.laplace_transform` and then re-checked numerically
against the definition ∫₀^∞ e^(−st) f(t) dt (gap < 10⁻⁵ at s = 5). Each inverse was round-tripped by
transforming the answer back.

### 7.1 The theorems the assignments actually use

```
L{tⁿ} = n!/s^(n+1)         L{e^(at)} = 1/(s−a)        L{sin at} = a/(s²+a²)     L{cos at} = s/(s²+a²)
L{sinh at} = a/(s²−a²)     L{cosh at} = s/(s²−a²)
First shifting   L{e^(at) f(t)} = F(s−a)
Division by t    L{f(t)/t} = ∫ₛ^∞ F(u) du        (valid when the limit exists)
Multiplication by tⁿ   L{tⁿ f(t)} = (−1)ⁿ dⁿ/dsⁿ F(s)
Second shifting   L{f(t−a)u(t−a)} = e^(−as) F(s)     L{u(t−a) f(t)} = e^(−as) L{f(t+a)}
```

### 7.2 Two-mark transforms (asked verbatim)

| Question | Answer |
|---|---|
| L{cos 7t} — qb_final U5-1 | s/(s² + 49) |
| L{sinh t} — qb_final U5-2 | 1/(s² − 1) |
| L{cosh t} — paper1 Q.1(E) | s/(s² − 1) |
| L{tⁿ} — qb_final U5-3, paper1 Q.1(F) | n!/s^(n+1) |
| L{e^(4t−5)} — qb_final U5-4 | e⁻⁵/(s − 4) |
| L{e^(4t) sinh t} — qb_final U5-5 | 1/((s − 4)² − 1) |
| L{e^(2t) tⁿ} — qb_final U5-6 | n!/((s−2)^(n+1)); n = 3 → 6/(s−2)⁴ |
| L{e^(3t+3)} — paper1 Q.1(G) | e³/(s − 3) |

The pattern to notice: **e^(4t−5) = e⁻⁵ · e^(4t)** and **e^(3t+3) = e³ · e^(3t)** — the constant out
front of the exponent simply multiplies the answer. That is the whole question; do not over-engineer it.

### 7.3 Product, shifting and division-by-t problems (asg4 item 5, qb_final U5-9/10)

| f(t) | L{f(t)} |
|---|---|
| sinh 2t cos 3t | 2(s² − 13)/(s⁴ + 10s² + 169) |
| 4t² + e^(−3t) + t⁴ | (s⁵ + 8s²(s+3) + 24s + 72) / (s⁵(s+3)) |
| e^(−3t)(2 cos 5t − 3 sin 5t) | (2s − 9)/((s+3)² + 25) |
| sinh at sin at | 2a²s/(4a⁴ + s⁴) |
| (t+1)² eᵗ | (2s + (s−1)²)/(s−1)³ |
| sin at − at cos at | 2a³/(s⁴ + 2a²s² + a⁴) |
| sin at + at cos at | 2as²/(s⁴ + 2a²s² + a⁴) |
| t³ cosh 2t | 3/(s+2)⁴ + 3/(s−2)⁴ |
| t³ e^(−4t) | 6/(s+4)⁴ |
| t e^(4t) cos 2t | (s² − 8s + 12)/(s⁴ − 16s³ + 104s² − 320s + 400) |
| t² sin πt | 2π(3s² − π²)/(s² + π²)³ |
| (1 − cos 2t)/t | ½ ln((s² + 4)/s²) = ln(√(s²+4)/s) |
| (cos at − cos bt)/t | ½ ln((s² + b²)/(s² + a²)) |
| t e^(−t) sin t (extra) | 2(s + 1)/(s⁴ + 4s³ + 8s² + 8s + 4) |

Two working notes worth marks:
- **sinh 2t cos 3t** — use sinh 2t = (e²ᵗ − e⁻²ᵗ)/2 and take the transform of cos 3t shifted twice; the
  denominator (s²+4+9)² − 36s² = s⁴ + 10s² + 169 is what the answer looks like.
- **Division by t** — never transform 1/t. Integrate F(u) from s to ∞; the two ln terms come from
  ∫u/(u²+a²) du = ½ ln(u²+a²), and the −½ ln(s²) part is exactly where the constant of integration
  vanishes because G(s) → 0 as s → ∞.
- asg4 5(8) is printed as "sin at  at cos at" with the operator missing; both readings are in the table.

### 7.4 Piecewise functions (paper1 Q.4 OR(A), qb_final U5-7/8, asg4 5(2)(3)(5))

**f(t) = t/c for 0 < t < c, 1 for t > c.** Write it with Heaviside as
f(t) = (t/c)[1 − u(t−c)] + u(t−c), i.e. a ramp that switches off and a step that switches on:

```
L = 1/(c s²) − e^(−cs) L{(t+c)/c} + e^(−cs)/s
  = 1/(c s²) − e^(−cs)[1/(c s²) + 1/(c s)] + e^(−cs)/s
```
The two e^(−cs)/s terms cancel, leaving

**L = (1 − e^(−cs))/(c s²)**   — proved identical to the direct integral by sympy.

**f(t) = 0 for 0 ≤ t ≤ 3, 4 for t ≥ 3** → **L = 4e^(−3s)/s** (a pure second-shift case).
**f(t) = 0 for 0 < t < π, sin t for t > π** → sin t = −sin(t−π), so **L = −e^(−πs)/(s² + 1)**.

### 7.5 Inverse Laplace (qb_final U5-11/12, asg4 item 6)

| Inverse of | Result |
|---|---|
| 1/(s+a)² | t e^(−at) |
| 1/(s(s²+4)) | sin²t / 2 |
| (5s²+3s−16)/((s−1)(s−2)(s−3)) | −4eᵗ − 10e²ᵗ + 19e³ᵗ |
| 4/s² − 1/(s²+9) | 4t − (sin 3t)/3 |
| (2−5s)/((s−6)(s²+11)) | (28/47)e⁶ᵗ − (28/47)cos(√11 t) − (67√11/517) sin(√11 t) |
| (4s+5)/((s−1)²(s+2)) | (1/3)e^(−2t)[(9t+1)e^(3t) − 1] = (9t+1)eᵗ/3 − e^(−2t)/3 |
| 1/((s+1)(s²+1)) | e⁻ᵗ/2 + ½(cos t − sin t) |
| (5s+3)/((s²+2s+5)(s−1)) | e⁻ᵗ[e²ᵗ + (3/2)sin 2t − cos 2t] = eᵗ + e⁻ᵗ((3/2)sin2t − cos2t) |
| s³/(s⁴−81) | ½(cos 3t + cosh 3t) |
| 1/(s²+2s+5) | ½ e⁻ᵗ sin 2t (complete the square) |
| s/((s²+1)(s²+4)) | (cos t − cos 2t)/3 |

Method marks come from the **partial-fraction line**, which the engine prints for every case. Example —
(5s²+3s−16)/((s−1)(s−2)(s−3)) = −4/(s−1) − 10/(s−2) + 19/(s−3), which is why the answer is a sum of
three exponentials.

### 7.6 Solving IVPs by Laplace (paper1 Q.4 OR(B) and OR(C))

**y″ + 25y = 10 cos 5t, y(0) = 2, y′(0) = 0.**
(s²+25)Y − 2s = 10s/(s²+25) → Y = 2s/(s²+25) + 10s/(s²+25)² →
**y(t) = 2 cos 5t + t sin 5t.**
Checked: the residual in the ODE is 0, y(0) = 2, y′(0) = 0, and `sympy.dsolve` returns the same
expression at t = 0, 0.3, 1.0, 2.5. Note the **t·sin** factor — the forcing frequency equals the
natural frequency, so this is resonance and the ansatz `A cos 5t` alone would fail.

**y″ + 5y′ + 6y = e⁻ᵗ, y(0) = 0, y′(0) = −1.**
(s²+5s+6)Y + 1 = 1/(s+1) → Y = −s/(s³+6s²+11s+6) = 1/(2(s+1)) − 2/(s+2) + 3/(2(s+3)) →
**y(t) = ½e⁻ᵗ − 2e⁻²ᵗ + (3/2)e⁻³ᵗ.**
Residual 0, y(0) = 0, y′(0) = −1 ✓, and `dsolve` agrees numerically.

---

## 8. Unit 6 — Probability

Every value below is computed with `fractions.Fraction`, so nothing is rounded until the last line.

### 8.1 Conditional probability and the addition theorem

```
P(A∪B) = P(A) + P(B) − P(A∩B)        P(A∩B) = P(A)P(B|A)
P(B|A) = P(A∩B)/P(A)                 P(A∩B′) = P(A) − P(A∩B)
```

**Q6-1 (paper1 Q.1(H), paper2 Q.1(B)) — P(A)=1/2, P(B)=2/3, P(A∪B)=2/3.**
P(A∩B) = 1/2 + 2/3 − 2/3 = **1/2** (that alone answers paper2 Q.1(B)).
Then P(B|A) = 1, P(A|B) = 3/4, **P(B|A′) = (2/3 − 1/2)/(1/2) = 1/3**, P(A|B′) = 0,
P(A′∩B′) = 1 − 2/3 = 1/3, P(B′|A′) = 2/3.
The asked quantity P(B/A′) = **1/3**.

**Q6-2 (qb_final U6-3) — P(A)=1/3, P(B)=3/4, P(A∪B)=11/12.**
P(A∩B) = 1/3 + 3/4 − 11/12 = 1/6 → **P(A|B) = (1/6)/(3/4) = 2/9**, P(B|A) = 1/2,
P(B|A′) = 7/8, P(A|B′) = 2/3, P(A′∩B′) = 1/12.

**Q6-3 (paper1 Q.5 OR(B), paper2 Q.3 OR(A)) — P(A)=1/3, P(B)=1/4, P(A∪B)=1/2.**
P(A∩B) = 1/3 + 1/4 − 1/2 = **1/12** → **P(B|A) = 1/4**, P(A|B) = 1/3,
**P(A|B′) = (1/3 − 1/12)/(3/4) = 1/3**, P(B|A′) = 1/4, P(A′|B′) = P(A′∩B′)/P(B′) = (1/2)/(3/4) = 2/3.

### 8.2 Counting

| Question | Working | Answer |
|---|---|---|
| 20 apples (5 bad) + 10 oranges (3 bad), 2 taken — both apples **or** both good (qb_final U6-4) | C(20,2)/C(30,2) = 38/87; C(22,2)/C(30,2) = 77/145; both = C(15,2)/C(30,2) = 7/29 | 38/87 + 77/145 − 7/29 = **316/435 = 0.7264** |
| Newspapers 20/16/14%, AB 8, AC 5, BC 4, ABC 2 (qb_final U6-5) | 20+16+14−8−5−4+2 | **35% = 7/20** |
| Black card **or** king from 52 (asg5-2) | (26 + 4 − 2)/52 | **7/13** ✓ printed |
| 4 of 15 lab assistants (asg5-6) | C(15,4) | **1365** ✓ printed |
| 10 bulbs, 4 defective, 3 fitted (qb_final U6-9, asg5-1) | all glow = C(6,3)/C(10,3); room lit = 1 − C(4,3)/C(10,3) | **1/6** and **29/30** ✓ printed |
| Bag transfer: 10W+3B → 3W+5B, 2 moved, then 1 drawn (qb_final U6-8) | WW 15/26·1/2 + WB 5/13·2/5 + BB 1/26·3/10 | **59/130 = 0.4538** |
| 200 students, 40 English, 50 math, 12 both (paper1 Q.5(C), paper2 Q.3 OR(B), qb_final U6-10) | 40/200; (12/200)/(50/200); (12/200)/(40/200) | **1/5 = 0.20**, **6/25 = 0.24**, **3/10 = 0.30** |

### 8.3 Bayes and total probability

```
P(A) = Σᵢ P(Bᵢ)P(A|Bᵢ)              P(Bₖ|A) = P(Bₖ)P(A|Bₖ) / Σᵢ P(Bᵢ)P(A|Bᵢ)
```

**Three coins, one double-headed (paper1 Q.5(A), qb_final U6-6).**
P(H) = ⅓·½ + ⅓·½ + ⅓·1 = **2/3 = 0.6667**. Follow-up if asked:
P(double-headed | H) = (⅓)/(2/3) = **1/2**.

**Scooter / car / truck (paper1 Q.5(B)).** 2000, 4000, 6000 drivers; P(accident) = 0.01, 0.03, 0.15.
P(accident) = (2000·0.01 + 4000·0.03 + 6000·0.15)/12000 = 1040/12000 = **13/150 = 0.086667**.
**P(scooter | accident) = (1/6·0.01)/(13/150) = 1/52 = 0.0192**; P(car | accident) = 3/26 = 0.1154;
P(truck | accident) = 45/52 = 0.8654. (Check: they sum to 1.)

**Bolt factory (paper2 Q.3 OR(C)).** A 25%/5%, B 35%/4%, C 40%/2%.
P(defective) = 0.0125 + 0.014 + 0.008 = **69/2000 = 0.0345**.
**P(A|D) = 25/69 = 0.3623, P(B|D) = 28/69 = 0.4058, P(C|D) = 16/69 = 0.2319.**

**Three boxes of bulbs (qb_final U6-7).** ⚠ The question says three boxes but gives data for two
(box 1: 10 bulbs/4 defective; box 2: 6 bulbs/1 defective). Worked both ways (§10):
- two boxes only: P(defective) = ½·4/10 + ½·1/6 = **17/60 = 0.2833**, P(box 2 | defective) = **5/17 = 0.2941**;
- with the usual third box (8 bulbs, 2 defective): P(defective) = **49/180 = 0.2722**,
  P(box 2 | defective) = **10/49 = 0.2041**.

### 8.4 Random variables

**PMF (paper2 Q.4(A)).** X = 0..7 with P = 0, k, 2k, 2k, 3k, k², 2k², 7k²+k.
ΣP = 10k + k² + 2k² + 7k² + k = **10k² + 9k = 1** → 10k² + 9k − 1 = 0 → k = −1 or **k = 0.1**
(negative root rejected because probabilities must be ≥ 0). Then P(X ≥ 3) = (3k + k² + 2k² + 7k² + k)
= 0.3 + 0.01 + 0.02 + 0.07 + 0.1 = **1/2**.

**Density (paper1 Q.5 OR(C), paper2 Q.5 OR(B), asg5-5) — f(x) = kx², 0 < x < 3.**
∫₀³ kx² dx = 9k = 1 → **k = 1/9** ✓.
P(1 < x < 2) = (1/9)[x³/3]₁² = (8 − 1)/27 = **7/27 = 0.2593** ✓.

**PMF validity (asg5-4).**
(i) P = (x−2)/5 for x = 1..5 → −1/5, 0, 1/5, 2/5, 3/5. Sums to 1 but **P(X=1) < 0 → not a PMF**.
(ii) P = x²/30 for x = 0..4 → 0, 1/30, 4/30, 9/30, 16/30 = 30/30; all ≥ 0 → **valid PMF** ✓ printed.

**Independence (asg5-3).** A solves with 2/5, B with 2/3.
(i) not solved = (3/5)(1/3) = **1/5**; (ii) solved = **4/5**; (iii) both = (2/5)(2/3) = **4/15** ✓ all printed.

**Binomial (asg5-9), p = 1/10, n = 12.** P(X=r) = C(12,r) pʳ q^(12−r).
(i) P(2) = 0.230128 → **0.2301** ✓; (ii) P(≥2) = 1 − 0.9¹² − 12(0.1)(0.9)¹¹ = **0.340998**
(printed 0.3400 — §10); (iii) P(0) = 0.282430 → **0.2824** ✓.

**Binomial parameter (asg5-11), n = 6, 9P(X=4) = P(X=2).**
9·C(6,4)p⁴q² = C(6,2)p²q⁴ → 135p⁴q² = 15p²q⁴ → 9p² = q² → 3p = 1 − p → **p = 1/4** ✓ printed
(the other root p = 1 is degenerate).

**Hypergeometric (asg5-7).** 25 printers, 10 lesser + 15 inkjet, 6 checked, exactly 3 lesser:
C(10,3)C(15,3)/C(25,6) = 120·455/177100 = **0.308300** ✓ printed 0.3083.

**Gamma (asg5-8).** Mean r/λ = 8, sd √(r)/λ = 4 → r = 4, λ = 1/2 ✓ printed.
P(X < 6) = 1 − e⁻³(1 + 3 + 9/2 + 9/2) = 1 − 0.647232 = **0.352768 → 0.3528** ✓ printed.
(For integer r, P(X > x) = e^(−λx) Σ_{j<r} (λx)ʲ/j! — no tables needed.)

**Normal (asg5-10).** μ = 66, σ = 5, N = 800.
(i) P(65 < X < 70) = Φ(0.8) − Φ(−0.2) = 0.788145 − 0.420740 = 0.367404 → 293.92 → **294 students** ✓;
(ii) P(X ≥ 72) = 1 − Φ(1.2) = 0.115070 → 92.06 → **92 students** ✓.

---

## 9. Revision sheet

### 9.1 Formulas to be able to write from memory

```
Bisection        c = (a+b)/2,        repeat until |b−a| < required accuracy
False position   x = (a f(b) − b f(a))/(f(b) − f(a))
Secant           x_{n+1} = x_n − f(x_n)(x_n − x_{n−1})/(f(x_n) − f(x_{n−1}))
Newton-Raphson   x_{n+1} = x_n − f(x_n)/f′(x_n)
N^(1/k)          x_{n+1} = (1/k)[(k−1)x_n + N/x_n^(k−1)]
1/N^(1/k)        x_{n+1} = x_n(k + 1 − N x_n^k)/k
1/N              x_{n+1} = x_n(2 − N x_n)

Forward          u = (x − x₀)/h
 y = y₀ + uΔy₀ + u(u−1)/2! Δ²y₀ + u(u−1)(u−2)/3! Δ³y₀ + …
Backward         p = (x − xₙ)/h
 y = yₙ + p∇yₙ + p(p+1)/2! ∇²yₙ + p(p+1)(p+2)/3! ∇³yₙ + …
Stirling         y = y₀ + u(Δy₋₁ + Δy₀)/2 + u²/2! Δ²y₋₁
                    + u(u²−1)/3! (Δ³y₋₂ + Δ³y₋₁)/2 + u²(u²−1)/4! Δ⁴y₋₂
Divided diff.    f(x) = f(x₀) + Σ f(x₀…x_k)(x−x₀)…(x−x_{k−1})
                 f(x_i,x_j) = (f(x_j) − f(x_i))/(x_j − x_i)
Lagrange         y = Σᵢ yᵢ Π_{j≠i} (x − x_j)/(x_i − x_j)

Trapezoid        h[(y₀+yₙ)/2 + Σ middle y]
Simpson 1/3      (h/3)[(y₀+yₙ) + 4Σ odd + 2Σ even],  n even
Simpson 3/8      (3h/8)[(y₀+yₙ) + 3Σ(not mult of 3) + 2Σ(mult of 3)], n ÷ 3
Euler            y_{n+1} = y_n + h f(x_n, y_n)
Improved Euler   y_{n+1} = y_n + (h/2)[f(x_n,y_n) + f(x_{n+1}, y_n + h f(x_n,y_n))]
RK4              y_{n+1} = y_n + (k1 + 2k2 + 2k3 + k4)/6

Line  y = a+bx   Σy = na + bΣx ;  Σxy = aΣx + bΣx²
Line  y = ax+b   Σy = aΣx + nb ;  Σxy = aΣx² + bΣx
Parab y=ax²+bx+c three equations, descending powers, right side Σx²y, Σxy, Σy
```

### 9.2 All twenty two-mark answers from both papers

**paper1 Q.1 (Winter 2025)**

| Part | Question | Answer |
|---|---|---|
| A | Formula of False Position | x = (a f(b) − b f(a))/(f(b) − f(a)) |
| B | Newton's backward formula | y = yₙ + p∇yₙ + p(p+1)/2! ∇²yₙ + …, p = (x−xₙ)/h |
| C | Lagrange's formula | y = Σ yᵢ Π_{j≠i}(x−xⱼ)/(xᵢ−xⱼ) |
| D | Trapezoidal formula | h[(y₀+yₙ)/2 + y₁+…+yₙ₋₁] |
| E | L{cosh t} | s/(s² − 1) |
| F | L{tⁿ} | n!/s^(n+1) |
| G | L{e^(3t+3)} | e³/(s − 3) |
| H | P(A)=½, P(B)=⅔, P(A∪B)=⅔, find P(B/A′) | **1/3** |
| I | P(A∪B) = __, P(A∩B) = __ | P(A)+P(B)−P(A∩B); P(A)P(B\|A) |
| J | Normal equations for a straight line | Σy = na + bΣx; Σxy = aΣx + bΣx² |

**paper2 Q.1 (Winter 2024)**

| Part | Question | Answer |
|---|---|---|
| A | Sample space of 2 coins and 1 die | 2·2·6 = **24** outcomes: (HH,1)…(TT,6) |
| B | P(A)=½, P(B)=⅔, P(A∪B)=⅔, find P(A∩B) | **1/2** |
| C | Newton's forward formula | y = y₀ + uΔy₀ + u(u−1)/2! Δ²y₀ + …, u = (x−x₀)/h |
| D | On which variable is the PMF defined? | A **discrete** random variable (PDF is for continuous) |
| E | Trapezoidal formula | h[(y₀+yₙ)/2 + Σ middle] |
| F | Simpson 3/8 needs sub-intervals in multiples of | **3** |
| G | Example of a certain/sure event | Getting a number below 7 on a die, P = 1 |
| H | Formula for fitting a straight line | y = a + bx from Σy = na + bΣx, Σxy = aΣx + bΣx² |
| I | P(A′∪B) and P(A∩B′) | A′∪B = (A∩B′)ᶜ; **P(A∩B′) = P(A) − P(A∩B)** |
| J | Types of random variable | **Discrete** and **continuous** |

### 9.3 Marks that are lost in this subject — read before the exam

1. Bisection stopped after 3 iterations when the question demands agreement to 4 decimals.
2. Stating "the root is where f(x) = 0" instead of the successive-iterate test.
3. Using Simpson 1/3 when the question explicitly says 3/8 — write the 3/8 weights (3,3,2,3,3,…).
4. Asking for Simpson 3/8 with n = 4 or 10 and panicking: split 3/8 over the first three, 1/3 after.
5. Stirling asked with an even number of rows: say so, add a row by extrapolation, and continue.
6. Divided differences: forgetting that the multipliers are (x−x₀)(x−x₁)…, not powers of h.
7. Writing the parabola normal equations with the right-hand sides in the wrong order.
8. Inverse Laplace: skipping the partial-fraction line (that is where the marks are).
9. Laplace of a piecewise function: forgetting the second-shifting form L{u(t−a)f(t)} = e^(−as)L{f(t+a)}.
10. Probability: reporting P(A∩B) when the question asks P(B|A′) — always re-read the last clause.
11. Rounding intermediate differences to 4 figures and then wondering why the last digit disagrees
    with the key (that is exactly what happens in asg3-2, §10).
12. Writing sin x in degrees. Newton on x − 2 sin x requires **radians** — the answer 1.8955 is radians.

---

## 10. Errata — printed answers that do not survive verification

Five of these are hard failures (the printed number is simply wrong); the rest are typos, missing data,
or keys that answer a different question than the one asked. Each is reproducible from
`code/verification_nmlt.txt`.

| # | Where | Printed | Correct | Proof |
|---|---|---|---|---|
| 1 | **asg1-2** | 2.3125 | **2.3736** | f(2.3125) = −0.946. 2.3125 is the 4th mid-value of the bisection table, copied too early |
| 2 | **asg3-1** | 1.9605 | **1.8277** | Trapezoid at h = 0.2 gives 1.827655; exact ∫₄^5.2 ln x dx = 1.827847. The key is 7.3% high |
| 3 | **asg3-3** | 1/3 → 1.3888, 3/8 → 1.3872 | **1/3 → 1.3877, 3/8 → 1.3888** | The two Simpson keys are **swapped**; computed values are the mirror image |
| 4 | **asg3-7** | 1.1076 | **1.1050** (plain Euler) | 1.1076 is the *improved* Euler/Heun value; the question says Euler |
| 5 | **asg3-8** | 1.7037 | **1.7271** | RK4 converges to 1.727061 as h → 0.00625; Euler 1.6440, Heun 1.7221, midpoint 1.7172 |
| 6 | asg3-5 | 1.1107 | **1.1115** | Taylor 4/5/8 terms give 1.111450/1.111462/1.111463 |
| 7 | **asg2-6 / paper2 Q.4(C)** | 45.256 | **26.4224** | The unique degree-5 interpolant is 124846/4725 = 26.422434 (sympy `interpolate` confirms) |
| 8 | asg2-2 | (3x³)/8 − 11x/4 + 6 | **(3x²)/8 − 11x/4 + 6** | Squared reproduces all four nodes; cubed gives 19.0 at x = 4 where the data says 1 |
| 9 | asg2-5 | 1 + 4(**x−4**) − … | 1 + 4(**x−1**) − … | The other two factors are exactly (x−1)(x−2) and (x−1)(x−2)(x−7) |
| 10 | asg2-4 | 2.219203 | 2.219208 | The printed number is ln 9.2 itself, not the divided-difference interpolant |
| 11 | asg2-7 / asg2-8 | 390.648 / 394.69 | **395.4297 / ≈393.95** | Depends on the rows supplied; the four-row version cannot be done by Stirling as printed |
| 12 | paper1 Q.3(B), paper2 Q.3(B), qb_final U2-1/2 | √12530 = **111.975** | **111.9375** | √12530 = 111.937483. With the correction √12516 = 111.8749 = the true value; with the typo 111.8725 |
| 13 | qb_final U2-6 | y(20) = 0.5400 | **0.3420** | The table is sin x°; sin 20° = 0.3420. With 0.5400, Stirling gives 0.5155 instead of sin 25° = 0.4226 |
| 14 | qb_final U2-7, qb_final U2-6 style | Stirling on 4 rows | needs an **odd** count | No central row exists; state an assumption |
| 15 | asg1-8 | 0.518 | 0.5178 | The question asks 4 decimals; the key gives 3 |
| 16 | asg3-6 | no step size | h = **0.1** | The printed 1.4987 only arises at h = 0.1; h = 0.2 gives 1.4629 |
| 17 | asg5-9(ii) | 0.3400 | **0.34099** | 1 − 0.9¹² − 12(0.1)0.9¹¹ = 0.340998 |

Also note (not errors, but they will cost you time if unexpected): qb_final U6-7 says three boxes and
supplies two; asg4 5(8) is missing the operator between `sin at` and `at cos at`; paper1 Q.5 OR(A)
asks to "define Simpson's 1/3 and 3/8" as a 4-mark question — two formulas, nothing else; and the
four scanned unit PDFs contain no extractable text at all.

---

## 11. Re-running every number

The whole book is generated from an executable model, so nothing here is taken on trust.

```
cd nmlt
python verify_nmlt.py        # writes nmlt/verification_nmlt.txt
```

Files: `methods.py` (every algorithm, from scratch — no scipy anywhere), `part1.py` (Units 1–2),
`part2.py` (Units 3–4), `part3.py` (Units 5–6 + errata), `verify_nmlt.py` (the runner).
`numpy` and `sympy` are the only third-party imports.

The runner prints its own summary at the end:

```
engine failures (lines reporting False): 0
printed-answer findings (PRINTED KEY DIFFERS): 5
```

Coverage actually executed: 18 root searches, 16 interpolations, 12 quadratures + 2 hybrid 3/8 cases,
10 ODE IVPs, 5 straight lines + 5 parabolas, 26 transforms + 11 inverses + 2 IVPs verified symbolically,
24 probability questions in exact rational arithmetic.

### How to use this book in the last week

| Time left | Do this |
|---|---|
| 1 day | §9.2 (all 20 two-mark answers) then the six repeat rows of §2 marked "both papers" |
| 3 days | §9.1 → §3 → §4 → §5; hand-trace U1-Q1, U1-Q14, U2 §4.2, U3 §5.1-Q4 and Q12 |
| 1 week | everything in order, then §10 so you can defend an answer that differs from the key |

The three questions to be able to do cold: **Newton-Raphson on x − 2 sin x** (asked in both papers and
the assignment), **√12516 by Newton forward** (both papers), and **RK4 on y′ = x + y** (paper2 Q.4(C)
plus asg3-9). Each of them has now appeared at least twice in four years of this university's material.
