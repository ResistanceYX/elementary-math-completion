#!/usr/bin/env python3
r"""B3 R6 method, failure-domain and evidence-separation certificates.

Scope: SYMBOLIC_CERTIFICATE for stated exact identities, FINITE_COMPUTED local
for independent finite constructions, and NUMERIC_EXPERIMENT for floating-point
candidates only. No numerical result is promoted to an exact theorem, and no
closure level is granted.
"""

from __future__ import annotations

import math
import sympy as sp


class DomainRejection(ValueError):
    """The input lies outside the expressly defined method domain."""


def require(condition: bool, message: str = "requirement failed") -> None:
    if not condition:
        raise AssertionError(message)


def zero(expression: sp.Expr) -> None:
    residual = sp.simplify(expression)
    if residual != 0:
        residual = sp.simplify(sp.expand(expression))
    if residual != 0:
        residual = sp.simplify(sp.factor(expression))
    require(residual == 0, f"nonzero symbolic residue: {expression}")


def expect_rejection(function, *arguments) -> None:
    try:
        function(*arguments)
    except DomainRejection:
        return
    raise AssertionError(f"expected DomainRejection from {function.__name__}")


def add(P, Q):
    return tuple(sp.simplify(P[i] + Q[i]) for i in range(2))


def sub(P, Q):
    return tuple(sp.simplify(P[i] - Q[i]) for i in range(2))


def scale(k, P):
    k = sp.sympify(k)
    return tuple(sp.simplify(k * P[i]) for i in range(2))


def midpoint(P, Q):
    return scale(sp.Rational(1, 2), add(P, Q))


def dot(P, Q):
    return sp.simplify(P[0] * Q[0] + P[1] * Q[1])


def cross2(P, Q):
    return sp.simplify(P[0] * Q[1] - P[1] * Q[0])


def dist2(P, Q):
    return sp.simplify(dot(sub(P, Q), sub(P, Q)))


def same_point(P, Q) -> None:
    for left, right in zip(P, Q):
        zero(left - right)


def normalize(triple):
    triple = tuple(sp.sympify(value) for value in triple)
    if all(sp.simplify(value) == 0 for value in triple):
        raise DomainRejection("the zero triple is not a projective point")
    total = sp.simplify(sum(triple))
    if total == 0:
        raise DomainRejection("normalization stops at a zero coordinate sum")
    return tuple(sp.simplify(value / total) for value in triple)


def same_projective(P, Q) -> None:
    require(not all(sp.simplify(value) == 0 for value in P), "left zero triple")
    require(not all(sp.simplify(value) == 0 for value in Q), "right zero triple")
    zero(P[0] * Q[1] - P[1] * Q[0])
    zero(P[0] * Q[2] - P[2] * Q[0])
    zero(P[1] * Q[2] - P[2] * Q[1])


def cross3(P, Q):
    return (sp.simplify(P[1] * Q[2] - P[2] * Q[1]),
            sp.simplify(P[2] * Q[0] - P[0] * Q[2]),
            sp.simplify(P[0] * Q[1] - P[1] * Q[0]))


def line_through(P, Q):
    result = cross3(P, Q)
    if all(sp.simplify(value) == 0 for value in result):
        raise DomainRejection("a connector requires distinct projective points")
    return result


def line_value(line, P):
    return sp.simplify(sum(line[i] * P[i] for i in range(3)))


def foot(P, U, V):
    direction = sub(V, U)
    denominator = sp.simplify(dot(direction, direction))
    if denominator == 0:
        raise DomainRejection("an orthogonal foot requires a defined sideline")
    parameter = sp.simplify(dot(sub(P, U), direction) / denominator)
    return add(U, scale(parameter, direction))


def circumcenter(A, B, C):
    ox, oy = sp.symbols("ox oy")
    O = (ox, oy)
    equations = [sp.expand(dist2(O, A) - dist2(O, B)),
                 sp.expand(dist2(O, A) - dist2(O, C))]
    solution = sp.solve(equations, (ox, oy), dict=True)
    require(len(solution) == 1, "a nondegenerate triangle has one circumcenter")
    return tuple(sp.simplify(solution[0][symbol]) for symbol in (ox, oy))


def orthocenter(A, B, C):
    hx, hy = sp.symbols("hx hy")
    H = (hx, hy)
    equations = [dot(sub(H, A), sub(C, B)), dot(sub(H, B), sub(A, C))]
    solution = sp.solve(equations, (hx, hy), dict=True)
    require(len(solution) == 1, "a nondegenerate triangle has one orthocenter")
    return tuple(sp.simplify(solution[0][symbol]) for symbol in (hx, hy))


