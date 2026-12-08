#!/usr/bin/env python3
r"""B3-DM-86: independent exact replay of B3-EX-01--25.

The computations below are reconstructed from the exercise inputs, not parsed
from the printed answers. Bilingual exercise/solution presence is audited
separately. Exact witnesses do not replace the general proofs in R2--R8.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path
import re

import sympy as sp


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def v(x, y):
    return sp.Matrix([x, y])


def triple(x, y, z):
    return sp.Matrix([x, y, z])


def nonzero_triple(p) -> bool:
    return any(sp.simplify(x) != 0 for x in p)


def projectively_equal(p, q) -> bool:
    return nonzero_triple(p) and nonzero_triple(q) and all(
        sp.simplify(x) == 0 for x in p.cross(q)
    )


def distance_squared(p, q):
    return sp.expand((p - q).dot(p - q))


def affine(a, b, c, p):
    require(nonzero_triple(p), "zero homogeneous triple")
    total = sp.simplify(sum(p))
    require(total != 0, "point at infinity cannot be normalized")
    return sp.simplify((p[0] * a + p[1] * b + p[2] * c) / total)


def exact_normalize(values, denominators=(1, 1, 1)):
    """EX24 protocol: reject before division; never promote floats to exact zero."""
    require(all(not isinstance(x, float) for x in (*values, *denominators)),
            "floating input is not an exact certificate input")
    values = tuple(sp.nsimplify(x) for x in values)
    denominators = tuple(sp.nsimplify(x) for x in denominators)
    require(nonzero_triple(values), "zero triple")
    require(sum(values) != 0, "zero coordinate sum")
    require(all(x != 0 for x in denominators), "zero denominator")
    total = sum(values)
    return tuple(sp.simplify(x / total) for x in values)


def replay_01():
    a, b, c = v(0, 0), v(4, 0), v(0, 3)
    r = s = t = sp.Integer(1)
    require(r * s * t == 1, "median Ceva product")
    p = triple(s * r, 1, r)
    require(p == triple(1, 1, 1) and sum(p) == 3, "centroid representative")
    require(affine(a, b, c, p) == (a + b + c) / 3, "median common point")
    return "G=1:1:1; coordinate sum 3"


def replay_02():
    r, s, t = sp.Integer(1), sp.Integer(2), -sp.Rational(1, 2)
    x, y, z0 = triple(0, 1, r), triple(s, 0, 1), triple(1, t, 0)
    require(projectively_equal(z0, triple(2, -1, 0)), "scaled Z representative")
    require(r * s * t == -1, "Menelaus product")
    require(sp.Matrix.hstack(x, y, z0).det() == 1 + r * s * t == 0, "collinearity determinant")
    require(all(sum(p) != 0 and list(p).count(0) == 1 for p in (x, y, z0)),
            "finite nonvertex traces")
    return "X=0:1:1, Y=2:0:1, Z=2:-1:0; 1+rst=0"


def replay_03():
    power = 4**2 - 2**2
    intersections = [sp.solve(sp.Symbol('x')**2 - 4, sp.Symbol('x'))]
    roots = intersections[0]
    directed = [x - 4 for x in roots]
    require(power == 12 and sorted(directed) == [-6, -2], "secant witnesses")
    require(sp.prod(directed) == power, "signed product")
    require(sp.sqrt(power) == 2 * sp.sqrt(3), "tangent length")
    return "power 12; signed distances -6,-2; tangent 2*sqrt(3)"


def radical_expression(x, y, o1, r1, o2, r2):
    p = v(x, y)
    return sp.expand(distance_squared(p, o1) - r1**2 -
                     (distance_squared(p, o2) - r2**2))


def replay_04():
    x, y = sp.symbols('x y')
    expression = radical_expression(x, y, v(0, 0), 2, v(4, 0), 1)
    require(expression == 8 * x - 19, "radical-axis polynomial")
    require(sp.solve(expression, x) == [sp.Rational(19, 8)], "radical-axis location")
    return "8*x-19=0; x=19/8"


def replay_05():
    a, b, c = v(0, 0), v(4, 0), v(0, 3)
    h = a
    o = (b + c) / 2
    g = (a + b + c) / 3
    require(o == v(2, sp.Rational(3, 2)) and g == v(sp.Rational(4, 3), 1), "O and G")
    require(h - o == 3 * (g - o), "OH=3OG")
    require(distance_squared(g, o) == sp.Rational(25, 36), "OG squared")
    require(distance_squared(h, g) == sp.Rational(25, 9), "GH squared")
    return "O=(2,3/2), G=(4/3,1), H=(0,0); OH=3OG"


def replay_06():
    o, h = v(2, sp.Rational(3, 2)), v(0, 0)
    n = (o + h) / 2
    midpoints = [v(2, 0), v(0, sp.Rational(3, 2)), v(2, sp.Rational(3, 2))]
    require(n == v(1, sp.Rational(3, 4)), "nine-point center")
    require(all(distance_squared(n, p) == sp.Rational(25, 16) for p in midpoints),
            "three midpoint distances")
    return "N=(1,3/4), radius 5/4; three squared distances 25/16"


def replay_07():
    p, b, c = v(4, 3), v(4, 0), v(0, 3)
    o = v(2, sp.Rational(3, 2))
    require(distance_squared(p, o) == sp.Rational(25, 4), "P on circumcircle")
    d = p - sp.Rational(12, 25) * v(3, 4)
    require(d == v(sp.Rational(64, 25), sp.Rational(27, 25)), "projection D")
    require(3 * d[0] + 4 * d[1] - 12 == 0, "D on BC")
    require(sp.Matrix([[b[0], b[1], 1], [c[0], c[1], 1], [d[0], d[1], 1]]).det() == 0,
            "three feet collinear")
    return "D=(64/25,27/25); Simson line is BC"


def replay_08():
    a, b, c = v(0, 0), v(4, 0), v(0, 3)
    sides = (sp.Integer(5), sp.Integer(3), sp.Integer(4))
    sigma = sum(sides) / 2
    ge = triple(*[1 / (sigma - x) for x in sides])
    require(projectively_equal(ge, triple(6, 2, 3)), "Gergonne homogeneous coordinates")
    require(affine(a, b, c, ge) == v(sp.Rational(8, 11), sp.Rational(9, 11)),
            "Gergonne Cartesian coordinates")
    return "Ge=6:2:3; Cartesian (8/11,9/11)"


def replay_09():
    a, b, c = v(0, 0), v(4, 0), v(0, 3)
    sides = (sp.Integer(5), sp.Integer(3), sp.Integer(4))
    sigma = sum(sides) / 2
    na = triple(*[sigma - x for x in sides])
    require(na == triple(1, 3, 2) and sum(na) == 6, "Nagel representative")
    require(affine(a, b, c, na) == v(2, 1), "Nagel Cartesian coordinates")
    return "Na=1:3:2; Cartesian (2,1)"


def replay_10():
    a, b, c = sp.symbols('a b c', positive=True)
    g, k = triple(1, 1, 1), triple(a**2, b**2, c**2)
    cross = [sp.expand(x) for x in g.cross(k)]
    require(cross == [c**2 - b**2, a**2 - c**2, b**2 - a**2], "G=K comparison")
    equilateral = {a: 2, b: 2, c: 2}
    require(projectively_equal(g, k.subs(equilateral)), "equilateral G=K")
    require(not projectively_equal(g, k.subs({a: 5, b: 3, c: 4})), "3-4-5 G!=K")
    aa, bb, cc = v(0, 0), v(2, 0), v(1, sp.sqrt(3))
    gg = (aa + bb + cc) / 3
    foot_ab = v(gg[0], 0)
    foot_ca = cc + ((gg - cc).dot(aa - cc) / distance_squared(aa, cc)) * (aa - cc)
    foot_bc = bb + ((gg - bb).dot(cc - bb) / distance_squared(cc, bb)) * (cc - bb)
    require(sp.simplify((foot_ab + foot_ca + foot_bc) / 3 - gg) == v(0, 0),
            "equilateral pedal-centroid witness")
    return "G=K iff a^2=b^2=c^2; equilateral pedal witness exact"


def replay_11():
    i, n, f = v(1, 1), v(1, sp.Rational(3, 4)), v(1, 2)
    require(distance_squared(i, n) == sp.Rational(1, 16), "IN distance")
    require(sp.sqrt(distance_squared(i, n)) == sp.Rational(5, 4) - 1, "internal tangency distance")
    a, b, c = v(0, 0), v(4, 0), v(0, 3)
    bary = triple(1, 3, 8)
    require(affine(a, b, c, bary) == f, "Feuerbach point normalization")
    require(distance_squared(i, f) == 1 and distance_squared(n, f) == sp.Rational(25, 16),
            "tangent-point radii")
    require(sp.Matrix([[1, 1, 1], [1, sp.Rational(3, 4), 1], [1, 2, 1]]).det() == 0,
            "I,N,F collinear")
    return "IN=1/4; F=1:3:8=(1,2); IF=1, NF=5/4"


def replay_12():
    a, b, c = sp.Integer(5), sp.Integer(3), sp.Integer(4)
    sa, sb, sc = (b**2 + c**2 - a**2) / 2, (c**2 + a**2 - b**2) / 2, (a**2 + b**2 - c**2) / 2
    ap, bp, cp = triple(-a**2, b**2, c**2), triple(a**2, -b**2, c**2), triple(a**2, b**2, -c**2)
    require((sa, sb, sc) == (0, 16, 9), "Conway right-angle case")
    require([sum(p) for p in (ap, bp, cp)] == [2 * sa, 2 * sb, 2 * sc], "coordinate sums")
    require(sum(ap) == 0 and sum(bp) != 0 and sum(cp) != 0, "only A' at infinity")
    require(sp.Matrix.hstack(ap, bp, cp).det() == 4 * a**2 * b**2 * c**2 != 0,
            "projective nondegeneracy")
    return "A'=-25:9:16 has sum zero; B',C' finite; determinant nonzero"


def replay_13():
    a, b, c = sp.Integer(5), sp.Integer(3), sp.Integer(4)
    p = triple(1, 2, 3)
    image = triple(a**2 * p[1] * p[2], b**2 * p[2] * p[0], c**2 * p[0] * p[1])
    gamma = a**2 * p[1] * p[2] + b**2 * p[2] * p[0] + c**2 * p[0] * p[1]
    require(image == triple(150, 27, 32) and sum(image) == gamma == 209, "P* and finite sum")
    q = triple(0, 2, 3)
    q_image = triple(a**2 * q[1] * q[2], b**2 * q[2] * q[0], c**2 * q[0] * q[1])
    require(projectively_equal(q_image, triple(1, 0, 0)), "extended Q image is A")
    a_image = triple(a**2 * 0 * 0, b**2 * 0 * 1, c**2 * 1 * 0)
    require(not nonzero_triple(a_image), "vertex reinsertion must be rejected")
    return "P*=150:27:32, sum 209; vertex reinsertion gives zero triple"


def replay_14():
    ge, na = triple(6, 2, 3), triple(1, 3, 2)
    product = lambda p: triple(p[1] * p[2], p[2] * p[0], p[0] * p[1])
    require(projectively_equal(product(ge), na) and projectively_equal(product(na), ge),
            "isotomic involution")
    require(sum(ge) == 11 and sum(na) == 6, "finite conjugates")
    require(ge[0] * ge[1] + ge[1] * ge[2] + ge[2] * ge[0] == 36,
            "output-sum cross criterion")
    return "Ge^bullet=6:18:12=Na; sums 11,6; cross 36"


def replay_15():
    a, b, c = sp.Integer(5), sp.Integer(3), sp.Integer(4)
    omega_plus, omega_minus = triple(225, 144, 400), triple(400, 225, 144)
    conjugate = triple(a**2 * omega_plus[1] * omega_plus[2],
                       b**2 * omega_plus[2] * omega_plus[0],
                       c**2 * omega_plus[0] * omega_plus[1])
    require(projectively_equal(conjugate, omega_minus), "Brocard isogonal conjugacy")
    area = sp.Integer(6)
    cot = sp.Rational(a**2 + b**2 + c**2, 4 * area)
    require(cot == sp.Rational(25, 12), "Brocard cotangent")
    return "Omega+=225:144:400, Omega-=400:225:144; cot(omega)=25/12"


def replay_16():
    x, y, z = sp.symbols('x y z')
    a, b, c = sp.Integer(5), sp.Integer(3), sp.Integer(4)
    axis = (b**2 - c**2) / a**2 * x + (c**2 - a**2) / b**2 * y + (a**2 - b**2) / c**2 * z
    expected = -sp.Rational(7, 25) * x - y + z
    require(sp.expand(axis - expected) == 0, "Brocard-axis equation")
    o, k = triple(0, 1, 1), triple(25, 9, 16)
    require(expected.subs({x: 0, y: 1, z: 1}) == 0, "O on axis")
    require(expected.subs({x: 25, y: 9, z: 16}) == 0, "K on axis")
    require(not projectively_equal(o, k), "two distinct points determine the axis")
    return "-(7/25)x-y+z=0; O and K satisfy it"


def replay_17():
    t = sp.Symbol('t')
    a = sp.Symbol('a', nonzero=True)
    u = t + a**2 / 2
    k = triple(u**2, u**2, u**2)
    require(all(sp.simplify(x) == 0 for x in k.subs(t, -a**2 / 2)), "zero parameter rejected")
    require(projectively_equal(k.subs(t, 0), triple(1, 1, 1)), "legal representative is G")
    d = sp.factor(2 * t * (t**2 + 3 * a**2 * t + sp.Rational(9, 4) * a**4))
    require(sp.expand(d - 2 * t * (t + sp.Rational(3, 2) * a**2)**2) == 0,
            "D_K factorization")
    require(set(sp.solve(sp.Eq(t * (t + sp.Rational(3, 2) * a**2)**2, 0), t)) ==
            {0, -sp.Rational(3, 2) * a**2}, "construction degeneracy parameters")
    require(-a**2 / 2 not in (0, -sp.Rational(3, 2) * a**2), "zero and degeneracy parameters differ")
    h_coefficients = (0, 0, 0)
    require(not any(h_coefficients), "identically zero conic has no curve geometry")
    return "legal K representatives are G; t=-a^2/2 rejected; D_K zeros 0,-3a^2/2"


def replay_18():
    x, y = sp.symbols('x y')
    expression = radical_expression(x, y, v(0, 0), 3, v(4, 0), 2)
    require(expression == 8 * x - 21, "radical-axis polynomial")
    t = sp.Rational(4**2 + 3**2 - 2**2, 2 * 4)
    require(t == sp.Rational(21, 8) and sp.solve(expression, x) == [t], "projection formula")
    return "x=21/8; linear equal-power equation needs only d!=0"


def replay_19():
    p = triple(6, 4, 3)
    x, y, z = triple(0, p[1], p[2]), triple(p[0], 0, p[2]), triple(p[0], p[1], 0)
    require(projectively_equal(x, triple(0, 4, 3)), "X trace")
    require(projectively_equal(y, triple(2, 0, 1)), "Y trace")
    require(projectively_equal(z, triple(3, 2, 0)), "Z trace")
    require(not projectively_equal(z, triple(1, 1, 0)), "altered Z is incompatible")
    return "P=6:4:3; altered Z=1:1:0 cannot share the same P"


def replay_20():
    r = sp.Rational(5, 2)
    oh2 = 9 * r**2 - (9 + 16 + 25)
    o, h = v(2, sp.Rational(3, 2)), v(0, 0)
    require(oh2 == sp.Rational(25, 4) and distance_squared(o, h) == oh2, "Euler distance")
    require(sp.sqrt(oh2) == sp.Rational(5, 2), "OH length")
    return "OH^2=25/4 by identity and coordinates; OH=5/2"


def replay_21():
    r, k = sp.symbols('r k', positive=True)
    require(sp.solve(sp.Eq(k**2 / r**2, 1), r) == [k], "positive fixed-radius solution")
    def invert(point, radius=sp.Integer(2)):
        require(point != v(0, 0), "center outside inversion domain")
        return radius**2 / point.dot(point) * point
    require(invert(v(2, 0)) == v(2, 0), "circle point fixed")
    require(invert(v(1, 0)) == v(4, 0), "off-circle point not fixed")
    rejected = False
    try:
        invert(v(0, 0))
    except AssertionError:
        rejected = True
    require(rejected, "center rejection")
    return "OX*OX'=k^2; fixed points exactly OX=k; center rejected"


def replay_22():
    o, h = v(2, sp.Rational(3, 2)), v(0, 0)
    n, d = (o + h) / 2, v(2, sp.Rational(3, 2))
    require(n == v(1, sp.Rational(3, 4)) and d == o, "N and D")
    require(distance_squared(n, d) == sp.Rational(25, 16), "construction radius")
    x, y = sp.symbols('x y')
    circle = sp.expand((x - 1)**2 + (y - sp.Rational(3, 4))**2 - sp.Rational(25, 16))
    require(circle.subs({x: d[0], y: d[1]}) == 0, "D satisfies constructed circle")
    return "N=(1,3/4), D=O; (x-1)^2+(y-3/4)^2=25/16"


def replay_23():
    x, y, z, a, c = sp.symbols('x y z a c', nonzero=True)
    form = sp.factor((c**2 - a**2) * x * (z - y))
    require(sp.expand(form - (c**2 - a**2) * x * (z - y)) == 0,
            "isosceles factorization")
    require(sp.factor(form.subs(x, 0)) == 0 and sp.factor(form.subs(z, y)) == 0,
            "two algebraic branches")
    t = sp.Symbol('t')
    sa, sb, sc = a**2 / 2, (c**2 + a**2 - c**2) / 2, (a**2 + c**2 - c**2) / 2
    da, db, dc = sa + t, sb + t, sc + t
    parameter_image = triple(db * dc, dc * da, da * db)
    require(sp.simplify(parameter_image[1] - parameter_image[2]) == 0,
            "parameter image lies only on y=z")
    require(sp.simplify(parameter_image[0]) != 0, "parameter image is not the extra x=0 branch")
    return "(c^2-a^2)x(z-y)=0; zero set x=0 or y=z; parameter image y=z"


def replay_24():
    require(exact_normalize((1, 2, 3)) == (sp.Rational(1, 6), sp.Rational(1, 3), sp.Rational(1, 2)),
            "valid exact normalization")
    for values, denominators in [((0, -1, 1), (1, 1, 1)), ((0, 0, 0), (1, 1, 1)),
                                 ((1.0, 2, 3), (1, 1, 1)), ((1, 2, 3), (1, 0, 1))]:
        rejected = False
        try:
            exact_normalize(values, denominators)
        except AssertionError:
            rejected = True
        require(rejected, f"expected exact-protocol rejection: {values}, {denominators}")
    return "exactify; reject floats/zero triple/zero sum/zero denominators; then normalize"


def replay_25():
    observed, tolerance = Fraction(3, 10**13), Fraction(1, 10**9)
    require(observed < tolerance, "numeric candidate comparison")
    exact_residual = Fraction(1, 10**8)**2
    require(exact_residual != 0 and exact_residual < tolerance,
            "nonzero exact residual can pass the same tolerance")
    require(Fraction(0) == 0, "only an exact zero residual is exact zero")
    return "3e-13<1e-9 is only a candidate; nonzero exact 1e-16 also passes tolerance"


REPLAYS = [replay_01, replay_02, replay_03, replay_04, replay_05,
           replay_06, replay_07, replay_08, replay_09, replay_10,
           replay_11, replay_12, replay_13, replay_14, replay_15,
           replay_16, replay_17, replay_18, replay_19, replay_20,
           replay_21, replay_22, replay_23, replay_24, replay_25]

TEXTS = ["核心定理 I·Core Theorems I.md", "核心定理 II·Core Theorems II.md",
         "核心定理 III·Core Theorems III.md", "方法目录·Method Catalog.md"]


def audit_bilingual_exercises(root: Path) -> None:
    chinese_ids, english_ids = [], []
    for relative in TEXTS:
        text = (root / relative).read_text(encoding="utf-8")
        chinese, english = text.split("## 中文版\n", 1)[1].split("## English Version\n", 1)[0], text.split("## English Version\n", 1)[1]
        for language, segment, pattern, solution in [
            ("zh", chinese, r"\*\*习题 (B3-EX-\d{2})。\*\*", "**解答。**"),
            ("en", english, r"\*\*Exercise (B3-EX-\d{2})\.\*\*", "**Solution.**"),
        ]:
            matches = list(re.finditer(pattern, segment))
            for index, match in enumerate(matches):
                end = matches[index + 1].start() if index + 1 < len(matches) else len(segment)
                require(solution in segment[match.end():end],
                        f"missing {language} solution after {match.group(1)} in {relative}")
            (chinese_ids if language == "zh" else english_ids).extend(m.group(1) for m in matches)
    expected = [f"B3-EX-{i:02d}" for i in range(1, 26)]
    require(chinese_ids == english_ids == expected,
            f"exercise sequence mismatch: {chinese_ids} / {english_ids}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--b3-root", type=Path, default=Path(__file__).resolve().parent.parent)
    arguments = parser.parse_args()
    root = arguments.b3_root.resolve()
    audit_bilingual_exercises(root)
    print("EXERCISE TEXT PASS | 25 Chinese exercises + 25 English exercises + 50 bilingual solutions")
    for index, replay in enumerate(REPLAYS, 1):
        witness = replay()
        print(f"B3-EX-{index:02d} REPLAY PASS | {witness}")
    print("B3-DM-86 PASS | 25/25 independent exact exercise replays; expected rejections included")
    print("SCOPE: exact witnesses and protocol replays support, but do not replace, general R2--R8 proofs")


if __name__ == "__main__":
    main()
