import numpy as np
import sympy as sp
from asas_ae import bangun_ujian, pg_acak, pg_sekitar, tulis

n_siswa = 17
n_soal = 40

for i in range(1, n_soal + 1):
    exec(f'def s{i}(): pass')


x = sp.Symbol('x')


# ==============================================================================
# PART 1: DOMAIN & RANGE OF FUNCTIONS (s1 - s8)
# ==============================================================================


def s1():
    # Evaluating a quadratic function
    a = int(np.random.choice([-2, -1, 1, 2]))
    b = int(np.random.randint(-4, 5))
    c = int(np.random.randint(-5, 6))
    k = int(np.random.choice([-3, -2, -1, 1, 2, 3]))
    f = a * x**2 + b * x + c
    ans = int(f.subs(x, k))
    soal = f'The function $\\mathrm{{f}}$ is defined by $\\mathrm{{f}}(x) = {sp.latex(f)}$ for $x \\in \\mathbb{{R}}$. Find the value of $\\mathrm{{f}}({k})$.'
    pg, kunci = pg_sekitar(ans)
    pg_str = [f'${val}$' for val in pg]
    tulis(soal, pg_str, kunci)


def s2():
    # Finding the domain of a square root function
    a = int(np.random.choice([2, 3, 4]))
    k = int(np.random.randint(1, 6))
    b = a * k
    soal = f'Find the largest possible domain of the function $\\mathrm{{f}}(x) = \\sqrt{{{a}x - {b}}}$.'
    benar = f'$x \\ge {k}$'
    pengecoh = [
        f'$x > {k}$',
        f'$x \\le {k}$',
        f'$x \\ge -{k}$',
        f'$x \\ge {b}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s3():
    # Finding the domain of a rational function
    a = int(np.random.choice([2, 3, 5]))
    k = int(np.random.choice([-4, -3, -2, -1, 1, 2, 3, 4]))
    b = -a * k
    denom = a * x + b
    soal = f'State the value of $x$ that must be excluded from the domain of $\\mathrm{{f}}(x) = \\dfrac{{1}}{{{sp.latex(denom)}}}$.'
    pg, kunci = pg_sekitar(k)
    pg_str = [f'$x = {val}$' for val in pg]
    tulis(soal, pg_str, kunci)


def s4():
    # Range of an increasing linear function on a closed interval
    m = int(np.random.choice([2, 3, 4]))
    c = int(np.random.randint(-5, 6))
    x1 = int(np.random.randint(-3, 2))
    x2 = x1 + int(np.random.randint(2, 5))
    f = m * x + c
    y1 = int(f.subs(x, x1))
    y2 = int(f.subs(x, x2))
    soal = f'The function $\\mathrm{{f}}$ is defined by $\\mathrm{{f}}(x) = {sp.latex(f)}$ for ${x1} \\le x \\le {x2}$. Find the range of $\\mathrm{{f}}$.'
    benar = f'${y1} \\le \\mathrm{{f}}(x) \\le {y2}$'
    pengecoh = [
        f'${x1} \\le \\mathrm{{f}}(x) \\le {x2}$',
        f'${y1} < \\mathrm{{f}}(x) < {y2}$',
        f'${y1 - m} \\le \\mathrm{{f}}(x) \\le {y2 + m}$',
        f'$\\mathrm{{f}}(x) \\ge {y1}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s5():
    # Range of a decreasing linear function on a closed interval
    m = int(np.random.choice([-4, -3, -2]))
    c = int(np.random.randint(2, 10))
    x1 = int(np.random.randint(-2, 2))
    x2 = x1 + int(np.random.randint(2, 5))
    f = m * x + c
    y_upper = int(f.subs(x, x1))
    y_lower = int(f.subs(x, x2))
    soal = f'Given that $\\mathrm{{f}}(x) = {sp.latex(f)}$ for ${x1} \\le x \\le {x2}$, find the range of $\\mathrm{{f}}$.'
    benar = f'${y_lower} \\le \\mathrm{{f}}(x) \\le {y_upper}$'
    pengecoh = [
        f'${y_upper} \\le \\mathrm{{f}}(x) \\le {y_lower}$',
        f'${x1} \\le \\mathrm{{f}}(x) \\le {x2}$',
        f'${y_lower} < \\mathrm{{f}}(x) < {y_upper}$',
        f'$\\mathrm{{f}}(x) \\le {y_upper}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s6():
    # Range of a quadratic function in completed square form
    a = int(np.random.choice([1, 2, 3]))
    h = int(np.random.choice([-3, -2, -1, 1, 2, 3]))
    k = int(np.random.randint(-6, 7))
    inner = x - h
    expr = f'{a}({sp.latex(inner)})^2 + {k}' if k >= 0 else f'{a}({sp.latex(inner)})^2 - {abs(k)}'
    if a == 1:
        expr = expr[1:]
    soal = f'The function $\\mathrm{{f}}$ is defined by $\\mathrm{{f}}(x) = {expr}$ for $x \\in \\mathbb{{R}}$. State the range of $\\mathrm{{f}}$.'
    benar = f'$\\mathrm{{f}}(x) \\ge {k}$'
    pengecoh = [
        f'$\\mathrm{{f}}(x) \\le {k}$',
        f'$\\mathrm{{f}}(x) \\ge {h}$',
        f'$\\mathrm{{f}}(x) \\ge {-k}$',
        f'$\\mathrm{{f}}(x) > {k}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s7():
    # Range of a downward-opening quadratic function in completed square form
    h = int(np.random.choice([-3, -2, -1, 1, 2, 3]))
    k = int(np.random.randint(1, 10))
    inner = x - h
    soal = f'The function $\\mathrm{{g}}$ is defined by $\\mathrm{{g}}(x) = {k} - ({sp.latex(inner)})^2$ for $x \\in \\mathbb{{R}}$. Find the range of $\\mathrm{{g}}$.'
    benar = f'$\\mathrm{{g}}(x) \\le {k}$'
    pengecoh = [
        f'$\\mathrm{{g}}(x) \\ge {k}$',
        f'$\\mathrm{{g}}(x) \\le {h}$',
        f'$\\mathrm{{g}}(x) < {k}$',
        f'$0 \\le \\mathrm{{g}}(x) \\le {k}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s8():
    # One-to-one condition for a quadratic function
    h = int(np.random.choice([-4, -3, -2, -1, 1, 2, 3, 4]))
    c = int(np.random.randint(-5, 6))
    f = sp.expand((x - h) ** 2 + c)
    soal = f'The function $\\mathrm{{f}}(x) = {sp.latex(f)}$ is defined for $x \\ge k$. State the least possible value of $k$ for which $\\mathrm{{f}}$ is a one-to-one function.'
    pg, kunci = pg_sekitar(h)
    pg_str = [f'${val}$' for val in pg]
    tulis(soal, pg_str, kunci)


# ==============================================================================
# PART 2: COMPOSITE FUNCTIONS (s9 - s14)
# ==============================================================================


def s9():
    # Evaluating fg(a) numerically
    m1 = int(np.random.choice([2, 3, 4]))
    c1 = int(np.random.randint(-4, 5))
    m2 = int(np.random.choice([1, 2]))
    c2 = int(np.random.randint(-3, 4))
    val = int(np.random.choice([-2, -1, 1, 2, 3]))
    f = m1 * x + c1
    g = m2 * x**2 + c2
    g_val = int(g.subs(x, val))
    ans = int(f.subs(x, g_val))
    soal = f'Functions $\\mathrm{{f}}$ and $\\mathrm{{g}}$ are defined for $x \\in \\mathbb{{R}}$ by $\\mathrm{{f}}(x) = {sp.latex(f)}$ and $\\mathrm{{g}}(x) = {sp.latex(g)}$. Find the value of $\\mathrm{{fg}}({val})$.'
    pg, kunci = pg_sekitar(ans)
    pg_str = [f'${v}$' for v in pg]
    tulis(soal, pg_str, kunci)


def s10():
    # Finding algebraic expression for fg(x) with two linear functions
    a = int(np.random.choice([2, 3, 4]))
    b = int(np.random.choice([-3, -2, -1, 1, 2, 3]))
    c = int(np.random.choice([2, 3, 5]))
    d = int(np.random.choice([-4, -2, -1, 1, 2, 4]))
    f = a * x + b
    g = c * x + d
    fg = sp.expand(f.subs(x, g))
    gf = sp.expand(g.subs(x, f))
    soal = f'Given that $\\mathrm{{f}}(x) = {sp.latex(f)}$ and $\\mathrm{{g}}(x) = {sp.latex(g)}$ for $x \\in \\mathbb{{R}}$, find an expression for $\\mathrm{{fg}}(x)$.'
    benar = f'${sp.latex(fg)}$'
    pengecoh = [
        f'${sp.latex(gf)}$',
        f'${sp.latex(a * c * x + b + d)}$',
        f'${sp.latex(a * c * x + b * d)}$',
        f'${sp.latex(sp.expand(f * g))}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s11():
    # Finding algebraic expression for gf(x) with linear and quadratic functions
    a = int(np.random.choice([2, 3]))
    b = int(np.random.choice([-2, -1, 1, 2]))
    c = int(np.random.randint(-4, 5))
    f = a * x + b
    g = x**2 + c
    gf = sp.expand(g.subs(x, f))
    fg = sp.expand(f.subs(x, g))
    soal = f'The functions $\\mathrm{{f}}$ and $\\mathrm{{g}}$ are defined by $\\mathrm{{f}}(x) = {sp.latex(f)}$ and $\\mathrm{{g}}(x) = {sp.latex(g)}$ for $x \\in \\mathbb{{R}}$. Find an expression for $\\mathrm{{gf}}(x)$.'
    benar = f'${sp.latex(gf)}$'
    pengecoh = [
        f'${sp.latex(fg)}$',
        f'${sp.latex(a**2 * x**2 + b**2 + c)}$',
        f'${sp.latex(a * x**2 + b + c)}$',
        f'${sp.latex(sp.expand((a * x - b) ** 2 + c))}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s12():
    # Finding f^2(x) = ff(x)
    a = int(np.random.choice([2, 3, -2]))
    b = int(np.random.choice([-3, -2, -1, 1, 2, 3]))
    f = a * x + b
    ff = sp.expand(f.subs(x, f))
    soal = f'The function $\\mathrm{{f}}$ is defined by $\\mathrm{{f}}(x) = {sp.latex(f)}$ for $x \\in \\mathbb{{R}}$. Find an expression for $\\mathrm{{f}}^2(x)$.'
    benar = f'${sp.latex(ff)}$'
    pengecoh = [
        f'${sp.latex(sp.expand(f**2))}$',
        f'${sp.latex(a**2 * x + b)}$',
        f'${sp.latex(a**2 * x + b**2)}$',
        f'${sp.latex(2 * a * x + 2 * b)}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s13():
    # Solving an equation involving a composite function fg(x) = k
    a = int(np.random.choice([2, 3]))
    b = int(np.random.choice([-3, -1, 1, 3]))
    c = int(np.random.choice([2, 4]))
    d = int(np.random.choice([-2, -1, 1, 2]))
    ans = int(np.random.choice([-2, -1, 1, 2, 3]))
    f = a * x + b
    g = c * x + d
    fg = sp.expand(f.subs(x, g))
    rhs = int(fg.subs(x, ans))
    soal = f'Functions $\\mathrm{{f}}$ and $\\mathrm{{g}}$ are defined by $\\mathrm{{f}}(x) = {sp.latex(f)}$ and $\\mathrm{{g}}(x) = {sp.latex(g)}$ for $x \\in \\mathbb{{R}}$. Solve the equation $\\mathrm{{fg}}(x) = {rhs}$.'
    pg, kunci = pg_sekitar(ans)
    pg_str = [f'$x = {v}$' for v in pg]
    tulis(soal, pg_str, kunci)


def s14():
    # Condition for composite function fg to exist (range of g subset of domain of f)
    k = int(np.random.randint(2, 8))
    c = int(np.random.randint(1, 6))
    soal = f'The functions $\\mathrm{{f}}$ and $\\mathrm{{g}}$ are defined by $\\mathrm{{f}}(x) = \\sqrt{{x - {k}}}$ for $x \\ge {k}$, and $\\mathrm{{g}}(x) = x^2 + c$ for $x \\in \\mathbb{{R}}$. State the least value of the constant $c$ for which the composite function $\\mathrm{{fg}}$ can be formed.'
    pg, kunci = pg_sekitar(k)
    pg_str = [f'${v}$' for v in pg]
    tulis(soal, pg_str, kunci)


# ==============================================================================
# PART 3: INVERSE FUNCTIONS, THEIR DOMAIN & RANGE (s15 - s21)
# ==============================================================================


def s15():
    # Inverse of a linear function
    a = int(np.random.choice([2, 3, 4, 5]))
    b = int(np.random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]))
    f = a * x + b
    inv = (x - b) / a
    soal = f'The function $\\mathrm{{f}}$ is defined by $\\mathrm{{f}}(x) = {sp.latex(f)}$ for $x \\in \\mathbb{{R}}$. Find an expression for $\\mathrm{{f}}^{{-1}}(x)$.'
    benar = f'${sp.latex(inv)}$'
    pengecoh = [
        f'${sp.latex((x + b) / a)}$',
        f'${sp.latex(a * x - b)}$',
        f'${sp.latex(x / a - b)}$',
        f'${sp.latex((b - x) / a)}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s16():
    # Evaluating f^-1(k) directly
    a = int(np.random.choice([2, 3, 4]))
    b = int(np.random.randint(-6, 7))
    ans = int(np.random.choice([-3, -2, -1, 1, 2, 3, 4]))
    f = a * x + b
    k = int(f.subs(x, ans))
    soal = f'The function $\\mathrm{{f}}$ is defined by $\\mathrm{{f}}(x) = {sp.latex(f)}$ for $x \\in \\mathbb{{R}}$. Find the value of $\\mathrm{{f}}^{{-1}}({k})$.'
    pg, kunci = pg_sekitar(ans)
    pg_str = [f'${v}$' for v in pg]
    tulis(soal, pg_str, kunci)


def s17():
    # Inverse of a simple rational function f(x) = a / (x - b) + c
    a = int(np.random.choice([2, 3, 4, 5]))
    b = int(np.random.choice([1, 2, 3, 4]))
    soal = f'The function $\\mathrm{{f}}$ is defined by $\\mathrm{{f}}(x) = \\dfrac{{{a}}}{{x - {b}}}$ for $x \\neq {b}$. Find an expression for $\\mathrm{{f}}^{{-1}}(x)$.'
    benar = f'$\\dfrac{{{a}}}{{x}} + {b}$'
    pengecoh = [
        f'$\\dfrac{{{a}}}{{x}} - {b}$',
        f'$\\dfrac{{{a}}}{{x + {b}}}$',
        f'$\\dfrac{{x - {b}}}{{{a}}}$',
        f'$\\dfrac{{{b}}}{{x}} + {a}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s18():
    # Inverse of a quadratic function on restricted domain x >= h
    h = int(np.random.choice([1, 2, 3, 4]))
    k = int(np.random.choice([1, 2, 3, 5]))
    soal = f'The function $\\mathrm{{f}}$ is defined by $\\mathrm{{f}}(x) = (x - {h})^2 + {k}$ for $x \\ge {h}$. Find an expression for $\\mathrm{{f}}^{{-1}}(x)$.'
    benar = f'${h} + \\sqrt{{x - {k}}}$'
    pengecoh = [
        f'${h} - \\sqrt{{x - {k}}}$',
        f'${k} + \\sqrt{{x - {h}}}$',
        f'${h} + \\sqrt{{x + {k}}}$',
        f'$-{h} + \\sqrt{{x - {k}}}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s19():
    # Domain of the inverse function f^-1 (equals range of f)
    m = int(np.random.choice([2, 3]))
    c = int(np.random.randint(-3, 4))
    x1 = int(np.random.randint(0, 3))
    x2 = x1 + int(np.random.randint(2, 5))
    f = m * x + c
    y1 = int(f.subs(x, x1))
    y2 = int(f.subs(x, x2))
    soal = f'The function $\\mathrm{{f}}$ is defined by $\\mathrm{{f}}(x) = {sp.latex(f)}$ for ${x1} \\le x \\le {x2}$. State the domain of $\\mathrm{{f}}^{{-1}}$.'
    benar = f'${y1} \\le x \\le {y2}$'
    pengecoh = [
        f'${x1} \\le x \\le {x2}$',
        f'${y1} < x < {y2}$',
        f'$x \\ge {y1}$',
        f'${-y2} \\le x \\le {-y1}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s20():
    # Range of the inverse function f^-1 (equals domain of f)
    h = int(np.random.choice([1, 2, 3, 4]))
    k = int(np.random.randint(2, 8))
    soal = f'The function $\\mathrm{{f}}$ is defined by $\\mathrm{{f}}(x) = (x - {h})^2 + {k}$ for $x \\ge {h}$. State the range of $\\mathrm{{f}}^{{-1}}$.'
    benar = f'$\\mathrm{{f}}^{{-1}}(x) \\ge {h}$'
    pengecoh = [
        f'$\\mathrm{{f}}^{{-1}}(x) \\ge {k}$',
        f'$\\mathrm{{f}}^{{-1}}(x) \\le {h}$',
        f'$\\mathrm{{f}}^{{-1}}(x) \\ge 0$',
        f'$\\mathrm{{f}}^{{-1}}(x) > {h}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s21():
    # Geometric property of inverse functions (reflection in y = x)
    a = int(np.random.randint(2, 7))
    b = a + int(np.random.randint(2, 6))
    soal = f'The point $({a}, {b})$ lies on the curve $y = \\mathrm{{f}}(x)$, where $\\mathrm{{f}}$ is a one-to-one function. State the coordinates of the corresponding point that must lie on the curve $y = \\mathrm{{f}}^{{-1}}(x)$.'
    benar = f'$({b}, {a})$'
    pengecoh = [
        f'$(-{a}, -{b})$',
        f'$(-{b}, -{a})$',
        f'$({a}, -{b})$',
        f'$(-{a}, {b})$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


# ==============================================================================
# PART 4: TRANSFORMATIONS OF FUNCTIONS (s22 - s30)
# ==============================================================================


def s22():
    # Vertical translation
    k = int(np.random.choice([2, 3, 4, 5, 6]))
    arah = np.random.choice(['upwards', 'downwards'])
    if arah == 'upwards':
        benar = f'$y = \\mathrm{{f}}(x) + {k}$'
        pengecoh = [
            f'$y = \\mathrm{{f}}(x) - {k}$',
            f'$y = \\mathrm{{f}}(x + {k})$',
            f'$y = \\mathrm{{f}}(x - {k})$',
            f'$y = {k}\\mathrm{{f}}(x)$',
        ]
    else:
        benar = f'$y = \\mathrm{{f}}(x) - {k}$'
        pengecoh = [
            f'$y = \\mathrm{{f}}(x) + {k}$',
            f'$y = \\mathrm{{f}}(x - {k})$',
            f'$y = \\mathrm{{f}}(x + {k})$',
            f'$y = -\\mathrm{{f}}(x) - {k}$',
        ]
    soal = f'The graph of $y = \\mathrm{{f}}(x)$ is translated by ${k}$ units {arah}. Find the equation of the resulting graph.'
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s23():
    # Horizontal translation using translation vector
    p = int(np.random.choice([-4, -3, -2, 2, 3, 4]))
    soal = f'The graph of $y = \\mathrm{{f}}(x)$ is transformed by the translation $\\begin{{pmatrix}} {p} \\\\ 0 \\end{{pmatrix}}$. State the equation of the image.'
    if p > 0:
        benar = f'$y = \\mathrm{{f}}(x - {p})$'
        pengecoh = [
            f'$y = \\mathrm{{f}}(x + {p})$',
            f'$y = \\mathrm{{f}}(x) + {p}$',
            f'$y = \\mathrm{{f}}(x) - {p}$',
            f'$y = {p}\\mathrm{{f}}(x)$',
        ]
    else:
        ap = abs(p)
        benar = f'$y = \\mathrm{{f}}(x + {ap})$'
        pengecoh = [
            f'$y = \\mathrm{{f}}(x - {ap})$',
            f'$y = \\mathrm{{f}}(x) - {ap}$',
            f'$y = \\mathrm{{f}}(x) + {ap}$',
            f'$y = -{ap}\\mathrm{{f}}(x)$',
        ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s24():
    # Translation of an explicit quadratic equation
    p = int(np.random.choice([1, 2, 3]))
    q = int(np.random.choice([1, 2, 3, 4]))
    soal = f'The curve $y = x^2$ is translated by $\\begin{{pmatrix}} {p} \\\\ {q} \\end{{pmatrix}}$. Find the equation of the transformed curve.'
    benar = f'$y = (x - {p})^2 + {q}$'
    pengecoh = [
        f'$y = (x + {p})^2 + {q}$',
        f'$y = (x - {p})^2 - {q}$',
        f'$y = (x + {p})^2 - {q}$',
        f'$y = (x - {q})^2 + {p}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s25():
    # Reflection in the x-axis or y-axis
    sumbu = np.random.choice(['x', 'y'])
    soal = f'The graph of $y = \\mathrm{{f}}(x)$ is reflected in the ${sumbu}$-axis. State the equation of the reflected graph.'
    if sumbu == 'x':
        benar = '$y = -\\mathrm{f}(x)$'
        pengecoh = [
            '$y = \\mathrm{f}(-x)$',
            '$y = -\\mathrm{f}(-x)$',
            '$y = \\mathrm{f}^{-1}(x)$',
            '$x = -\\mathrm{f}(y)$',
        ]
    else:
        benar = '$y = \\mathrm{f}(-x)$'
        pengecoh = [
            '$y = -\\mathrm{f}(x)$',
            '$y = -\\mathrm{f}(-x)$',
            '$y = \\mathrm{f}^{-1}(x)$',
            '$y = \\mathrm{f}(x - 1)$',
        ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s26():
    # Reflection applied to a specific polynomial function
    a = int(np.random.choice([2, 3, 4]))
    b = int(np.random.choice([1, 2, 3, 5]))
    soal = f'The curve $y = x^2 - {a}x + {b}$ is reflected in the $y$-axis. Find the equation of the resulting curve.'
    benar = f'$y = x^2 + {a}x + {b}$'
    pengecoh = [
        f'$y = -x^2 + {a}x - {b}$',
        f'$y = -x^2 - {a}x - {b}$',
        f'$y = x^2 - {a}x - {b}$',
        f'$y = -x^2 + {a}x + {b}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s27():
    # Vertical stretch parallel to the y-axis
    k = int(np.random.choice([2, 3, 4, 5]))
    soal = f'The graph of $y = \\mathrm{{f}}(x)$ undergoes a stretch parallel to the $y$-axis with stretch factor ${k}$. State the equation of the transformed graph.'
    benar = f'$y = {k}\\mathrm{{f}}(x)$'
    pengecoh = [
        f'$y = \\mathrm{{f}}({k}x)$',
        f'$y = \\dfrac{{1}}{{{k}}}\\mathrm{{f}}(x)$',
        f'$y = \\mathrm{{f}}\\left(\\dfrac{{x}}{{{k}}}\\right)$',
        f'$y = \\mathrm{{f}}(x) + {k}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s28():
    # Horizontal stretch parallel to the x-axis
    k = int(np.random.choice([2, 3, 4]))
    soal = f'The graph of $y = \\mathrm{{f}}(x)$ is stretched parallel to the $x$-axis with stretch factor ${k}$. Find the equation of the resulting graph.'
    benar = f'$y = \\mathrm{{f}}\\left(\\dfrac{{1}}{{{k}}}x\\right)$'
    pengecoh = [
        f'$y = \\mathrm{{f}}({k}x)$',
        f'$y = {k}\\mathrm{{f}}(x)$',
        f'$y = \\dfrac{{1}}{{{k}}}\\mathrm{{f}}(x)$',
        f'$y = \\mathrm{{f}}(x - {k})$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s29():
    # Combined transformations: vertical stretch followed by vertical translation
    k = int(np.random.choice([2, 3]))
    c = int(np.random.choice([1, 2, 4, 5]))
    soal = f'The graph of $y = \\mathrm{{f}}(x)$ is stretched parallel to the $y$-axis with stretch factor ${k}$, followed by a translation of $\\begin{{pmatrix}} 0 \\\\ {c} \\end{{pmatrix}}$. Find the equation of the final graph.'
    benar = f'$y = {k}\\mathrm{{f}}(x) + {c}$'
    pengecoh = [
        f'$y = {k}(\\mathrm{{f}}(x) + {c})$',
        f'$y = \\mathrm{{f}}({k}x) + {c}$',
        f'$y = {k}\\mathrm{{f}}(x + {c})$',
        f'$y = \\dfrac{{1}}{{{k}}}\\mathrm{{f}}(x) + {c}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s30():
    # Effect of combined transformations on a specific coordinate point
    x0 = int(np.random.choice([2, 4, 6]))
    y0 = int(np.random.choice([1, 2, 3, 4]))
    p = int(np.random.choice([1, 2, 3]))
    x_new = x0 // 2
    y_new = y0 + p
    soal = f'The point $({x0}, {y0})$ lies on the graph of $y = \\mathrm{{f}}(x)$. Find the coordinates of the corresponding point on the graph of $y = \\mathrm{{f}}(2x) + {p}$.'
    benar = f'$({x_new}, {y_new})$'
    pengecoh = [
        f'$({2 * x0}, {y_new})$',
        f'$({x_new}, {y0 - p})$',
        f'$({x0}, {2 * y0 + p})$',
        f'$({2 * x0}, {2 * y0 + p})$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


# Ubah n_soal = 40 di bagian atas asas_10ae4.py


def _buat_tikz_piecewise(pts, label_func=r'y = \mathrm{f}(x)', x_min=-5, x_max=5, y_min=-4, y_max=4):
    """Helper membuat kode TikZ grafik fungsi piecewise linear dengan grid yang rapi."""
    coords = ' -- '.join(f'({px},{py})' for px, py in pts)
    dots = '\n'.join(f'  \\fill ({px},{py}) circle (1.5pt);' for px, py in pts)
    lx, ly = pts[-1]
    pos_label = 'above right' if ly < y_max - 1 else 'below right'

    tikz = (
        '\n\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.45, every node/.style={font=\\scriptsize}]\n'
        f'  \\draw[step=1, gray!35, very thin] ({x_min},{y_min}) grid ({x_max},{y_max});\n'
        f'  \\draw[->, >=latex, thick] ({x_min - 0.4},0) -- ({x_max + 0.5},0) node[right] {{$x$}};\n'
        f'  \\draw[->, >=latex, thick] (0,{y_min - 0.4}) -- (0,{y_max + 0.5}) node[above] {{$y$}};\n'
        '  \\node[below left] at (0,0) {$0$};\n'
        f'  \\foreach \\x in {{{x_min},...,{x_max}}} {{\n'
        '    \\ifnum\\x=0\\else\\draw (\\x,0.12) -- (\\x,-0.12) node[below] {$\\x$};\\fi\n'
        '  }\n'
        f'  \\foreach \\y in {{{y_min},...,{y_max}}} {{\n'
        '    \\ifnum\\y=0\\else\\draw (0.12,\\y) -- (-0.12,\\y) node[left] {$\\y$};\\fi\n'
        '  }\n'
        f'  \\draw[very thick, black] {coords};\n'
        f'{dots}\n'
        f'  \\node[{pos_label}] at ({lx},{ly}) {{${label_func}$}};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
    )
    return tikz


# ==============================================================================
# PART 5: GRAPHICAL FUNCTIONS & TRANSFORMATIONS WITH TIKZ (s31 - s40)
# ==============================================================================


def s31():
    # Domain and Range from a randomized piecewise graph
    x0 = int(np.random.choice([-4, -3]))
    x1 = int(np.random.choice([-1, 0]))
    x2 = int(np.random.choice([1, 2]))
    x3 = int(np.random.choice([3, 4]))

    y_vals = [int(v) for v in np.random.choice([-3, -2, -1, 1, 2, 3], size=4, replace=False)]
    pts = [(x0, y_vals[0]), (x1, y_vals[1]), (x2, y_vals[2]), (x3, y_vals[3])]
    y_min_val, y_max_val = min(y_vals), max(y_vals)

    tikz = _buat_tikz_piecewise(pts)
    soal = (
        f'The diagram shows the graph of $y = \\mathrm{{f}}(x)$ for ${x0} \\le x \\le {x3}$.'
        f'{tikz}'
        'State the range of $\\mathrm{f}$.'
    )
    benar = f'${y_min_val} \\le \\mathrm{{f}}(x) \\le {y_max_val}$'
    pengecoh = [
        f'${x0} \\le \\mathrm{{f}}(x) \\le {x3}$',
        f'${y_min_val} < \\mathrm{{f}}(x) < {y_max_val}$',
        f'${y_vals[0]} \\le \\mathrm{{f}}(x) \\le {y_vals[-1]}$',
        f'$\\mathrm{{f}}(x) \\ge {y_min_val}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s32():
    # Evaluating a point or f(a) + f(b) from a randomized graph
    pts = [
        (-4, int(np.random.choice([-2, -1, 1, 2]))),
        (-2, int(np.random.choice([-3, 0, 2, 3]))),
        (1, int(np.random.choice([-2, 1, 2, 3]))),
        (4, int(np.random.choice([-3, -1, 0, 2]))),
    ]
    idx1, idx2 = np.random.choice(4, size=2, replace=False)
    xa, ya = pts[idx1]
    xb, yb = pts[idx2]
    ans = ya + yb

    tikz = _buat_tikz_piecewise(pts)
    soal = (
        'The diagram shows the graph of $y = \\mathrm{f}(x)$.'
        f'{tikz}'
        f'Find the value of $\\mathrm{{f}}({xa}) + \\mathrm{{f}}({xb})$.'
    )
    pg, kunci = pg_sekitar(ans)
    pg_str = [f'${v}$' for v in pg]
    tulis(soal, pg_str, kunci)


def s33():
    # Vertical translation: finding the new coordinates of a key vertex
    k = int(np.random.choice([-3, -2, 2, 3]))
    pts = [
        (-3, int(np.random.choice([-1, 0, 1]))),
        (0, int(np.random.choice([-1, 1]))),
        (3, int(np.random.choice([-1, 0, 1]))),
    ]
    vx, vy = pts[1]
    vy_new = vy + k
    arah = f'{k} units upwards' if k > 0 else f'{abs(k)} units downwards'
    eq_str = f'y = \\mathrm{{f}}(x) + {k}' if k > 0 else f'y = \\mathrm{{f}}(x) - {abs(k)}'

    tikz = _buat_tikz_piecewise(pts)
    soal = (
        f'The diagram shows the graph of $y = \\mathrm{{f}}(x)$, which has a vertex at $({vx}, {vy})$.'
        f'{tikz}'
        f'The graph is translated by {arah} to give the graph of ${eq_str}$. '
        'State the coordinates of the image of this vertex.'
    )
    benar = f'$({vx}, {vy_new})$'
    pengecoh = [
        f'$({vx + k}, {vy})$',
        f'$({vx}, {vy - k})$',
        f'$({vx - k}, {vy})$',
        f'$({vx}, {-vy_new})$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s34():
    # Horizontal translation: identifying equation from shifted graph (two curves shown)
    p = int(np.random.choice([-2, 2]))
    pts_f = [(-2, 0), (0, 2), (2, 0)]
    pts_g = [(px + p, py) for px, py in pts_f]

    coords_f = ' -- '.join(f'({px},{py})' for px, py in pts_f)
    coords_g = ' -- '.join(f'({px},{py})' for px, py in pts_g)

    tikz = (
        '\n\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.45, every node/.style={font=\\scriptsize}]\n'
        '  \\draw[step=1, gray!35, very thin] (-5,-2) grid (5,4);\n'
        '  \\draw[->, >=latex, thick] (-5.4,0) -- (5.5,0) node[right] {$x$};\n'
        '  \\draw[->, >=latex, thick] (0,-2.4) -- (0,4.5) node[above] {$y$};\n'
        '  \\node[below left] at (0,0) {$0$};\n'
        '  \\foreach \\x in {-4,-2,2,4} { \\draw (\\x,0.12) -- (\\x,-0.12) node[below] {$\\x$}; }\n'
        '  \\foreach \\y in {-2,2,4} { \\draw (0.12,\\y) -- (-0.12,\\y) node[left] {$\\y$}; }\n'
        f'  \\draw[very thick, black] {coords_f};\n'
        '  \\node[above] at (0,2.1) {$y=\\mathrm{f}(x)$};\n'
        f'  \\draw[very thick, dashed, black] {coords_g};\n'
        f'  \\node[above] at ({p},2.1) {{$y=\\mathrm{{g}}(x)$}};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
    )
    soal = (
        'The diagram shows the graph of $y = \\mathrm{f}(x)$ (solid line) and its translated image $y = \\mathrm{g}(x)$ (dashed line).'
        f'{tikz}'
        'Express $\\mathrm{g}(x)$ in terms of $\\mathrm{f}(x)$.'
    )
    if p > 0:
        benar = f'$\\mathrm{{g}}(x) = \\mathrm{{f}}(x - {p})$'
        pengecoh = [
            f'$\\mathrm{{g}}(x) = \\mathrm{{f}}(x + {p})$',
            f'$\\mathrm{{g}}(x) = \\mathrm{{f}}(x) + {p}$',
            f'$\\mathrm{{g}}(x) = \\mathrm{{f}}(x) - {p}$',
            f'$\\mathrm{{g}}(x) = {p}\\mathrm{{f}}(x)$',
        ]
    else:
        ap = abs(p)
        benar = f'$\\mathrm{{g}}(x) = \\mathrm{{f}}(x + {ap})$'
        pengecoh = [
            f'$\\mathrm{{g}}(x) = \\mathrm{{f}}(x - {ap})$',
            f'$\\mathrm{{g}}(x) = \\mathrm{{f}}(x) - {ap}$',
            f'$\\mathrm{{g}}(x) = \\mathrm{{f}}(x) + {ap}$',
            f'$\\mathrm{{g}}(x) = -{ap}\\mathrm{{f}}(x)$',
        ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s35():
    # Reflection in the x-axis: new coordinates of a specific endpoint
    pts = [
        (-3, int(np.random.choice([1, 2, 3]))),
        (0, int(np.random.choice([-1, 1]))),
        (4, int(np.random.choice([-3, -2, 2, 3]))),
    ]
    px, py = pts[2]
    tikz = _buat_tikz_piecewise(pts)
    soal = (
        'The diagram shows the graph of $y = \\mathrm{f}(x)$.'
        f'{tikz}'
        f'The graph is reflected in the $x$-axis to form the graph of $y = -\\mathrm{{f}}(x)$. '
        f'Find the new coordinates of the endpoint $({px}, {py})$.'
    )
    benar = f'$({px}, {-py})$'
    pengecoh = [
        f'$(-{px}, {py})$',
        f'$(-{px}, {-py})$',
        f'$({py}, {px})$',
        f'$({px}, {py})$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s36():
    # Reflection in the y-axis: identifying equation from reflected graph (two curves shown)
    pts_f = [(0, 1), (2, 3), (4, 1)]
    variant = int(np.random.choice([1, 2]))
    if variant == 2:
        pts_f = [(0, -1), (2, -3), (4, -1)]
    pts_g = [(-px, py) for px, py in pts_f]

    coords_f = ' -- '.join(f'({px},{py})' for px, py in pts_f)
    coords_g = ' -- '.join(f'({px},{py})' for px, py in pts_g)

    tikz = (
        '\n\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.45, every node/.style={font=\\scriptsize}]\n'
        '  \\draw[step=1, gray!35, very thin] (-5,-4) grid (5,4);\n'
        '  \\draw[->, >=latex, thick] (-5.4,0) -- (5.5,0) node[right] {$x$};\n'
        '  \\draw[->, >=latex, thick] (0,-4.4) -- (0,4.5) node[above] {$y$};\n'
        '  \\node[below left] at (0,0) {$0$};\n'
        '  \\foreach \\x in {-4,-2,2,4} { \\draw (\\x,0.12) -- (\\x,-0.12) node[below] {$\\x$}; }\n'
        '  \\foreach \\y in {-4,-2,2,4} { \\draw (0.12,\\y) -- (-0.12,\\y) node[left] {$\\y$}; }\n'
        f'  \\draw[very thick, black] {coords_f};\n'
        f'  \\node[right] at (3.2,{pts_f[1][1]}) {{$y=\\mathrm{{f}}(x)$}};\n'
        f'  \\draw[very thick, dashed, black] {coords_g};\n'
        f'  \\node[left] at (-3.2,{pts_g[1][1]}) {{$y=\\mathrm{{g}}(x)$}};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
    )
    soal = (
        'The diagram shows the graph of $y = \\mathrm{f}(x)$ (solid line) and its reflection $y = \\mathrm{g}(x)$ (dashed line).'
        f'{tikz}'
        'State the equation of the reflected graph $y = \\mathrm{g}(x)$.'
    )
    benar = '$y = \\mathrm{f}(-x)$'
    pengecoh = [
        '$y = -\\mathrm{f}(x)$',
        '$y = -\\mathrm{f}(-x)$',
        '$y = \\mathrm{f}^{-1}(x)$',
        '$y = \\mathrm{f}(x - 4)$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s37():
    # Vertical stretch parallel to the y-axis: finding new range from graph
    k = int(np.random.choice([2, 3]))
    y_low = int(np.random.choice([-2, -1]))
    y_high = int(np.random.choice([1, 2]))
    pts = [(-3, y_low), (0, y_high), (3, 0)]
    tikz = _buat_tikz_piecewise(pts, y_min=-3, y_max=3)

    soal = (
        'The diagram shows the graph of $y = \\mathrm{f}(x)$ for $-3 \\le x \\le 3$.'
        f'{tikz}'
        f'The graph undergoes a stretch parallel to the $y$-axis with stretch factor ${k}$ to form the graph of $y = {k}\\mathrm{{f}}(x)$. '
        'Find the range of the transformed function.'
    )
    benar = f'${k * y_low} \\le y \\le {k * y_high}$'
    pengecoh = [
        f'${y_low} \\le y \\le {y_high}$',
        f'${y_low + k} \\le y \\le {y_high + k}$',
        f'${-3 * k} \\le y \\le {3 * k}$',
        f'${y_low - k} \\le y \\le {y_high - k}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s38():
    # Horizontal stretch parallel to the x-axis: finding new domain from graph
    k = int(np.random.choice([2, 3]))
    x_left = int(np.random.choice([-2, -1]))
    x_right = int(np.random.choice([1, 2]))
    pts = [(x_left, 0), (0, 2), (x_right, -1)]
    tikz = _buat_tikz_piecewise(pts, x_min=-4, x_max=4, y_min=-3, y_max=3)

    soal = (
        f'The diagram shows the graph of $y = \\mathrm{{f}}(x)$ defined for ${x_left} \\le x \\le {x_right}$.'
        f'{tikz}'
        f'The graph is stretched parallel to the $x$-axis with stretch factor ${k}$ to give the graph of $y = \\mathrm{{f}}\\left(\\dfrac{{1}}{{{k}}}x\\right)$. '
        'State the domain of the resulting function.'
    )
    benar = f'${k * x_left} \\le x \\le {k * x_right}$'
    pengecoh = [
        f'${x_left} \\le x \\le {x_right}$',
        f'${x_left - k} \\le x \\le {x_right + k}$',
        f'$-{k} \\le x \\le {2 * k}$',
        f'${x_left} < x < {x_right}$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s39():
    # Combined transformations: reading vertex from graph and applying y = a*f(x) + b
    a = int(np.random.choice([2, 3]))
    b = int(np.random.choice([-3, -2, 1, 2]))
    vx = int(np.random.choice([-2, -1, 1, 2]))
    vy = int(np.random.choice([1, 2]))
    pts = [(-4, 0), (vx, vy), (4, 0)]
    tikz = _buat_tikz_piecewise(pts, y_min=-2, y_max=3)

    vy_new = a * vy + b
    eq_str = f'y = {a}\\mathrm{{f}}(x) + {b}' if b > 0 else f'y = {a}\\mathrm{{f}}(x) - {abs(b)}'

    soal = (
        f'The diagram shows the graph of $y = \\mathrm{{f}}(x)$, which has a maximum point at $({vx}, {vy})$.'
        f'{tikz}'
        f'Find the coordinates of the maximum point on the transformed graph ${eq_str}$.'
    )
    benar = f'$({vx}, {vy_new})$'
    pengecoh = [
        f'$({a * vx}, {vy_new})$',
        f'$({vx}, {a * (vy + b)})$',
        f'$({vx + b}, {a * vy})$',
        f'$({vx}, {vy + b})$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)


def s40():
    # Combined transformations: horizontal stretch/reflection and translation on a point from graph
    px = int(np.random.choice([2, 4]))
    py = int(np.random.choice([1, 2, 3]))
    c = int(np.random.choice([1, 2]))
    pts = [(-2, 0), (0, 1), (px, py)]
    tikz = _buat_tikz_piecewise(pts, x_min=-3, x_max=5, y_min=-1, y_max=4)

    x_new = px // 2
    y_new = -py + c

    soal = (
        f'The diagram shows the graph of $y = \\mathrm{{f}}(x)$ passing through the endpoint $P({px}, {py})$.'
        f'{tikz}'
        f'Find the coordinates of the point corresponding to $P$ on the graph of $y = -\\mathrm{{f}}(2x) + {c}$.'
    )
    benar = f'$({x_new}, {y_new})$'
    pengecoh = [
        f'$({2 * px}, {y_new})$',
        f'$({x_new}, {py + c})$',
        f'$({-x_new}, {py + c})$',
        f'$({x_new}, {-py - c})$',
    ]
    pg, kunci = pg_acak(benar, pengecoh)
    tulis(soal, pg, kunci)





































































if __name__ == '__main__':
    bangun_ujian(
        n_siswa=n_siswa,
        n_soal=n_soal,
        ruang_soal=globals(),
        prefix_output='10ae4',
        mapel='Math',
        hari_tanggal='Thursday/10 December 2026',
        kelas_guru='10 AE 4/Indra Bayu M.',
    )