def radical_axis_offset(d, radius1, radius2):
    d, radius1, radius2 = (sp.sympify(value) for value in (d, radius1, radius2))
    if d == 0:
        if sp.simplify(radius1**2 - radius2**2) == 0:
            raise DomainRejection("coincident circles have no unique radical axis")
        raise DomainRejection("distinct concentric circles have no equal-power points")
    return sp.simplify((d**2 + radius1**2 - radius2**2) / (2*d))


def homothety(center, ratio, point):
    ratio = sp.sympify(ratio)
    if ratio == 0:
        raise DomainRejection("ratio zero is a collapse, not an invertible homothety")
    return add(center, scale(ratio, sub(point, center)))


def inversion(point, radius_squared):
    radius_squared = sp.sympify(radius_squared)
    if radius_squared.is_number:
        if radius_squared.is_real is not True or radius_squared <= 0:
            raise DomainRejection("inversion requires a positive squared radius")
    elif radius_squared.is_positive is not True:
        raise DomainRejection("a symbolic squared radius needs a positive assumption")
    denominator = sp.simplify(dot(point, point))
    if denominator == 0:
        raise DomainRejection("the inversion center is outside the domain")
    return scale(radius_squared / denominator, point)


def isogonal_principal(P, a2, b2, c2):
    P = tuple(sp.sympify(value) for value in P)
    if sp.simplify(P[0] * P[1] * P[2]) == 0:
        raise DomainRejection("the principal isogonal domain requires xyz nonzero")
    return (sp.expand(a2*P[1]*P[2]), sp.expand(b2*P[2]*P[0]),
            sp.expand(c2*P[0]*P[1]))


def circumconic_form(coefficients):
    coefficients = tuple(sp.sympify(value) for value in coefficients)
    if all(sp.simplify(value) == 0 for value in coefficients):
        raise DomainRejection("the zero coefficient triple is not a circumconic")
    return coefficients


def exact_ratio(numerator, denominator) -> sp.Expr:
    numerator, denominator = sp.sympify(numerator), sp.sympify(denominator)
    if isinstance(numerator, sp.Float) or isinstance(denominator, sp.Float):
        raise DomainRejection("floating inputs are outside the exact certificate domain")
    if denominator == 0:
        raise DomainRejection("zero denominator")
    return sp.simplify(numerator / denominator)


# B3-DM-53: synthetic power projection, radical-axis formula and failures.
def check_53_synthetic_radical_axis():
    d, r1, r2, height = sp.symbols("d r1 r2 h", nonzero=True)
    t = radical_axis_offset(d, r1, r2)
    power_difference = sp.expand((height**2+t**2-r1**2)
                                 - (height**2+(d-t)**2-r2**2))
    zero(power_difference)
    require(radical_axis_offset(6, 2, 4) == 2, "tangent-circle example")
    require(radical_axis_offset(4, 3, 2) == sp.Rational(21, 8), "exercise example")
    y = sp.symbols("y")
    P = (2, y)
    zero(dist2(P, (0, 0))-4 - (dist2(P, (6, 0))-16))
    expect_rejection(radical_axis_offset, 0, 2, 4)
    expect_rejection(radical_axis_offset, 0, 3, 3)


# B3-DM-54: homogeneous traces, concurrency and normalization gates.
def check_54_homogeneous_coordinate_workflow():
    A, B, C = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    P = (6, 4, 3)
    X, Y, Z = (0, 4, 3), (2, 0, 1), (3, 2, 0)
    same_projective(X, (0, P[1], P[2]))
    same_projective(Y, (P[0], 0, P[2]))
    same_projective(Z, (P[0], P[1], 0))
    lines = (line_through(A, X), line_through(B, Y), line_through(C, Z))
    for line in lines:
        zero(line_value(line, P))
    zero(sp.Matrix(lines).det())
    require(normalize((6, 4, 3)) == (sp.Rational(6, 13), sp.Rational(4, 13), sp.Rational(3, 13)))
    require(normalize((0, 1, 2)) == (0, sp.Rational(1, 3), sp.Rational(2, 3)))
    expect_rejection(normalize, (0, 0, 0))
    expect_rejection(normalize, (1, -1, 0))
    same_projective((0, 2, 4), (0, 1, 2))
    try:
        same_projective((1, 1, 0), Z)
    except AssertionError:
        pass
    else:
        raise AssertionError("an inconsistent trace was incorrectly accepted")


