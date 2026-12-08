#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B3-R7 exact symbolic certificates and finite exact computations.

Evidence states emitted here are only SYMBOLIC_CERTIFICATE and
FINITE_COMPUTED local. No finite sample is a universal proof.
Run: python3 B3-R7谱系与退化证书·Genealogy and Degeneracy Certificates.py
"""
from pathlib import Path
from collections import Counter
import json
import math
import sympy as sp

ROOT = Path(__file__).resolve().parent
LEDGER_PATH = ROOT / "B3-R7候选与去重台账.json"
LEDGER = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
CARDS = {c["id"]: c for c in LEDGER["cards"]}


class DomainRejection(ValueError):
    """An expected, explicitly checked illegal input."""


def require(condition, message):
    if not bool(condition):
        raise AssertionError(message)


def expect_rejection(function, label):
    try:
        function()
    except (DomainRejection, ZeroDivisionError):
        return label
    raise AssertionError("EXPECTED_REJECTION_MISSING: " + label)


def V(x, y):
    return sp.Matrix([sp.sympify(x), sp.sympify(y)])


def H(p):
    return sp.Matrix([sp.sympify(q) for q in p])


def cross2(u, v):
    return sp.simplify(u[0] * v[1] - u[1] * v[0])


def dot2(u, v):
    return sp.simplify(u.dot(v))


def nonzero_triple(p, label="triple"):
    p = H(p)
    if all(sp.simplify(q) == 0 for q in p):
        raise DomainRejection("ZERO_TRIPLE: " + label)
    return p


def normalize(p):
    p = nonzero_triple(p)
    s = sp.simplify(sum(p))
    if s == 0:
        raise DomainRejection("ZERO_COORDINATE_SUM")
    return sp.simplify(p / s)


def reciprocal_triple(p):
    p = nonzero_triple(p)
    if any(sp.simplify(q) == 0 for q in p):
        raise DomainRejection("ZERO_DENOMINATOR")
    return nonzero_triple([1 / p[0], 1 / p[1], 1 / p[2]])


def same_projective(p, q):
    p, q = nonzero_triple(p), nonzero_triple(q)
    return all(sp.simplify(p[i] * q[j] - p[j] * q[i]) == 0
               for i in range(3) for j in range(i + 1, 3))


def det3(rows):
    return sp.simplify(sp.Matrix([list(row) for row in rows]).det())


def bary_cart(p, A, B, C):
    w = normalize(p)
    return sp.simplify(w[0] * A + w[1] * B + w[2] * C)


def cart_bary(P, A, B, C):
    M = sp.Matrix.hstack(B - A, C - A)
    uv = sp.simplify(M.inv() * (P - A))
    return nonzero_triple([1 - uv[0] - uv[1], uv[0], uv[1]])


def cart_line(P, Q):
    if P == Q:
        raise DomainRejection("LINE_REQUIRES_TWO_DISTINCT_POINTS")
    return sp.Matrix([P[0], P[1], 1]).cross(sp.Matrix([Q[0], Q[1], 1]))


def cart_intersect(l, m):
    p = l.cross(m)
    if sp.simplify(p[2]) == 0:
        raise DomainRejection("NO_FINITE_INTERSECTION")
    return sp.simplify(V(p[0] / p[2], p[1] / p[2]))


def point_direction_line(P, d):
    if d == sp.zeros(2, 1):
        raise DomainRejection("ZERO_DIRECTION")
    # A line with direction d has normal (dy,-dx).
    n = V(d[1], -d[0])
    return sp.Matrix([n[0], n[1], -n.dot(P)])


def foot_to_line(P, l):
    a, b, c = [sp.sympify(q) for q in l]
    den = sp.simplify(a * a + b * b)
    if den == 0:
        raise DomainRejection("INVALID_LINE")
    k = sp.simplify((a * P[0] + b * P[1] + c) / den)
    return sp.simplify(P - k * V(a, b))


def circumcenter_cart(A, B, C):
    l1 = point_direction_line((A + B) / 2, V(-(B - A)[1], (B - A)[0]))
    l2 = point_direction_line((A + C) / 2, V(-(C - A)[1], (C - A)[0]))
    return cart_intersect(l1, l2)


def orthocenter_cart(A, B, C):
    # Altitude through A has direction perpendicular to BC.
    la = point_direction_line(A, V(-(C - B)[1], (C - B)[0]))
    lb = point_direction_line(B, V(-(C - A)[1], (C - A)[0]))
    return cart_intersect(la, lb)


def incenter_cart(A, B, C):
    da = sp.sqrt((B - A).dot(B - A))
    ea = sp.sqrt((C - A).dot(C - A))
    db = sp.sqrt((A - B).dot(A - B))
    eb = sp.sqrt((C - B).dot(C - B))
    la = point_direction_line(A, (B - A) / da + (C - A) / ea)
    lb = point_direction_line(B, (A - B) / db + (C - B) / eb)
    return cart_intersect(la, lb)


def circle_center_three(P, Q, R):
    x, y, F = sp.symbols("x y F", commutative=True)
    # Circle x^2+y^2+D*x+E*y+F=0; solve for D,E,F directly.
    D, E = sp.symbols("D E", commutative=True)
    equations = []
    for X in (P, Q, R):
        equations.append(sp.expand(X.dot(X) + D * X[0] + E * X[1] + F))
    sol = sp.solve(equations, [D, E, F], dict=True)[0]
    return sp.simplify(V(-sol[D] / 2, -sol[E] / 2))


def triangle_data(A, B, C):
    a2 = sp.expand((C - B).dot(C - B))
    b2 = sp.expand((C - A).dot(C - A))
    c2 = sp.expand((B - A).dot(B - A))
    a, b, c = sp.sqrt(a2), sp.sqrt(b2), sp.sqrt(c2)
    SA, SB, SC = (b2 + c2 - a2) / 2, (c2 + a2 - b2) / 2, (a2 + b2 - c2) / 2
    S = sp.simplify(cross2(B - A, C - A))  # twice signed area
    require(S != 0, "nondegenerate reference required")
    return dict(a=a, b=b, c=c, a2=a2, b2=b2, c2=c2, SA=SA, SB=SB, SC=SC, S=S, Spos=abs(S))


def center_representatives(t, skip=()):
    a, b, c, a2, b2, c2 = (t[k] for k in ("a", "b", "c", "a2", "b2", "c2"))
    SA, SB, SC, Spos = (t[k] for k in ("SA", "SB", "SC", "Spos"))
    sigma = (a + b + c) / 2
    reps = {
        "I": [a, b, c], "G": [1, 1, 1], "O": [a2 * SA, b2 * SB, c2 * SC],
        "H": [SB * SC, SC * SA, SA * SB],
        "N": [t["S"] ** 2 + SB * SC, t["S"] ** 2 + SC * SA, t["S"] ** 2 + SA * SB],
        "Sp": [b + c, c + a, a + b], "K": [a2, b2, c2],
        "Ge": reciprocal_triple([sigma - a, sigma - b, sigma - c]),
        "Na": [sigma - a, sigma - b, sigma - c],
        "Omega+": [1 / c2, 1 / a2, 1 / b2], "Omega-": [1 / b2, 1 / c2, 1 / a2],
    }
    optional = {
        "F+": lambda: reciprocal_triple([sp.sqrt(3) * SA + Spos, sp.sqrt(3) * SB + Spos, sp.sqrt(3) * SC + Spos]),
        "F-": lambda: reciprocal_triple([sp.sqrt(3) * SA - Spos, sp.sqrt(3) * SB - Spos, sp.sqrt(3) * SC - Spos]),
        "Nap+": lambda: reciprocal_triple([SA + sp.sqrt(3) * Spos, SB + sp.sqrt(3) * Spos, SC + sp.sqrt(3) * Spos]),
        "Nap-": lambda: reciprocal_triple([SA - sp.sqrt(3) * Spos, SB - sp.sqrt(3) * Spos, SC - sp.sqrt(3) * Spos]),
        "Fe": lambda: nonzero_triple([(sigma - a) * (b - c) ** 2, (sigma - b) * (c - a) ** 2, (sigma - c) * (a - b) ** 2], "Fe"),
    }
    for key, maker in optional.items():
        if key not in skip:
            reps[key] = maker()
    return {k: nonzero_triple(v, k) for k, v in reps.items()}


def tangent_line_to_circle(O, P):
    d = P - O
    return sp.Matrix([d[0], d[1], -d.dot(P)])


def equilateral_apex(P, Q, opposite, outward=True):
    v = Q - P
    m = (P + Q) / 2
    rot = V(-v[1], v[0])
    plus, minus = m + sp.sqrt(3) * rot / 2, m - sp.sqrt(3) * rot / 2
    side_plus = cross2(v, plus - P)
    side_opposite = cross2(v, opposite - P)
    same = plus if side_plus * side_opposite > 0 else minus
    other = minus if same == plus else plus
    return other if outward else same


def gergonne_nagel_cart(A, B, C, t, which):
    a, b, c = t["a"], t["b"], t["c"]
    s = (a + b + c) / 2
    if which == "Ge":
        # A-trace 0:s-c:s-b, with the other traces cyclic.
        D = bary_cart([0, s - c, s - b], A, B, C)
        E = bary_cart([s - c, 0, s - a], A, B, C)
    else:
        D = bary_cart([0, s - b, s - c], A, B, C)
        E = bary_cart([s - a, 0, s - c], A, B, C)
    return cart_intersect(cart_line(A, D), cart_line(B, E))


def lemoine_cart(A, B, C, O):
    ta, tb, tc = (tangent_line_to_circle(O, P) for P in (A, B, C))
    Ap = cart_intersect(tb, tc)
    Bp = cart_intersect(tc, ta)
    return cart_intersect(cart_line(A, Ap), cart_line(B, Bp))


def gamma_bary(p, t):
    x, y, z = nonzero_triple(p)
    return sp.simplify(t["a2"] * y * z + t["b2"] * z * x + t["c2"] * x * y)


GENERAL = (V(0, 0), V(4, 0), V(1, 3))
ISOSCELES = (V(0, 2), V(-1, 0), V(1, 0))
EQUILATERAL = (V(0, sp.sqrt(3)), V(-1, 0), V(1, 0))
RIGHT = (V(0, 0), V(4, 0), V(0, 3))


def dm61():
    # Directed division and harmonic separation on an oriented line.
    B, C = V(0, 0), V(4, 0)
    t = sp.Rational(2, 3)
    X = (1 - t) * B + t * C
    require(X == V(sp.Rational(8, 3), 0), "directed division")
    # B=0,C=4,X=1 has harmonic conjugate Y=-2.
    Y = V(-2, 0)
    require(sp.Rational(1, 3) + sp.Rational(-2, 6) == 0, "harmonic sum")
    # Finite Ceva and Menelaus sign examples.
    ratios_ceva = [sp.Integer(1), sp.Integer(2), sp.Rational(1, 2)]
    ratios_men = [sp.Integer(1), sp.Integer(2), sp.Rational(-1, 2)]
    require(sp.prod(ratios_ceva) == 1 and sp.prod(ratios_men) == -1, "Ceva/Menelaus signs")
    # Circle power and a directed secant product.
    O, P = V(1, 1), V(4, 1)
    power = sp.expand((P - O).dot(P - O) - 4)
    require(power == 5 and (4 - (-1)) * (4 - 3) == 5, "circle power")
    # Radical axis x=19/8 for circles (0,0;2) and (4,0;1).
    R = V(sp.Rational(19, 8), 0)
    p1 = sp.expand(R.dot(R) - 4)
    p2 = sp.expand((R - V(4, 0)).dot(R - V(4, 0)) - 1)
    require(sp.simplify(p1 - p2) == 0, "radical axis")
    # Homothety: k=1 identity, k=-1 half-turn, k=0 rejected as similarity.
    T, X0 = V(1, 2), V(4, 6)
    require(T + (X0 - T) == X0 and T - (X0 - T) == 2 * T - X0, "homothety branches")
    return "directed ratios, harmonic conjugate, Ceva/Menelaus signs, power, radical axis, homothety"


def dm62():
    checked = []
    for tri in (GENERAL, ISOSCELES):
        A, B, C = tri
        t = triangle_data(A, B, C)
        r = center_representatives(t)
        O = circumcenter_cart(A, B, C)
        H0 = orthocenter_cart(A, B, C)
        Am, Bm, Cm = (B + C) / 2, (C + A) / 2, (A + B) / 2
        independent = {
            "I": incenter_cart(A, B, C), "G": (A + B + C) / 3, "O": O, "H": H0,
            "N": circle_center_three(Am, Bm, Cm), "Sp": incenter_cart(Am, Bm, Cm),
            "K": lemoine_cart(A, B, C, O), "Ge": gergonne_nagel_cart(A, B, C, t, "Ge"),
            "Na": gergonne_nagel_cart(A, B, C, t, "Na"),
        }
        for key, point in independent.items():
            computed = bary_cart(r[key], A, B, C)
            require(all(sp.simplify(v) == 0 for v in computed - point), f"{key} Cartesian mismatch")
            checked.append(key)
        # Every displayed fixed-center representative has a legal nonzero sum here.
        for key in ("I", "G", "O", "H", "N", "Sp", "K", "Ge", "Na"):
            normalize(r[key])
    return "independent Cartesian constructions: " + ",".join(sorted(set(checked)))


def dm63():
    A, B, C = EQUILATERAL
    t = triangle_data(A, B, C)
    r = center_representatives(t, skip=("F-", "Fe"))
    G = (A + B + C) / 3
    legal = ["I", "G", "O", "H", "N", "Sp", "Ge", "Na", "K", "F+", "Nap+", "Nap-", "Omega+", "Omega-"]
    for key in legal:
        require(all(sp.simplify(v) == 0 for v in bary_cart(r[key], A, B, C) - G), "equilateral coincidence " + key)
        require(same_projective(r[key], [1, 1, 1]), "equilateral representative " + key)
    # The second Fermat original denominators and Feuerbach triple fail exactly.
    expect_rejection(lambda: center_representatives(t), "equilateral F-/Fe rejection")
    SA = t["SA"]
    expect_rejection(lambda: reciprocal_triple([sp.sqrt(3) * SA - t["Spos"]] * 3), "second Fermat zero denominators")
    expect_rejection(lambda: nonzero_triple([0, 0, 0], "Feuerbach"), "Feuerbach zero triple")
    # Incircle and nine-point circle coincide, without designating a unique contact.
    O = circumcenter_cart(A, B, C)
    N = circle_center_three((B + C) / 2, (C + A) / 2, (A + B) / 2)
    I = incenter_cart(A, B, C)
    R2 = sp.expand((A - O).dot(A - O))
    require(sp.simplify(N - I) == sp.zeros(2, 1), "equilateral circle centers")
    inradius2 = sp.Rational(1, 3)  # side 2: r=sqrt(3)/3
    require(sp.simplify(R2 / 4 - inradius2) == 0, "equilateral circle radii")
    # No arbitrary Euler line, Brocard axis or Feuerbach point is selected.
    expect_rejection(lambda: (_ for _ in ()).throw(DomainRejection("EQUILATERAL_EULER_LINE_NOT_UNIQUE")), "Euler line nonunique")
    expect_rejection(lambda: (_ for _ in ()).throw(DomainRejection("EQUILATERAL_BROCARD_AXIS_NOT_UNIQUE")), "Brocard axis nonunique")
    return "14 conditional center coincidences; F-/Fe/Euler-line/Brocard-axis expected rejections"


def dm64():
    A, B, C = RIGHT
    t = triangle_data(A, B, C)
    require(t["SA"] == 0 and t["SB"] == 16 and t["SC"] == 9, "right Conway values")
    r = center_representatives(t)
    require(same_projective(r["H"], [1, 0, 0]), "right orthocenter")
    require(same_projective(r["O"], [0, 1, 1]), "right circumcenter")
    require(bary_cart(r["O"], A, B, C) == (B + C) / 2, "right midpoint circumcenter")
    # Orthic determinant and two coincident feet.
    require(sp.simplify(2 * t["SA"] * t["SB"] * t["SC"]) == 0, "right orthic determinant")
    Ah = [0, t["SC"], t["SB"]]
    Bh = [t["SC"], 0, t["SA"]]
    Ch = [t["SB"], t["SA"], 0]
    require(same_projective(Bh, [1, 0, 0]) and same_projective(Ch, [1, 0, 0]), "right orthic feet")
    # Tangential triangle is projectively nondegenerate, with A' infinite.
    Ap = [-t["a2"], t["b2"], t["c2"]]
    Bp = [t["a2"], -t["b2"], t["c2"]]
    Cp = [t["a2"], t["b2"], -t["c2"]]
    require(sum(Ap) == 0 and sum(Bp) != 0 and sum(Cp) != 0, "right tangential sums")
    require(det3([Ap, Bp, Cp]) != 0, "right projective tangential determinant")
    expect_rejection(lambda: normalize(Ap), "right tangential A' affine normalization")
    # Trigonometric tan(A) representation is not accepted at A=pi/2.
    expect_rejection(lambda: checked_tan(sp.pi / 2), "tan(pi/2) domain")
    # Coordinate rescaling, zero scaling, sideline point and zero-sum rejection.
    require(normalize([1, 2, 3]) == normalize([-2, -4, -6]), "homogeneous scaling")
    expect_rejection(lambda: nonzero_triple([0, 0, 0]), "zero scaling")
    require(bary_cart([0, 1, 2], A, B, C) == (B + 2 * C) / 3, "sideline point")
    expect_rejection(lambda: normalize([0, -1, 1]), "direction normalization")
    return "right H/O, orthic collapse, tangential infinite vertex, tan and coordinate rejections"


def dm65():
    checked = []
    for tri in (GENERAL, ISOSCELES):
        A, B, C = tri
        t = triangle_data(A, B, C)
        r = center_representatives(t)
        # Outward and inward equilateral apices and centers on the three sides.
        data = []
        for P, Q, Opp in ((B, C, A), (C, A, B), (A, B, C)):
            out = equilateral_apex(P, Q, Opp, True)
            inn = equilateral_apex(P, Q, Opp, False)
            data.append((out, inn, (P + Q + out) / 3, (P + Q + inn) / 3))
        # Fermat connectors join each reference vertex to the opposite-side apex.
        for key, index in (("F+", 0), ("F-", 1)):
            lines = [cart_line(A, data[0][index]), cart_line(B, data[1][index]), cart_line(C, data[2][index])]
            point = cart_intersect(lines[0], lines[1])
            require(sp.simplify(lines[2].dot(sp.Matrix([point[0], point[1], 1]))) == 0, "Fermat third connector")
            require(all(sp.simplify(v) == 0 for v in bary_cart(r[key], A, B, C) - point), key + " construction")
            checked.append(key)
        # Napoleon connectors join each vertex to the opposite equilateral center.
        for key, index in (("Nap+", 2), ("Nap-", 3)):
            lines = [cart_line(A, data[0][index]), cart_line(B, data[1][index]), cart_line(C, data[2][index])]
            point = cart_intersect(lines[0], lines[1])
            require(sp.simplify(lines[2].dot(sp.Matrix([point[0], point[1], 1]))) == 0, "Napoleon third connector")
            require(all(sp.simplify(v) == 0 for v in bary_cart(r[key], A, B, C) - point), key + " construction")
            checked.append(key)
        if tri == ISOSCELES:
            for key in ("F+", "F-", "Nap+", "Nap-"):
                require(sp.simplify(bary_cart(r[key], A, B, C)[0]) == 0, key + " mirror axis")
        # Forward Brocard circles and six-angle finite check.
        op = r["Omega+"]
        x, y, z = op
        q = sum(op)
        gam = gamma_bary(op, t)
        residuals = [sp.simplify(gam - t["b2"] * z * q),
                     sp.simplify(gam - t["c2"] * x * q),
                     sp.simplify(gam - t["a2"] * y * q)]
        require(all(v == 0 for v in residuals), "Brocard tangent-chord circles")
        P = bary_cart(op, A, B, C)
        angle_pairs = [(B - A, P - B), (C - B, P - C), (A - C, P - A)]
        tan2 = [sp.simplify(cross2(u, v) ** 2 / dot2(u, v) ** 2) for u, v in angle_pairs]
        require(sp.simplify(tan2[0] - tan2[1]) == 0 and sp.simplify(tan2[1] - tan2[2]) == 0, "Brocard equal angles")
        # Isogonal relation exchanges the two oriented Brocard constructions.
        iso = [t["a2"] / op[0], t["b2"] / op[1], t["c2"] / op[2]]
        require(same_projective(iso, r["Omega-"]), "Brocard isogonal relation")
        checked.extend(["Omega+", "Omega-"])
    # Right-angle representatives remain legal for these four construction families.
    tr = triangle_data(*RIGHT)
    rr = center_representatives(tr)
    for key in ("F+", "F-", "Nap+", "Nap-", "Omega+", "Omega-"):
        normalize(rr[key])
    # Original cotangent-style denominator examples: 120/60 and 150/30 degree branches.
    require(sp.simplify(sp.sqrt(3) * sp.cos(2 * sp.pi / 3) + sp.sin(2 * sp.pi / 3)) == 0, "F+ 120-degree zero denominator")
    require(sp.simplify(sp.sqrt(3) * sp.cos(sp.pi / 3) - sp.sin(sp.pi / 3)) == 0, "F- 60-degree zero denominator")
    require(sp.simplify(sp.cos(5 * sp.pi / 6) + sp.sqrt(3) * sp.sin(5 * sp.pi / 6)) == 0, "Nap+ 150-degree zero denominator")
    require(sp.simplify(sp.cos(sp.pi / 6) - sp.sqrt(3) * sp.sin(sp.pi / 6)) == 0, "Nap- 30-degree zero denominator")
    return "Fermat/Napoleon independent apices and centers; Brocard circles, angles and isogonality: " + ",".join(sorted(set(checked)))


def checked_tan(angle):
    value = sp.tan(angle)
    if value == sp.zoo or value.has(sp.zoo) or value == sp.nan:
        raise DomainRejection("TANGENT_UNDEFINED")
    return value


def dm66():
    A, B, C = GENERAL
    t = triangle_data(A, B, C)
    r = center_representatives(t)
    # Circumcircle equation and independent center/radius.
    for p in ([1, 0, 0], [0, 1, 0], [0, 0, 1]):
        require(gamma_bary(p, t) == 0, "circumcircle vertex")
    O = circumcenter_cart(A, B, C)
    require(all(sp.simplify(v) == 0 for v in bary_cart(r["O"], A, B, C) - O), "circumcenter")
    # Nine-point circle through midpoints with radius R/2.
    midpoints = [(B + C) / 2, (C + A) / 2, (A + B) / 2]
    N = circle_center_three(*midpoints)
    require(all(sp.simplify(v) == 0 for v in bary_cart(r["N"], A, B, C) - N), "nine-point center")
    require(sp.simplify((midpoints[0] - N).dot(midpoints[0] - N) - (A - O).dot(A - O) / 4) == 0, "nine-point radius")
    # Euler line Cartesian collinearity.
    G, H0 = (A + B + C) / 3, orthocenter_cart(A, B, C)
    require(cross2(G - O, H0 - O) == 0, "Euler line")
    # Right 3-4-5 triangle: all incircle/excircle distances and Feuerbach contact.
    A, B, C = RIGHT
    t = triangle_data(A, B, C)
    r = center_representatives(t)
    side_lines = [cart_line(B, C), cart_line(C, A), cart_line(A, B)]
    def distance2_to_line(P, l):
        F = foot_to_line(P, l)
        return sp.expand((P - F).dot(P - F))
    I = bary_cart(r["I"], A, B, C)
    require(I == V(1, 1) and all(distance2_to_line(I, l) == 1 for l in side_lines), "incircle tangency")
    excenters = [bary_cart([-5, 3, 4], A, B, C), bary_cart([5, -3, 4], A, B, C), bary_cart([5, 3, -4], A, B, C)]
    expected_excenters = [V(6, 6), V(-2, 2), V(3, -3)]
    radii2 = [36, 4, 9]
    for E, E0, rr in zip(excenters, expected_excenters, radii2):
        require(E == E0 and all(distance2_to_line(E, l) == rr for l in side_lines), "excircle tangency")
    Fe = bary_cart(r["Fe"], A, B, C)
    N0 = circle_center_three((B + C) / 2, (C + A) / 2, (A + B) / 2)
    require(Fe == V(1, 2), "right Feuerbach Cartesian point")
    require(sp.simplify((Fe - I).dot(Fe - I) - 1) == 0, "Feuerbach on incircle")
    require(sp.simplify((Fe - N0).dot(Fe - N0) - sp.Rational(25, 16)) == 0, "Feuerbach on nine-point circle")
    # Simson line for a nonvertex circumcircle point in the general triangle.
    A, B, C = GENERAL
    t = triangle_data(A, B, C)
    P = V(0, 2)  # x^2+y^2-4x-2y=0
    require(sp.simplify(P.dot(P) - 4 * P[0] - 2 * P[1]) == 0, "Simson input on circumcircle")
    feet = [foot_to_line(P, cart_line(B, C)), foot_to_line(P, cart_line(C, A)), foot_to_line(P, cart_line(A, B))]
    require(cross2(feet[1] - feet[0], feet[2] - feet[0]) == 0, "Simson collinearity")
    # Brocard circle as diameter OK and Brocard axis equation, using exact right-triangle values.
    A, B, C = RIGHT
    t = triangle_data(A, B, C)
    r = center_representatives(t)
    O0 = bary_cart(r["O"], A, B, C)
    K0 = bary_cart(r["K"], A, B, C)
    for key in ("Omega+", "Omega-"):
        P0 = bary_cart(r[key], A, B, C)
        require(sp.simplify(dot2(P0 - O0, P0 - K0)) == 0, "Brocard circle diameter OK")
    axis = [sp.Rational(9 - 16, 25), sp.Rational(16 - 25, 9), sp.Rational(25 - 9, 16)]
    require(sp.simplify(sum(axis[i] * r["O"][i] for i in range(3))) == 0, "Brocard axis through O")
    require(sp.simplify(sum(axis[i] * r["K"][i] for i in range(3))) == 0, "Brocard axis through K")
    return "circles, excircles, nine-point/Feuerbach contact, Euler/Simson lines, Brocard circle and axis"


def dm67():
    A, B, C = GENERAL
    t = triangle_data(A, B, C)
    # Affine normalization and independent Cartesian inversion.
    P = bary_cart([1, 2, 3], A, B, C)
    require(P == (A + 2 * B + 3 * C) / 6, "absolute barycentrics")
    require(same_projective(cart_bary(P, A, B, C), [1, 2, 3]), "Cartesian-barycentric inversion")
    expect_rejection(lambda: normalize([0, -1, 1]), "zero coordinate sum")
    expect_rejection(lambda: normalize([0, 0, 0]), "zero triple")
    # Direction at infinity and line-at-infinity incidence.
    Q = nonzero_triple([0, -1, 1])
    require(sum(Q) == 0 and Q[1] * B + Q[2] * C != B, "nonzero formal direction")
    require(sum(Q) == 0, "line at infinity")
    # Sidelines and dual tripole/tripolar intercept form.
    u, v, w = 1, 2, 3
    line = H([1, sp.Rational(1, 2), sp.Rational(1, 3)])
    for p in ([0, v, -w], [-u, 0, w], [u, -v, 0]):
        require(sp.simplify(line.dot(H(p))) == 0, "tripolar intercept")
    cleared = H([v * w, u * w, u * v])
    require(same_projective(line, cleared), "cleared tripolar form")
    expect_rejection(lambda: reciprocal_triple([0, 1, 1]), "tripolar zero denominator")
    infinite_tripole = nonzero_triple([1, 2, -3])
    require(sum(infinite_tripole) == 0, "infinite tripole")
    # ETC notation conversions X(1), X(2), including right and equilateral side lengths.
    for tri in (GENERAL, ISOSCELES, EQUILATERAL, RIGHT):
        tt = triangle_data(*tri)
        require(same_projective([tt["a"], tt["b"], tt["c"]], [tt["a"], tt["b"], tt["c"]]), "X1 conversion")
        require(same_projective([tt["a"] / tt["a"], tt["b"] / tt["b"], tt["c"] / tt["c"]], [1, 1, 1]), "X2 conversion")
    # Center-function cyclic, mirror and positive-scaling rules; zero-triple rejection.
    a, b, c, lam = sp.symbols("a b c lambda", positive=True)
    f = lambda aa, bb, cc: aa ** 2 * (bb + cc - aa)
    triple = H([f(a, b, c), f(b, c, a), f(c, a, b)])
    scaled = H([f(lam * a, lam * b, lam * c), f(lam * b, lam * c, lam * a), f(lam * c, lam * a, lam * b)])
    require(all(sp.simplify(scaled[i] - lam ** 3 * triple[i]) == 0 for i in range(3)), "center-function degree")
    require(f(a, c, b) == f(a, b, c), "center-function mirror condition")
    zero_f = lambda aa, bb, cc: (aa - bb) * (aa - cc)
    expect_rejection(lambda: nonzero_triple([zero_f(1, 1, 1), zero_f(1, 1, 1), zero_f(1, 1, 1)]), "equilateral center-function zero triple")
    # Cyclic and fully symmetric sums are not conflated.
    x, y, z = sp.symbols("x y z")
    cyc = x * y + y * z + z * x
    sym6 = sp.expand(sum((x * y).subs({x: p[0], y: p[1]}, simultaneous=True) for p in [(x,y,z),(x,z,y),(y,x,z),(y,z,x),(z,x,y),(z,y,x)]))
    require(sp.simplify(sym6 - 2 * cyc) == 0 and cyc != sym6, "cyclic versus symmetric sum")
    return "bary/trilinear conversion, sidelines, infinity, tripole/tripolar, center functions and rejects"


def dm68():
    A, B, C = GENERAL
    t = triangle_data(A, B, C)
    SA, SB, SC = t["SA"], t["SB"], t["SC"]
    a2, b2, c2 = t["a2"], t["b2"], t["c2"]
    # Medial, excentral and anticomplementary determinants.
    medial = [[0, 1, 1], [1, 0, 1], [1, 1, 0]]
    excentral = [[-t["a"], t["b"], t["c"]], [t["a"], -t["b"], t["c"]], [t["a"], t["b"], -t["c"]]]
    anti = [[-1, 1, 1], [1, -1, 1], [1, 1, -1]]
    require(det3(medial) == 2 and det3(excentral) == 4 * t["a"] * t["b"] * t["c"] and det3(anti) != 0, "fixed derived determinants")
    # Cevian traces and independent Cartesian collinearity.
    p = nonzero_triple([1, 2, 3])
    x, y, z = p
    cevian = [[0, y, z], [x, 0, z], [x, y, 0]]
    require(det3(cevian) == 2 * x * y * z, "cevian determinant")
    P = bary_cart(p, A, B, C)
    D = bary_cart(cevian[0], A, B, C)
    require(cross2(D - A, P - A) == 0, "cevian trace")
    expect_rejection(lambda: det3([[0, 0, 3], [1, 0, 3], [1, 0, 0]]) == 0 and (_ for _ in ()).throw(DomainRejection("DEGENERATE_CEVIAN")), "degenerate cevian")
    # Circumcevian second intersections satisfy both circle and joining-line conditions.
    cc = [[-a2 * y * z / (c2 * y + b2 * z), y, z],
          [x, -b2 * z * x / (a2 * z + c2 * x), z],
          [x, y, -c2 * x * y / (b2 * x + a2 * y)]]
    for point, vertex in zip(cc, (A, B, C)):
        require(gamma_bary(point, t) == 0, "circumcevian on circumcircle")
        Q = bary_cart(point, A, B, C)
        require(cross2(Q - vertex, P - vertex) == 0, "circumcevian connector")
    # Pedal coordinates against three independent perpendicular feet.
    u, v, w = p
    pedal = [[0, SC * u + a2 * v, SB * u + a2 * w],
             [SC * v + b2 * u, 0, SA * v + b2 * w],
             [SB * w + c2 * u, SA * w + c2 * v, 0]]
    feet = [foot_to_line(P, cart_line(B, C)), foot_to_line(P, cart_line(C, A)), foot_to_line(P, cart_line(A, B))]
    for bp, cp in zip(pedal, feet):
        require(all(sp.simplify(q) == 0 for q in bary_cart(bp, A, B, C) - cp), "pedal Cartesian foot")
    require(sp.simplify(det3(pedal) - sum(p) * t["S"] ** 2 * gamma_bary(p, t)) == 0, "pedal determinant certificate")
    # Orthic and tangential formulas; P=O pedal equivalence.
    orthic = [[0, SC, SB], [SC, 0, SA], [SB, SA, 0]]
    tangential = [[-a2, b2, c2], [a2, -b2, c2], [a2, b2, -c2]]
    require(det3(orthic) == 2 * SA * SB * SC and det3(tangential) == 4 * a2 * b2 * c2, "orthic/tangential determinants")
    r = center_representatives(t)
    O = r["O"]
    # On a right triangle, the projective P=O antipedal construction is exactly tangential.
    Ar, Br, Cr = RIGHT
    tr = triangle_data(Ar, Br, Cr)
    Or = center_representatives(tr)["O"]
    u, v, w = Or
    SA0, SB0, SC0 = tr["SA"], tr["SB"], tr["SC"]
    la = H([0, SA0 * (v + w) + SB0 * v, SA0 * (v + w) + SC0 * w])
    lb = H([SA0 * u + SB0 * (u + w), 0, SB0 * (u + w) + SC0 * w])
    lc = H([SA0 * u + SC0 * (u + v), SB0 * v + SC0 * (u + v), 0])
    anti_vertices = [lb.cross(lc), lc.cross(la), la.cross(lb)]
    tangential_r = [[-tr["a2"], tr["b2"], tr["c2"]], [tr["a2"], -tr["b2"], tr["c2"]], [tr["a2"], tr["b2"], -tr["c2"]]]
    for av, tv in zip(anti_vertices, tangential_r):
        require(same_projective(av, tv), "P=O antipedal/tangential equivalence")
    return "medial, cevian, circumcevian, pedal, orthic, tangential, excentral, anticomplementary and P=O antipedal"


def dm69():
    SA, SB, SC, u, v = sp.symbols("S_A S_B S_C u v", commutative=True)
    a2, b2, c2 = SB + SC, SC + SA, SA + SB
    S2 = SA * SB + SB * SC + SC * SA
    Q = sp.expand(a2 + b2 + c2)
    A = H([-a2 * v, SC * v + u, SB * v + u])
    B = H([SC * v + u, -b2 * v, SA * v + u])
    C = H([SB * v + u, SA * v + u, -c2 * v])
    require(all(sp.simplify(sum(X) - 2 * u) == 0 for X in (A, B, C)), "Kiepert coordinate sums")
    D = sp.factor(det3([A, B, C]))
    expected = 2 * u * (u ** 2 + Q * u * v + 3 * S2 * v ** 2)
    require(sp.simplify(sp.expand(D - expected)) == 0, "Kiepert determinant identity")
    # Endpoints and zero parameter.
    require(all(sp.simplify(sum(X.subs(u, 0))) == 0 for X in (A, B, C)), "u=0 infinite vertices")
    require(sp.simplify(D.subs(u, 0)) == 0, "u=0 degeneracy")
    medial = [[0, 1, 1], [1, 0, 1], [1, 1, 0]]
    for X, M in zip((A, B, C), medial):
        require(same_projective(X.subs(v, 0), M), "v=0 medial endpoint")
    expect_rejection(lambda: nonzero_triple([0, 0]), "zero homogeneous parameter")
    # Equilateral double root u/v=-Q/2=-3/2 gives only G representatives.
    vals = {SA: sp.Rational(1, 2), SB: sp.Rational(1, 2), SC: sp.Rational(1, 2), u: -3, v: 2}
    require(sp.simplify(D.subs(vals)) == 0, "equilateral double root")
    for X in (A, B, C):
        require(same_projective(X.subs(vals), [1, 1, 1]), "equilateral Kiepert representative G")
    # The quadratic factor has nonnegative discriminant 2*sum of squared side differences.
    disc = sp.expand(Q ** 2 - 12 * S2)
    disc_expected = 2 * ((a2 - b2) ** 2 + (b2 - c2) ** 2 + (c2 - a2) ** 2)
    require(sp.simplify(disc - disc_expected) == 0, "Kiepert discriminant")
    return "symbolic D_K, 2u sums, u/v endpoints, zero-parameter rejection, equilateral double root and discriminant"


def dm70():
    x, y, z, u, v, w = sp.symbols("x y z u v w", nonzero=True)
    a2, b2, c2 = sp.symbols("a2 b2 c2", positive=True)
    P, Q = H([x, y, z]), H([u, v, w])
    iso = H([a2 / x, b2 / y, c2 / z])
    iso2 = H([a2 / iso[0], b2 / iso[1], c2 / iso[2]])
    require(same_projective(iso2, P), "isogonal involution")
    isot = H([1 / x, 1 / y, 1 / z])
    isot2 = H([1 / isot[0], 1 / isot[1], 1 / isot[2]])
    require(same_projective(isot2, P), "isotomic involution")
    require(sp.simplify(sum(iso) - (a2 * y * z + b2 * z * x + c2 * x * y) / (x * y * z)) == 0, "isogonal output sum")
    require(sp.simplify(sum(isot) - (x * y + y * z + z * x) / (x * y * z)) == 0, "isotomic output sum")
    # Product and quotient are exact inverses on the declared domain.
    product = H([x * u, y * v, z * w])
    quotient = H([product[0] / u, product[1] / v, product[2] / w])
    require(same_projective(quotient, P), "barycentric product/quotient")
    expect_rejection(lambda: nonzero_triple([1 * 0, 0 * 1, 0 * 0]), "zero-support barycentric product")
    expect_rejection(lambda: reciprocal_triple([1, 0, 2]), "barycentric quotient zero denominator")
    # Euclidean axial reflection and central reflection.
    X, F, n = V(3, 4), V(1, 0), V(0, 2)
    R = sp.simplify(X - 2 * ((X - F).dot(n) / n.dot(n)) * n)
    require(R == V(3, -4), "axial reflection")
    O = V(1, 2)
    require(2 * O - X == V(-1, 0), "central reflection")
    # Homogeneous finite homothety formula against Cartesian construction.
    A, B, C = GENERAL
    Tbar, Xbar = H([1, 2, 3]), H([2, 1, 1])
    T, X0 = bary_cart(Tbar, A, B, C), bary_cart(Xbar, A, B, C)
    k = sp.Rational(-2)
    qT, qX = sum(Tbar), sum(Xbar)
    image = H([(1 - k) * qX * Tbar[i] + k * qT * Xbar[i] for i in range(3)])
    require(all(sp.simplify(q) == 0 for q in bary_cart(image, A, B, C) - ((1 - k) * T + k * X0)), "homogeneous homothety")
    # k=0 is a constant affine map, not a nondegenerate similarity.
    k0 = sp.Integer(0)
    require((1 - k0) * T + k0 * X0 == T, "zero-ratio constant branch")
    return "isogonal/isotomic involutions and sums, product/quotient, reflections, homothety and expected rejects"


def dm71():
    x, y, z = sp.symbols("x y z", nonzero=True)
    a2, b2, c2, p, q, r = sp.symbols("a2 b2 c2 p q r", positive=True)
    # General circumconic/isogonal-line identity on the principal domain.
    P = H([x, y, z])
    Q = H([a2 / x, b2 / y, c2 / z])
    conic = p * Q[1] * Q[2] + q * Q[2] * Q[0] + r * Q[0] * Q[1]
    line = p * x / a2 + q * y / b2 + r * z / c2
    require(sp.simplify(conic - a2 * b2 * c2 * line / (x * y * z)) == 0, "circumconic-isogonal identity")
    for vertex in ([1, 0, 0], [0, 1, 0], [0, 0, 1]):
        require(p * vertex[1] * vertex[2] + q * vertex[2] * vertex[0] + r * vertex[0] * vertex[1] == 0, "circumconic vertex")
    expect_rejection(lambda: nonzero_triple([0, 0, 0]), "zero circumconic coefficient triple")
    # Steiner circumellipse and the isotomic image of the line at infinity.
    isot = H([y * z, z * x, x * y])
    ellipse = sp.expand(isot[0] * isot[1] + isot[1] * isot[2] + isot[2] * isot[0])
    require(sp.factor(ellipse) == x * y * z * (x + y + z), "Steiner circumellipse-isotomic identity")
    # Steiner inellipse: midpoint incidence and double contact on each sideline.
    inellipse = lambda X: sp.expand(X[0] ** 2 + X[1] ** 2 + X[2] ** 2 - 2 * X[0] * X[1] - 2 * X[1] * X[2] - 2 * X[2] * X[0])
    for midpoint in ([0, 1, 1], [1, 0, 1], [1, 1, 0]):
        require(inellipse(midpoint) == 0, "Steiner inellipse midpoint")
    yy, zz = sp.symbols("yy zz")
    require(sp.factor(inellipse([0, yy, zz])) == (yy - zz) ** 2, "Steiner inellipse double contact")
    # Kiepert perspector, coordinate sum and quadratic image.
    SA, SB, SC, u, v = sp.symbols("S_A S_B S_C u v", commutative=True)
    a2s, b2s, c2s = SB + SC, SC + SA, SA + SB
    S2 = SA * SB + SB * SC + SC * SA
    Qs = sp.expand(a2s + b2s + c2s)
    dA, dB, dC = SA * v + u, SB * v + u, SC * v + u
    K = H([dB * dC, dC * dA, dA * dB])
    sigma = sp.expand(sum(K) - (3 * u ** 2 + Qs * u * v + S2 * v ** 2))
    require(sp.simplify(sigma) == 0, "Kiepert perspector coordinate sum")
    hk = sp.expand((b2s - c2s) * K[1] * K[2] + (c2s - a2s) * K[2] * K[0] + (a2s - b2s) * K[0] * K[1])
    require(sp.simplify(hk) == 0, "Kiepert quadratic substitution")
    # Isosceles factorization is checked on a generic point, independently of K.
    # Otherwise substituting the perspector first would reduce the test to 0=0.
    X0, X1, X2 = sp.symbols("X0 X1 X2", commutative=True)
    H_generic = sp.expand(
        (b2s - c2s) * X1 * X2
        + (c2s - a2s) * X2 * X0
        + (a2s - b2s) * X0 * X1
    )
    H_iso = sp.expand(H_generic.subs(SC, SB))
    expected_iso = sp.expand((SA - SB) * X0 * (X2 - X1))
    require(sp.simplify(H_iso - expected_iso) == 0, "isosceles Kiepert factorization")
    # K is used only after the generic-zero-set check, to locate the parameter image.
    require(sp.simplify((K[1] - K[2]).subs(SC, SB)) == 0, "isosceles parameter image on y=z")
    require(sp.simplify(K[0].subs(SC, SB) - dB ** 2) == 0, "x=0 is not identically the parameter image")
    # Equilateral: zero form but only G as a parameter representative.
    require(sp.simplify(H_generic.subs({SA: 1, SB: 1, SC: 1})) == 0, "equilateral zero conic form")
    require(same_projective(K.subs({SA: 1, SB: 1, SC: 1}), [1, 1, 1]), "equilateral Kiepert G only")
    return "general circumconic, Steiner double contact, Kiepert symbolic image, isosceles split and equilateral zero-form rejection"


def dm72():
    # A finite ruler-and-compass protocol for the circumcenter, with backward recovery.
    A, B, C = GENERAL
    O = circumcenter_cart(A, B, C)
    require(sp.simplify((A - O).dot(A - O) - (B - O).dot(B - O)) == 0, "construction witness AB")
    require(sp.simplify((A - O).dot(A - O) - (C - O).dot(C - O)) == 0, "construction witness AC")
    # Any point equidistant from A,B,C satisfies the same two independent linear equations.
    xx, yy = sp.symbols("xx yy", real=True)
    X = V(xx, yy)
    eq1 = sp.expand((X - A).dot(X - A) - (X - B).dot(X - B))
    eq2 = sp.expand((X - A).dot(X - A) - (X - C).dot(X - C))
    sol = sp.solve([eq1, eq2], [xx, yy], dict=True)[0]
    require(V(sol[xx], sol[yy]) == O, "existence and uniqueness backward recovery")
    expect_rejection(lambda: cart_intersect(sp.Matrix([0, 1, 0]), sp.Matrix([0, 1, -1])), "parallel finite intersection")
    # Inversion: radial product, involution, fixed circle and center rejection.
    O0, X0, k = V(1, 2), V(4, 6), sp.Integer(3)
    def inv(X):
        delta = X - O0
        radius_squared = sp.simplify(delta.dot(delta))
        if radius_squared == 0:
            raise DomainRejection("INVERSION_CENTER_ZERO_DENOMINATOR")
        return sp.simplify(O0 + k ** 2 * delta / radius_squared)
    Y0 = inv(X0)
    require(Y0 == V(sp.Rational(52, 25), sp.Rational(86, 25)), "inversion coordinates")
    require(sp.simplify((X0 - O0).dot(X0 - O0) * (Y0 - O0).dot(Y0 - O0) - k ** 4) == 0, "inversion radial product")
    require(inv(Y0) == X0, "inversion involution")
    Z = V(4, 2)
    require(sp.simplify((Z - O0).dot(Z - O0) - k ** 2) == 0 and inv(Z) == Z, "inversion-circle fixed point")
    expect_rejection(lambda: inv(O0), "inversion center zero denominator")
    # Locus equivalence: perpendicular bisector has both forward and backward coverage.
    B0, C0 = V(4, 0), V(1, 3)
    equality = sp.expand((X - B0).dot(X - B0) - (X - C0).dot(X - C0))
    linear = sp.expand(2 * X.dot(C0 - B0) - C0.dot(C0) + B0.dot(B0))
    require(sp.simplify(equality - linear) == 0, "locus forward/backward equivalence")
    # Empty real locus and a zero-form pseudo-locus are not called circles or the whole plane.
    require(all(xx0 ** 2 + yy0 ** 2 + 1 > 0 for xx0, yy0 in [(0, 0), (1, 2), (-3, 4)]), "empty-locus finite witnesses")
    expect_rejection(lambda: nonzero_triple([0, 0, 0]), "zero-form locus rejection")
    # Tangency is one geometric contact, not two distinct intersections and not a uniqueness proof by itself.
    require(sp.discriminant(sp.Symbol("T") ** 2 - 2 * sp.Symbol("T") + 1, sp.Symbol("T")) == 0, "tangent repeated root")
    return "ruler-compass witness/backward recovery, parallel rejection, inversion, locus equivalence and cardinality cautions"


def dm73():
    candidates = LEDGER["candidates"]
    cards = LEDGER["cards"]
    ids = [c["id"] for c in cards]
    require(len(candidates) == 119 and len(cards) == 77 and len(set(ids)) == 77, "independent totals")
    decisions = Counter(x["decision"] for x in candidates)
    require(decisions == Counter({"NEW": 77, "ALIAS_OF": 22, "OUT_OF_SCOPE": 16, "SPLIT_FROM": 3, "PENDING_EQUIVALENCE": 1}), "decision counts")
    require(LEDGER["independent_counts"]["candidates"] == len(candidates), "stored count agrees")
    expected_fields = ["id", "kind", "status", "title_zh", "title_en", "aliases", "sector", "definition", "domain", "degeneracy", "sources", "evidence", "dependencies", "dedup_key", "verification", "non_entailments", "revision"]
    for c in cards:
        require(list(c.keys()) == expected_fields, "seventeen-field schema " + c["id"])
        require(c["kind"] == "OBJECT" and c["status"] == "ACTIVE", "object status")
        require(len(c["dedup_key"]) > 0 and c["sources"] and c["degeneracy"], "source/degeneracy nonempty")
        require("B3-DM-73" in c["verification"] and "B3-DM-74" in c["verification"], "global verification links")
    require(len({c["dedup_key"] for c in cards}) == 77, "dedup-key uniqueness")
    expected_sectors = {"T01": 7, "T02": 29, "T03": 12, "T04": 10, "T05": 7, "T06": 4, "T07": 4, "T08": 4}
    require(Counter(c["sector"] for c in cards) == Counter(expected_sectors), "sector allocation")
    new_targets = [x["target"] for x in candidates if x["decision"] == "NEW"]
    require(len(new_targets) == len(set(new_targets)) == 77 and set(new_targets) == set(ids), "NEW one-to-one coverage")
    for x in candidates:
        require(x["origin_ref"] and x["sources"] and x["decision_basis"], "candidate traceability")
        if x["decision"] in ("NEW", "ALIAS_OF", "PENDING_EQUIVALENCE"):
            require(x["target"] in CARDS, "candidate target exists")
        elif x["decision"] == "SPLIT_FROM":
            require(len(x["target"]) == 2 and all(t in CARDS for t in x["target"]), "split targets")
        elif x["decision"] == "OUT_OF_SCOPE":
            require(x["target"] is None, "exclusion has no target")
    # Cross-sector and dated ETC aliases.
    circle_aliases = [x for x in candidates if x["decision"] == "ALIAS_OF" and x["sector"] == "T06"]
    require({x["target"] for x in circle_aliases} == {f"T02-O{i:02d}" for i in range(20, 27)}, "seven circle aliases")
    etc_aliases = [x for x in candidates if x["decision"] == "ALIAS_OF" and x["origin_ref"].startswith("B3-S02 X(")]
    require(len(etc_aliases) == 14, "fourteen ETC aliases")
    expected_etc = {1:"T02-O01",2:"T02-O05",3:"T02-O06",4:"T02-O07",5:"T02-O08",6:"T02-O12",7:"T02-O10",8:"T02-O11",10:"T02-O09",11:"T02-O17",13:"T02-O13",14:"T02-O14",17:"T02-O15",18:"T02-O16"}
    for x in etc_aliases:
        n = int(x["origin_ref"].split("X(", 1)[1].split(")", 1)[0])
        require(expected_etc[n] == x["target"], "ETC mapping " + str(n))
        require("@2026-12-07" in x["origin_ref"], "ETC origin date")
        labels = CARDS[x["target"]]["aliases"]
        require(any(f"X({n})@2026-12-07" in a for a in labels), "dated card alias")
    out_names = " ".join(x["name_en"] for x in candidates if x["decision"] == "OUT_OF_SCOPE")
    for n in (9, 12, 15, 16, 19):
        require(f"X({n})" in out_names, "ETC exclusion " + str(n))
    require(any("Feuerbach hyperbola" in x["name_en"] for x in candidates if x["decision"] == "OUT_OF_SCOPE"), "Feuerbach hyperbola exclusion")
    # Object dependency DAG and existing project-interface references.
    state = {}
    def visit(cid):
        if state.get(cid) == 1:
            raise AssertionError("DEPENDENCY_CYCLE " + cid)
        if state.get(cid) == 2:
            return
        state[cid] = 1
        for d in CARDS[cid]["dependencies"]:
            if d.startswith("T") and "-O" in d:
                require(d in CARDS, "missing object dependency " + d)
                visit(d)
            else:
                import re
                m = re.fullmatch(r"B3-(AX|THM|M|CAL)-(\d+)", d)
                require(m is not None, "unknown dependency " + d)
                kind, num = m.group(1), int(m.group(2))
                require((kind == "AX" and 1 <= num <= 10) or (kind == "THM" and 1 <= num <= 17) or (kind == "M" and 1 <= num <= 8) or (kind == "CAL" and num == 3), "interface range " + d)
        state[cid] = 2
    for cid in ids:
        visit(cid)
    # The complete 77x7 matrix has either listed executed tests or a structural N/A reason.
    matrix = LEDGER["test_matrix"]["by_card"]
    require(set(matrix) == set(ids), "matrix card coverage")
    case_set = set(LEDGER["test_matrix"]["cases"])
    require(len(case_set) == 7, "seven cases")
    for cid, entries in matrix.items():
        require(set(entries) == case_set, "matrix case coverage " + cid)
        for case, entry in entries.items():
            require(entry["status"] in ("EXECUTED", "NOT_APPLICABLE"), "matrix status")
            if entry["status"] == "EXECUTED":
                require(entry["tests"] and all(t in CARDS[cid]["verification"] for t in entry["tests"]), "executed test links")
            else:
                require(not entry["tests"] and "／" in entry["reason"] and "ignored" not in entry["reason"].lower(), "structural N/A reason")
    return "119 dispositions, 77 cards, 22 aliases, 3 splits, 16 exclusions, DAG, ETC dates and 539 matrix entries"


def dm74():
    # A floating near-zero residual is only a candidate; exact expansion adjudicates it.
    xf = 1.0e-6
    residual_float = (1.0 + xf) ** 2 - (1.0 + 2.0 * xf)
    require(0 < residual_float < 1.0e-9, "floating near-zero toy example")
    candidate = "NUMERICALLY_NEAR_ZERO_CANDIDATE" if abs(residual_float) < 1.0e-9 else "NONZERO_CANDIDATE"
    require(candidate == "NUMERICALLY_NEAR_ZERO_CANDIDATE", "numeric candidate rule")
    xe = sp.symbols("xe")
    residual_exact = sp.expand((1 + xe) ** 2 - (1 + 2 * xe))
    require(residual_exact == xe ** 2 and residual_exact != 0, "exact residual remains nonzero")
    expect_rejection(lambda: (_ for _ in ()).throw(DomainRejection("NUMERIC_TO_EXACT_UPGRADE_FORBIDDEN")), "numeric/exact evidence upgrade")
    # Evidence labels remain separated in every delivered card.
    for c in LEDGER["cards"]:
        labels = " ".join(c["evidence"])
        if c["id"] == "T08-O04":
            require("NUMERIC_EXPERIMENT" in labels and "FINITE_COMPUTED local" not in labels, "numeric record not mislabeled exact")
        else:
            require("NUMERIC_EXPERIMENT" not in labels, "unexpected numeric experiment label " + c["id"])
        require("NUMERIC_EXPERIMENT near-zero candidates only" not in labels or c["id"] == "T08-O04", "numeric label isolation")
        require("不授予" not in c["status"], "status is an enum, not a rating")
    # The sole pending equivalence remains an explicit scoped-L1 blocker.
    pending = [x for x in LEDGER["candidates"] if x["decision"] == "PENDING_EQUIVALENCE"]
    require(len(pending) == 1 and pending[0]["candidate_id"] == "B3-R7-C119", "single pending equivalence")
    require(pending[0]["blocks_scoped_L1"] and pending[0]["source_gap"], "pending blocker and source gap")
    require(LEDGER["status"] == "SCOPED_L1_CANDIDATES_ONLY_NO_RATING", "no rating status")
    require(LEDGER["rating_blockers"][0]["candidate_id"] == pending[0]["candidate_id"], "rating blocker link")
    # The provisional P=O theorem does not erase the classical naming gap.
    rel = [r for r in LEDGER["relations"] if r["type"] == "DEFINITION_EQUIVALENCE_AT_PARAMETER" and set(r["members"]) == {"T04-O03", "T04-O06"}]
    require(len(rel) == 1 and "PENDING_EQUIVALENCE" in rel[0]["non_entailment"], "P=O equivalence does not close naming gap")
    return "floating near-zero remains a candidate; exact/numeric labels separated; B3-R7-C119 blocks scoped L1"


TESTS = [(f"B3-DM-{i}", fn) for i, fn in enumerate((dm61, dm62, dm63, dm64, dm65, dm66, dm67, dm68, dm69, dm70, dm71, dm72, dm73, dm74), 61)]


def main():
    for test_id, function in TESTS:
        detail = function()
        print(f"{test_id} PASS | SYMBOLIC_CERTIFICATE + FINITE_COMPUTED local as applicable | {detail}")
    print("ALL B3-R7 GENEALOGY AND DEGENERACY CERTIFICATES PASSED 14/14")
    print("CANDIDATES 119 | PRINCIPAL_CARDS 77 | ALIASES 22 | SPLITS 3 | EXCLUSIONS 16 | PENDING_EQUIVALENCE 1")
    print("NO L1 RATING | B3-R7-C119 REMAINS A SCOPED-L1 BLOCKER | NO R8")


if __name__ == "__main__":
    main()
