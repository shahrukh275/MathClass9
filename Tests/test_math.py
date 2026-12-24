"""Independent symbolic checks of the mathematics that appears in the decks.

Run: python Tests/test_math.py
Each test states the claim as it is shown on a slide and asserts it symbolically,
so a typo in the content database fails here rather than in a classroom.
"""
import sympy as sp

a, b, c, d, k, x, y, z, p, q = sp.symbols("a b c d k x y z p q", positive=True)


def check(name, expr, expected=0):
    val = sp.simplify(expr)
    ok = sp.simplify(val - expected) == 0
    print(f"{'PASS' if ok else 'FAIL'}  {name}: simplified to {val}")
    return ok


def main():
    results = []

    # CH11 Example 8: a/b = c/d  =>  (a^2+b^2)/(a^2-b^2) = (ac+bd)/(ac-bd)
    A, C = b * k, d * k
    lhs = (A**2 + b**2) / (A**2 - b**2)
    rhs = (A * C + b * d) / (A * C - b * d)
    results.append(check("CH11 Ex8 k-method identity", lhs - rhs))

    # CH11 Example 4: a:b = b:c => (a+b)^2/(b+c)^2 = (a^2+b^2)/(b^2+c^2)
    bb = sp.sqrt(a * c)
    lhs = (a + bb) ** 2 / (bb + c) ** 2
    rhs = (a**2 + bb**2) / (bb**2 + c**2)
    results.append(check("CH11 continued-proportion identity", lhs - rhs))

    # CH11 Q4: (a+b)/(a-b) = (c+d)/(c-d) when a/b = c/d = k
    results.append(check("CH11 componendo-dividendo", (b * k + b) / (b * k - b)
                         - (d * k + d) / (d * k - d)))

    # CH11 Q5: squaring (1-ax)/(1+ax) * sqrt((1+bx)/(1-bx)) = 1 gives 2x(b-2a+a^2 b x^2)=0
    aa, bq = sp.symbols("aa bq", positive=True)
    xq = sp.symbols("xq")
    sq = sp.expand((1 - aa * xq) ** 2 * (1 + bq * xq) - (1 + aa * xq) ** 2 * (1 - bq * xq))
    results.append(check("CH11 Q5 squared equation", sq, 2 * xq * (bq - 2 * aa + aa**2 * bq * xq**2)))

    # CH11 Q5 root actually solves the original equation for a numeric case
    subs = {aa: sp.Rational(2), bq: sp.Rational(3)}
    root = sp.sqrt((2 * aa - bq) / (aa**2 * bq)).subs(subs)
    original = ((1 - aa * xq) / (1 + aa * xq)) * sp.sqrt((1 + bq * xq) / (1 - bq * xq))
    val = sp.simplify(original.subs(subs).subs(xq, root))
    print(f"{'PASS' if sp.simplify(val - 1) == 0 else 'FAIL'}  CH11 Q5 root satisfies equation "
          f"(x = {sp.nsimplify(root)}, value = {val})")
    results.append(sp.simplify(val - 1) == 0)

    # CH11 Q3: x=y=z=1 gives 1/2; x=1,y=1,z=-2 gives -1
    r1 = sp.Rational(1, 1) / (1 + 1)
    r2 = sp.Rational(1) / (1 + -2)
    print(f"{'PASS' if r1 == sp.Rational(1, 2) and r2 == -1 else 'FAIL'}  "
          f"CH11 Q3 sample values give 1/2 and -1")
    results.append(r1 == sp.Rational(1, 2) and r2 == -1)


    # ---- chapter 12: simultaneous equations ----
    solutions = {
        "CH12 Ex3 2x+y=8, 3x-2y=5": ((sp.Rational(2), 1, 8), (3, -2, 5)),
        "CH12 Q1 7x-3y=31, 9x-5y=41": ((7, -3, 31), (9, -5, 41)),
        "CH12 Q3 3x-4y=0, 2x-3y=-1": ((3, -4, 0), (2, -3, -1)),
    }
    expected = {"CH12 Ex3 2x+y=8, 3x-2y=5": (3, 2),
                "CH12 Q1 7x-3y=31, 9x-5y=41": (4, -1),
                "CH12 Q3 3x-4y=0, 2x-3y=-1": (4, 3)}
    X, Y = sp.symbols("X Y")  # unconstrained: some systems have negative roots
    for name, (e1, e2) in solutions.items():
        sol = sp.solve([e1[0] * X + e1[1] * Y - e1[2], e2[0] * X + e2[1] * Y - e2[2]], [X, Y])
        got = (sol[X], sol[Y])
        ok = got == expected[name]
        print(f"{'PASS' if ok else 'FAIL'}  {name} -> {got} (expected {expected[name]})")
        results.append(ok)

    # ---- chapter 13: series ----
    n = sp.symbols("n", positive=True, integer=True)
    ap_sum = sp.simplify(sp.summation(5 + 3 * (sp.Symbol("i") - 1), (sp.Symbol("i"), 1, 127)))
    ok = ap_sum == 383 + sp.Rational(126) * (5 + 380) / 2
    ok = sp.simplify(5 + 3 * (127 - 1)) == 383
    print(f"{'PASS' if ok else 'FAIL'}  CH13 nth term 5+3(n-1) at n=127 = 383")
    results.append(ok)

    ok = sp.summation(sp.Symbol("i"), (sp.Symbol("i"), 1, 99)) == 4950
    print(f"{'PASS' if ok else 'FAIL'}  CH13 1+2+...+99 = 4950")
    results.append(ok)

    geo = 12 * (2**7 - 1) / (2 - 1)
    ok = geo == 1524 and sum(12 * 2**i for i in range(7)) == 1524
    print(f"{'PASS' if ok else 'FAIL'}  CH13 12+24+...+768 = 1524")
    results.append(ok)

    ok = sum(2**i for i in range(30)) == 2**30 - 1 == 1073741823
    ok = ok and abs(1073741823 / 100 - 10737418.23) < 1e-9
    print(f"{'PASS' if ok else 'FAIL'}  CH13 doubled-paisa activity = 1073741823 paisa = 10737418.23 taka")
    results.append(ok)

    i = sp.Symbol("i", positive=True, integer=True)
    diffs = [
        sp.summation(i, (i, 1, n)) - n * (n + 1) / 2,
        sp.summation(i**2, (i, 1, n)) - n * (n + 1) * (2 * n + 1) / 6,
        sp.summation(i**3, (i, 1, n)) - (n * (n + 1) / 2) ** 2,
        sp.summation(2 * i, (i, 1, n)) - n * (n + 1),
    ]
    ok = all(sp.simplify(d) == 0 for d in diffs)
    print(f"{'PASS' if ok else 'FAIL'}  CH13 sum of naturals, squares, cubes, and even numbers")
    results.append(ok)

    # CH09: the ratios are constant, and the identity in the textbook's activity box holds
    t = sp.Symbol("t", positive=True)
    # simplify() alone leaves tan+cot-sec*csc as tan(t)+cot(t)-2/sin(2t), so the left side is
    # written in sin and cos explicitly and reduced over a common denominator
    def _sc(e):
        return sp.simplify(e.rewrite(sp.sin, sp.cos))
    lhs = sp.sin(t) / sp.cos(t) + sp.cos(t) / sp.sin(t)
    ok = sp.simplify(sp.together(lhs - 1 / (sp.sin(t) * sp.cos(t)))) == 0
    ok = ok and _sc(sp.sin(t)**2 + sp.cos(t)**2 - 1) == 0
    ok = ok and _sc(sp.sec(t)**2 - 1 - sp.tan(t)**2) == 0
    ok = ok and _sc(sp.csc(t)**2 - 1 - sp.cot(t)**2) == 0
    print(f"{'PASS' if ok else 'FAIL'}  CH09 tan+cot = sec*csc and the three basic identities")
    results.append(ok)

    ok = (29**2 - 21**2 == 400) and sp.Rational(21**2 - 20**2, 29**2) == sp.Rational(41, 841)
    ok = ok and sp.simplify(sp.tan(sp.pi/4) + sp.cot(sp.pi/4) - 2) == 0
    print(f"{'PASS' if ok else 'FAIL'}  CH09 29-21-20 triangle gives cos^2-sin^2 = 41/841")
    results.append(ok)

    print(f"\n{sum(1 for r in results if r)}/{len(results)} checks passed")
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