# B3-DM-55: vector OH identity and finite-arithmetic complex pairs.
def check_55_vector_and_complex_arithmetic():
    R2, u, v, w = sp.symbols("R2 u v w")
    oh2 = 3*R2 + 2*(u+v+w)
    side_sum = 6*R2 - 2*(u+v+w)
    zero(oh2 - (9*R2-side_sum))
    require(sp.simplify(9*sp.Rational(25, 4)-50) == sp.Rational(25, 4))
    require(sp.simplify(9*sp.Symbol("R2")-3*(3*sp.Symbol("R2"))) == 0)

    def cmul(left, right):
        x, y, uu, vv = left[0], left[1], right[0], right[1]
        return (sp.expand(x*uu-y*vv), sp.expand(x*vv+y*uu))

    def cnorm2(z):
        return sp.expand(z[0]**2+z[1]**2)

    x, y, uu, vv = sp.symbols("x y u v")
    z, unit = (x, y), (uu, vv)
    zero(cnorm2(cmul(z, unit))-cnorm2(z)*cnorm2(unit))
    require(cmul((1, 1), (1, 1)) == (0, 2), "pair multiplication is not componentwise")
    expect_rejection(exact_ratio, 1, 0)


# B3-DM-56: homothety, inversion involution, distance law and fixed circle.
def check_56_transformation_domains():
    ox, oy, gx, gy = sp.symbols("ox oy gx gy")
    O, G = (ox, oy), (gx, gy)
    H = add(O, scale(3, sub(G, O)))
    N_from_homothety = homothety(G, -sp.Rational(1, 2), O)
    same_point(N_from_homothety, midpoint(O, H))
    expect_rejection(homothety, G, 0, O)

    x1, x2, y1, y2 = sp.symbols("x1 x2 y1 y2", nonzero=True)
    K = sp.symbols("K", positive=True)
    X, Y = (x1, x2), (y1, y2)
    Xi, Yi = inversion(X, K), inversion(Y, K)
    same_point(inversion(Xi, K), X)
    numerator = sp.simplify(dist2(Xi, Yi)*dist2(X, (0, 0))*dist2(Y, (0, 0)))
    zero(numerator-K**2*dist2(X, Y))
    require(inversion((2, 0), 9) == (sp.Rational(9, 2), 0))
    require(inversion((0, 1), 9) == (0, 9))
    require(dist2(inversion((2, 0), 9), inversion((0, 1), 9)) == sp.Rational(405, 4))
    fixed = (sp.sqrt(K), 0)
    same_point(inversion(fixed, K), fixed)
    expect_rejection(inversion, (0, 0), 9)
    expect_rejection(inversion, (1, 0), 0)
    expect_rejection(inversion, (1, 0), -9)


# B3-DM-57: finite construction outputs and a two-way midpoint locus.
def check_57_construction_and_locus():
    triangles = [
        ((0, 0), (4, 0), (1, 3)),
        ((0, 0), (4, 0), (0, 3)),
        ((0, sp.sqrt(3)), (-1, 0), (1, 0)),
    ]
    for A, B, C in triangles:
        O, H = circumcenter(A, B, C), orthocenter(A, B, C)
        N, D = midpoint(O, H), midpoint(B, C)
        same_point(N, midpoint(O, H))
        require(sp.simplify(4*dist2(N, D)-dist2(O, A)) == 0,
                "nine-point radius is half the circumradius")
    O, H = circumcenter(*triangles[1]), orthocenter(*triangles[1])
    N, D = midpoint(O, H), midpoint(triangles[1][1], triangles[1][2])
    require(O == (2, sp.Rational(3, 2)) and H == (0, 0))
    require(N == (1, sp.Rational(3, 4)) and D == (2, sp.Rational(3, 2)))
    require(dist2(N, D) == sp.Rational(25, 16))

    h1, h2, p1, p2, R2 = sp.symbols("h1 h2 p1 p2 R2")
    Hv, Pv = (h1, h2), (p1, p2)
    Nv = scale(sp.Rational(1, 2), Hv)
    Xv = midpoint(Hv, Pv)
    zero(4*dist2(Xv, Nv)-dot(Pv, Pv))
    P_back = sub(scale(2, Xv), Hv)
    same_point(P_back, Pv)


# B3-DM-58: bounded circumconic transforms and split/zero-form failures.
def check_58_conic_interfaces():
    x, y, z, a2, b2, c2 = sp.symbols("x y z a2 b2 c2", nonzero=True)
    alpha, beta, gamma = sp.symbols("alpha beta gamma")
    P = (x, y, z)
    Q = (a2*y*z, b2*z*x, c2*x*y)
    p, q, r = a2*alpha, b2*beta, c2*gamma
    conic_value = sp.expand(p*Q[1]*Q[2]+q*Q[2]*Q[0]+r*Q[0]*Q[1])
    common = a2*b2*c2*x*y*z
    zero(conic_value-common*(alpha*x+beta*y+gamma*z))
    isotomic = (y*z, z*x, x*y)
    steiner_value = sp.expand(isotomic[0]*isotomic[1]+isotomic[1]*isotomic[2]
                              +isotomic[2]*isotomic[0])
    zero(steiner_value-x*y*z*(x+y+z))
    zero(sum(isotomic)-(x*y+y*z+z*x))
    expect_rejection(circumconic_form, (0, 0, 0))
    b2s, a2s = sp.symbols("b2s a2s", nonzero=True)
    pp, qq, rr = 0, b2s-a2s, a2s-b2s
    split_value = sp.expand(pp*y*z+qq*z*x+rr*x*y)
    zero(split_value-qq*x*(z-y))


# B3-DM-59: exact isogonal certificate, zero residue and rejected shortcuts.
def check_59_exact_symbolic_audit():
    x, y, z, a2, b2, c2 = sp.symbols("x y z a2 b2 c2", nonzero=True)
    P = (x, y, z)
    first = isogonal_principal(P, a2, b2, c2)
    second = isogonal_principal(first, a2, b2, c2)
    common = sp.expand(a2*b2*c2*x*y*z)
    same_projective(second, tuple(common*value for value in P))
    require(exact_ratio(1, 2) == sp.Rational(1, 2))
    expect_rejection(exact_ratio, 0.0, 2)
    expect_rejection(normalize, (1, -1, 0))
    expect_rejection(isogonal_principal, (0, 1, 1), a2, b2, c2)
    try:
        zero(x+1-x)
    except AssertionError:
        pass
    else:
        raise AssertionError("a nonzero residual was incorrectly certified")


# B3-DM-60: numerical candidates followed by independent exact adjudication.
def check_60_numeric_experiment_and_exact_separation():
    def foot_float(P, U, V):
        direction = (V[0]-U[0], V[1]-U[1])
        denominator = direction[0]**2+direction[1]**2
        parameter = ((P[0]-U[0])*direction[0]+(P[1]-U[1])*direction[1])/denominator
        return (U[0]+parameter*direction[0], U[1]+parameter*direction[1])

    def pedal_residual_float(P):
        A, B, C = (0.0, 0.0), (4.0, 0.0), (0.0, 3.0)
        D, E, F = foot_float(P, B, C), foot_float(P, C, A), foot_float(P, A, B)
        return (E[0]-D[0])*(F[1]-D[1])-(E[1]-D[1])*(F[0]-D[0])

    t0 = math.atan2(3, 4)
    samples = [j/20 for j in range(17)]+[t0]
    residuals = [pedal_residual_float((2+2.5*math.cos(t), 1.5+2.5*math.sin(t)))
                 for t in samples]
    tolerance = 1e-9
    candidates = [index for index, residual in enumerate(residuals)
                  if abs(residual) < tolerance]
    require(len(samples)-1 in candidates, "the numerical candidate was not detected")
    require(abs(residuals[-1]) < 1e-12, "unexpected floating residual at the circle point")

    epsilon = sp.symbols("epsilon")
    P = (4+epsilon, 3)
    A, B, C = (0, 0), (4, 0), (0, 3)
    D, E, F = foot(P, B, C), foot(P, C, A), foot(P, A, B)
    residual = sp.factor(cross2(sub(E, D), sub(F, D)))
    zero(residual+sp.Rational(12, 25)*epsilon*(epsilon+4))
    zero(dist2((4, 3), (2, sp.Rational(3, 2)))-sp.Rational(25, 4))
    require(sp.simplify(residual.subs(epsilon, 0)) == 0)
    exact_epsilon = sp.Rational(1, 10**12)
    require(sp.simplify(residual.subs(epsilon, exact_epsilon)) != 0,
            "an exact nonzero residual was rounded away")
    require(abs(pedal_residual_float((4+1e-12, 3.0))) < tolerance,
            "the off-circle point should demonstrate a tolerance-only near miss")
    print(f"NUMERIC_EXPERIMENT B3-DM-60: circle candidate residual={residuals[-1]:.3e}; "
          "candidate status only, followed by exact adjudication")


CHECKS = (
    ("B3-DM-53", check_53_synthetic_radical_axis),
    ("B3-DM-54", check_54_homogeneous_coordinate_workflow),
    ("B3-DM-55", check_55_vector_and_complex_arithmetic),
    ("B3-DM-56", check_56_transformation_domains),
    ("B3-DM-57", check_57_construction_and_locus),
    ("B3-DM-58", check_58_conic_interfaces),
    ("B3-DM-59", check_59_exact_symbolic_audit),
    ("B3-DM-60", check_60_numeric_experiment_and_exact_separation),
)


def main() -> None:
    for identifier, check in CHECKS:
        check()
        print(f"PASS {identifier}")
    print("ALL B3-R6 METHOD AND FAILURE CHECKS PASSED (8/8)")
    print("SCOPE: exact certificates, local finite computations and numerical candidates only; no closure rating")


if __name__ == "__main__":
    main()
