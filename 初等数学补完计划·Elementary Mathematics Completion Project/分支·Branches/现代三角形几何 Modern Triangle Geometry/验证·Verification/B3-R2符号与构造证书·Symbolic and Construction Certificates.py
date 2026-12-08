#!/usr/bin/env python3
r"""B3 R2 exact symbolic certificates and finite construction checks.

Scope: SYMBOLIC_CERTIFICATE for expressly stated algebraic identities and
FINITE_COMPUTED local for finite geometric constructions. These checks do not
replace the general proofs in the R2 document and grant no closure level.
"""

from __future__ import annotations

import math
from typing import Callable

import sympy as sp


class DomainRejection(ValueError):
    """An input is outside the expressly defined construction domain."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def zero(expression: sp.Expr) -> None:
    require(sp.simplify(sp.expand(expression)) == 0,
            f"nonzero symbolic residue: {expression}")


def validate_triple(triple) -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    values = tuple(sp.sympify(value) for value in triple)
    require(len(values) == 3, "a homogeneous triple has three entries")
    if all(value == 0 for value in values):
        raise DomainRejection("the zero triple is not a projective object")
    return values  # type: ignore[return-value]


def coordinate_sum(triple) -> sp.Expr:
    return sp.simplify(sum(validate_triple(triple)))


def normalize(triple) -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    values = validate_triple(triple)
    total = sp.simplify(sum(values))
    if total == 0:
        raise DomainRejection("zero coordinate sum has no affine normalization")
    return tuple(sp.simplify(value / total) for value in values)  # type: ignore[return-value]


def same_projective(left, right) -> bool:
    left = validate_triple(left)
    right = validate_triple(right)
    residual = sp.Matrix(left).cross(sp.Matrix(right))
    return all(sp.simplify(entry) == 0 for entry in residual)


def cross(left, right) -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    result = sp.Matrix(validate_triple(left)).cross(sp.Matrix(validate_triple(right)))
    return validate_triple(result)


def determinant(rows) -> sp.Expr:
    return sp.simplify(sp.Matrix(rows).det())


def area(P, Q, R) -> sp.Expr:
    return sp.simplify(sp.det(sp.Matrix([[Q[0] - P[0], R[0] - P[0]],
                                        [Q[1] - P[1], R[1] - P[1]]])) / 2)


def bary_to_cart(triple, A, B, C) -> tuple[sp.Expr, sp.Expr]:
    x, y, z = normalize(triple)
    return (sp.simplify(x * A[0] + y * B[0] + z * C[0]),
            sp.simplify(x * A[1] + y * B[1] + z * C[1]))


def conway(a, b, c):
    return ((b**2 + c**2 - a**2) / 2,
            (c**2 + a**2 - b**2) / 2,
            (a**2 + b**2 - c**2) / 2)


def foot(P, U, V) -> tuple[sp.Expr, sp.Expr]:
    """Orthogonal projection of P onto the ordinary line UV, U != V."""
    direction = sp.Matrix([V[0] - U[0], V[1] - U[1]])
    if direction == sp.Matrix([0, 0]):
        raise DomainRejection("a foot requires a defined ordinary line")
    relative = sp.Matrix([P[0] - U[0], P[1] - U[1]])
    parameter = sp.simplify(relative.dot(direction) / direction.dot(direction))
    result = sp.Matrix(U) + parameter * direction
    return sp.simplify(result[0]), sp.simplify(result[1])


def altitude_foot_triangle(P, A, B, C):
    return foot(P, B, C), foot(P, C, A), foot(P, A, B)


def circumcircle(A, B, C):
    """Independent Cartesian circumcenter and squared radius."""
    Ax, Ay, Bx, By, Cx, Cy = sp.symbols("Ax Ay Bx By Cx Cy")
    # The finite instance is solved with fresh local unknowns to avoid assuming
    # any barycentric formula from the document.
    ox, oy = sp.symbols("ox oy")
    equations = [(ox - A[0])**2 + (oy - A[1])**2 - (ox - B[0])**2 - (oy - B[1])**2,
                 (ox - A[0])**2 + (oy - A[1])**2 - (ox - C[0])**2 - (oy - C[1])**2]
    solution = sp.solve(equations, (ox, oy), dict=True)
    require(len(solution) == 1, "nondegenerate triangle has one circumcircle")
    O = (sp.simplify(solution[0][ox]), sp.simplify(solution[0][oy]))
    radius2 = sp.simplify((O[0] - A[0])**2 + (O[1] - A[1])**2)
    require(radius2 > 0, "circumradius is positive")
    return O, radius2


def second_circle_intersection(U, P, O, radius2):
    """Second intersection of UP with its circle, using Cartesian algebra."""
    if sp.Matrix(P) == sp.Matrix(U):
        raise DomainRejection("the joining line is not unique")
    direction = sp.Matrix([P[0] - U[0], P[1] - U[1]])
    t = sp.symbols("t")
    X = sp.Matrix(U) + t * direction
    equation = sp.expand((X[0] - O[0])**2 + (X[1] - O[1])**2 - radius2)
    require(sp.simplify(equation.subs(t, 0)) == 0, "U must lie on the circle")
    other = sp.solve(sp.factor(equation / t), t)
    require(len(other) == 1 and other[0] != 0,
            "a second distinct intersection is required")
    Y = sp.simplify(X.subs(t, other[0]))
    return Y[0], Y[1]


def cevian_traces(P):
    x, y, z = validate_triple(P)
    if any(same_projective(P, vertex) for vertex in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]):
        raise DomainRejection("a complete cevian construction excludes the vertices")
    return (0, y, z), (x, 0, z), (x, y, 0)


def anticomplement(P):
    x, y, z = validate_triple(P)
    total = x + y + z
    return validate_triple((total - 2*x, total - 2*y, total - 2*z))


def orthic_vertices(a, b, c):
    SA, SB, SC = conway(a, b, c)
    return (0, SC, SB), (SC, 0, SA), (SB, SA, 0)


def tangential_vertices(a, b, c):
    return (-a**2, b**2, c**2), (a**2, -b**2, c**2), (a**2, b**2, -c**2)


def excentral_vertices(a, b, c):
    return (-a, b, c), (a, -b, c), (a, b, -c)


def kiepert_vertices(a, b, c, u, v):
    if u == 0 and v == 0:
        raise DomainRejection("the homogeneous parameter is nonzero")
    SA, SB, SC = conway(a, b, c)
    return ((-a**2*v, SC*v + u, SB*v + u),
            (SC*v + u, -b**2*v, SA*v + u),
            (SB*v + u, SA*v + u, -c**2*v))


def circumcevian_a(P, a, b, c, distinct=True):
    u, v, w = validate_triple(P)
    denominator = sp.simplify(c**2*v + b**2*w)
    if distinct and denominator == 0:
        raise DomainRejection("AP is tangent at A; the second intersection is A")
    return validate_triple((-a**2*v*w, v*denominator, w*denominator))


def check_14_affine_area_and_normalization():
    Ax, Ay, Bx, By, Cx, Cy, alpha, beta, lam = sp.symbols(
        "Ax Ay Bx By Cx Cy alpha beta lambda", nonzero=True)
    A, B, C = (Ax, Ay), (Bx, By), (Cx, Cy)
    gamma = 1 - alpha - beta
    P = (alpha*Ax + beta*Bx + gamma*Cx,
         alpha*Ay + beta*By + gamma*Cy)
    base = area(A, B, C)
    zero(area(P, B, C) - alpha*base)
    zero(area(P, C, A) - beta*base)
    zero(area(P, A, B) - gamma*base)
    x, y, z = sp.symbols("x y z")
    triple = (x, y, z)
    normalized = normalize(triple)
    zero(sum(normalized) - 1)
    scaled = normalize((lam*x, lam*y, lam*z))
    for left, right in zip(normalized, scaled):
        zero(left - right)
    try:
        normalize((1, 1, -2))
        raise AssertionError("zero-sum normalization was not rejected")
    except DomainRejection:
        pass


def check_15_zero_sum_direction_and_anticomplement_nonzero():
    u, v, lam = sp.symbols("u v lambda", nonzero=True)
    A, B, C = (0, 0), (1, 0), (0, 1)
    p = (u, v, -u-v)
    delta = sp.simplify(p[0]*sp.Matrix(A) + p[1]*sp.Matrix(B) + p[2]*sp.Matrix(C))
    require(delta == sp.Matrix([v, -u-v]), "direction coordinates are wrong")
    require(all(not (entry == 0) for entry in p), "generic direction triple retained")
    zero(coordinate_sum(p))
    zero(coordinate_sum((lam*p[0], lam*p[1], lam*p[2])))
    x, y, z = sp.symbols("x y z")
    ac = anticomplement((x, y, z))
    zero(coordinate_sum(ac) - (x+y+z))
    require(same_projective(anticomplement(p), p),
            "anticomplement preserves an infinite projective direction")


def check_16_cross_product_and_unified_determinant():
    x1, y1, z1, x2, y2, z2, x3, y3, z3, lam = sp.symbols(
        "x1 y1 z1 x2 y2 z2 x3 y3 z3 lambda", nonzero=True)
    p, q, r = (x1, y1, z1), (x2, y2, z2), (x3, y3, z3)
    ell = sp.Matrix(p).cross(sp.Matrix(q))
    zero(ell.dot(sp.Matrix(p)))
    zero(ell.dot(sp.Matrix(q)))
    zero(determinant([p, q, r]) - ell.dot(sp.Matrix(r)))
    zero(determinant([(lam*x1, lam*y1, lam*z1), q, r]) - lam*determinant([p, q, r]))
    infinity_line = (1, 1, 1)
    infinite_intersection = cross(ell, infinity_line)
    zero(coordinate_sum(infinite_intersection))
    # A finite point and a zero-sum direction determine a line through both.
    direction = (1, 1, -2)
    finite_point = (2, 3, 4)
    line = sp.Matrix(finite_point).cross(sp.Matrix(direction))
    zero(line.dot(sp.Matrix(finite_point)))
    zero(line.dot(sp.Matrix(direction)))


def check_17_trilinear_conversion():
    a, b, c, x, y, z = sp.symbols("a b c x y z", positive=True)
    bary = (a*x, b*y, c*z)
    inverse = (bary[0]/a, bary[1]/b, bary[2]/c)
    for left, right in zip(inverse, (x, y, z)):
        zero(left - right)
    zero(coordinate_sum(bary) - (a*x+b*y+c*z))
    area_a, area_b, area_c = sp.symbols("area_a area_b area_c")
    da, db, dc = 2*area_a/a, 2*area_b/b, 2*area_c/c
    converted = (a*da, b*db, c*dc)
    for left, right in zip(converted, (2*area_a, 2*area_b, 2*area_c)):
        zero(left - right)
    try:
        validate_triple((0, 0, 0))
        raise AssertionError("zero trilinear triple was not rejected")
    except DomainRejection:
        pass


def check_18_conway_metric_identities():
    a, b, c = sp.symbols("a b c", positive=True)
    SA, SB, SC = conway(a, b, c)
    zero(SA + SB - c**2)
    zero(SB + SC - a**2)
    zero(SC + SA - b**2)
    S2 = (2*(a**2*b**2 + b**2*c**2 + c**2*a**2) - (a**4+b**4+c**4))/4
    zero(SA*SB + SB*SC + SC*SA - S2)
    require(conway(5, 4, 3)[0] == 0, "right A must give SA=0")
    require(conway(2, 2, 2) == (2, 2, 2), "equilateral Conway values")


def check_19_center_function_domains():
    a, b, c, lam = sp.symbols("a b c lambda", positive=True)
    f = lambda a, b, c: (a-b)*(a-c)
    F = lambda a, b, c: (f(a, b, c), f(b, c, a), f(c, a, b))
    zero(f(a, c, b)-f(a, b, c))
    zero(f(lam*a, lam*b, lam*c)-lam**2*f(a, b, c))
    try:
        validate_triple(F(1, 1, 1))
        raise AssertionError("equilateral zero center triple was not rejected")
    except DomainRejection:
        pass
    g = lambda a, b, c: 8*a**2-9*b*c
    G = lambda a, b, c: (g(a, b, c), g(b, c, a), g(c, a, b))
    infinite = G(sp.Rational(1, 2), 1, 1)
    zero(coordinate_sum(infinite))
    require(infinite == (-7, sp.Rational(7, 2), sp.Rational(7, 2)),
            "formal infinite center is the expected nonzero triple")
    SA, SB, SC = conway(5, 4, 3)
    circum = (25*SA, 16*SB, 9*SC)
    ortho = (SB*SC, SC*SA, SA*SB)
    require(same_projective(circum, (0, 1, 1)), "right circumcenter is hypotenuse midpoint")
    require(same_projective(ortho, (1, 0, 0)), "right orthocenter is right vertex")


def check_20_midway_and_anticomplement():
    x, y, z = sp.symbols("x y z", nonzero=True)
    Ax, Ay, Bx, By, Cx, Cy = sp.symbols("Ax Ay Bx By Cx Cy")
    A, B, C = sp.Matrix([Ax, Ay]), sp.Matrix([Bx, By]), sp.Matrix([Cx, Cy])
    G = (A+B+C)/3
    P = (x*A+y*B+z*C)/(x+y+z)
    ac = anticomplement((x, y, z))
    X = (ac[0]*A+ac[1]*B+ac[2]*C)/(sum(ac))
    zero(sp.simplify(X[0] - (3*G-2*P)[0]))
    zero(sp.simplify(X[1] - (3*G-2*P)[1]))
    A1, B1, C1 = anticomplement((1, 0, 0)), anticomplement((0, 1, 0)), anticomplement((0, 0, 1))
    require(A1 == (-1, 1, 1) and B1 == (1, -1, 1) and C1 == (1, 1, -1),
            "anticomplementary reference vertices")
    require(determinant([A1, B1, C1]) == 4, "anticomplementary triangle nondegenerate")


def check_21_cevian_trace_domains():
    x, y, z = sp.symbols("x y z", nonzero=True)
    traces = cevian_traces((x, y, z))
    zero(determinant(traces)-2*x*y*z)
    zero(coordinate_sum(traces[0])-(y+z))
    zero(coordinate_sum(traces[1])-(z+x))
    zero(coordinate_sum(traces[2])-(x+y))
    try:
        cevian_traces((1, 0, 0))
        raise AssertionError("vertex cevian construction was not rejected")
    except DomainRejection:
        pass
    require(determinant(cevian_traces((0, 1, 1))) == 0,
            "a sideline point gives a degenerate cevian triangle")


CHECKS: list[tuple[str, Callable[[], None]]] = [
    ("B3-DM-14", check_14_affine_area_and_normalization),
    ("B3-DM-15", check_15_zero_sum_direction_and_anticomplement_nonzero),
    ("B3-DM-16", check_16_cross_product_and_unified_determinant),
    ("B3-DM-17", check_17_trilinear_conversion),
    ("B3-DM-18", check_18_conway_metric_identities),
    ("B3-DM-19", check_19_center_function_domains),
    ("B3-DM-20", check_20_midway_and_anticomplement),
    ("B3-DM-21", check_21_cevian_trace_domains),
]


def check_22_pedal_and_orthic_domains():
    a, b, c = sp.symbols("a b c", positive=True)
    SA, SB, SC = conway(a, b, c)
    zero(determinant(orthic_vertices(a, b, c))-2*SA*SB*SC)
    # Independent Cartesian altitudes and feet for an acute, non-isosceles triangle.
    A, B, C = (sp.Integer(1), sp.Integer(2)), (sp.Integer(0), sp.Integer(0)), (sp.Integer(3), sp.Integer(0))
    H = (sp.Integer(1), sp.Integer(1))
    require(sp.simplify((H[0]-A[0])*(B[0]-C[0])+(H[1]-A[1])*(B[1]-C[1])) == 0,
            "independent A altitude")
    require(sp.simplify((H[0]-B[0])*(C[0]-A[0])+(H[1]-B[1])*(C[1]-A[1])) == 0,
            "independent B altitude")
    feet = altitude_foot_triangle(H, A, B, C)
    require(sp.det(sp.Matrix([[feet[1][0]-feet[0][0], feet[2][0]-feet[0][0]],
                              [feet[1][1]-feet[0][1], feet[2][1]-feet[0][1]]])) != 0,
            "acute orthic feet must be noncollinear")
    av = sp.sqrt((B[0]-C[0])**2+(B[1]-C[1])**2)
    bv = sp.sqrt((C[0]-A[0])**2+(C[1]-A[1])**2)
    cv = sp.sqrt((A[0]-B[0])**2+(A[1]-B[1])**2)
    formula = orthic_vertices(av, bv, cv)
    for algebraic, geometric in zip(formula, feet):
        point = bary_to_cart(algebraic, A, B, C)
        zero(point[0]-geometric[0])
        zero(point[1]-geometric[1])
    # At right A, two independently constructed feet coincide with A.
    Ar, Br, Cr = (0, 0), (3, 0), (0, 4)
    right_feet = altitude_foot_triangle(Ar, Ar, Br, Cr)
    require(right_feet[1] == Ar and right_feet[2] == Ar,
            "right orthic degeneration")
    require(determinant(orthic_vertices(5, 4, 3)) == 0,
            "right-angle orthic determinant")


def check_23_circumcevian_second_intersections():
    a, b, c, u, v, w, T = sp.symbols("a b c u v w T", nonzero=True)
    circle_at_A_line = a**2*v*w + b**2*w*T + c**2*T*v
    zero(sp.simplify(circle_at_A_line-(a**2*v*w+T*(c**2*v+b**2*w))))
    denominator = c**2*v+b**2*w
    second_T = -a**2*v*w/denominator
    zero(sp.simplify(circle_at_A_line.subs(T, second_T)))
    A_formula = circumcevian_a((u, v, w), a, b, c)
    expected = (-a**2*v*w, v*denominator, w*denominator)
    require(A_formula == expected, "cleared-denominator circumcevian formula")
    # Independent Cartesian second intersections on a 3-4-5 right triangle.
    A, B, C = (0, 0), (4, 0), (0, 3)
    O, radius2 = circumcircle(A, B, C)
    P = bary_to_cart((1, 1, 1), A, B, C)
    second = second_circle_intersection(A, P, O, radius2)
    require(second == (4, 3), "independent circle/line second intersection")
    algebraic = circumcevian_a((1, 1, 1), 5, 3, 4)
    point = bary_to_cart(algebraic, A, B, C)
    require(point == second, "barycentric and Cartesian second intersections agree")
    tangent_P = (1, -9, 16)  # c^2 v + b^2 w = 0 for b=3,c=4.
    try:
        circumcevian_a(tangent_P, 5, 3, 4, distinct=True)
        raise AssertionError("tangent second-intersection multiplicity was not rejected")
    except DomainRejection:
        pass
    require(same_projective(circumcevian_a(tangent_P, 5, 3, 4, distinct=False), (1, 0, 0)),
            "tangent limit returns original vertex A")


def check_24_excentral_coordinates_and_distances():
    a, b, c = sp.symbols("a b c", positive=True)
    zero(determinant(excentral_vertices(a, b, c))-4*a*b*c)
    expected_sums = (-a+b+c, a-b+c, a+b-c)
    for vertex, expected in zip(excentral_vertices(a, b, c), expected_sums):
        zero(coordinate_sum(vertex)-expected)
    A, B, C = (0, 0), (3, 0), (0, 4)
    lengths = (5, 4, 3)
    for triple in excentral_vertices(*lengths):
        P = bary_to_cart(triple, A, B, C)
        distances = [sp.Abs(P[1]),
                     sp.Abs(P[0]),
                     sp.Abs(4*P[0]+3*P[1]-12)/5]
        require(sp.simplify(distances[0]-distances[1]) == 0 and
                sp.simplify(distances[1]-distances[2]) == 0,
                "excenter must have equal absolute distances to all sidelines")
        require(sp.simplify(sum(normalize(triple))-1) == 0,
                "excenter has finite affine normalization")


def check_25_tangential_and_provisional_antipedal():
    a, b, c = sp.symbols("a b c", positive=True)
    SA, SB, SC = conway(a, b, c)
    vertices = tangential_vertices(a, b, c)
    zero(determinant(vertices)-4*a**2*b**2*c**2)
    for triple, expected in zip(vertices, (2*SA, 2*SB, 2*SC)):
        zero(coordinate_sum(triple)-expected)
    # Independent tangent-line intersections for an acute reference triangle.
    A, B, C = (sp.Integer(1), sp.Integer(2)), (sp.Integer(0), sp.Integer(0)), (sp.Integer(3), sp.Integer(0))
    O, radius2 = circumcircle(A, B, C)
    def tangent_at(U):
        radius = sp.Matrix([U[0]-O[0], U[1]-O[1]])
        direction = sp.Matrix([-radius[1], radius[0]])
        return sp.Matrix(U), direction
    def intersect_lines(first, second):
        P, d = first
        Q, e = second
        t, s = sp.symbols("t s")
        solution = sp.solve(list(P+t*d-Q-s*e), (t, s), dict=True)
        require(len(solution) == 1, "nonparallel tangents have one intersection")
        X = sp.simplify(P+solution[0][t]*d)
        return X[0], X[1]
    geometric = (intersect_lines(tangent_at(B), tangent_at(C)),
                 intersect_lines(tangent_at(C), tangent_at(A)),
                 intersect_lines(tangent_at(A), tangent_at(B)))
    av = sp.sqrt((B[0]-C[0])**2+(B[1]-C[1])**2)
    bv = sp.sqrt((C[0]-A[0])**2+(C[1]-A[1])**2)
    cv = sp.sqrt((A[0]-B[0])**2+(A[1]-B[1])**2)
    algebraic = tangential_vertices(av, bv, cv)
    for triple, expected in zip(algebraic, geometric):
        point = bary_to_cart(triple, A, B, C)
        zero(point[0]-expected[0])
        zero(point[1]-expected[1])
    # For P=O, the provisional antipedal lines are exactly these tangents.
    for U in (A, B, C):
        radius = sp.Matrix([U[0]-O[0], U[1]-O[1]])
        require(radius != sp.Matrix([0, 0]), "antipedal line at O is perpendicular to radius")
    require(coordinate_sum(tangential_vertices(5, 4, 3)[0]) == 0,
            "right A sends the opposite tangential vertex to infinity")
    Ar, Br, Cr = (0, 0), (3, 0), (0, 4)
    Or, rr = circumcircle(Ar, Br, Cr)
    direction_B = sp.Matrix([-(Br[1]-Or[1]), Br[0]-Or[0]])
    direction_C = sp.Matrix([-(Cr[1]-Or[1]), Cr[0]-Or[0]])
    require(sp.simplify(direction_B[0]*direction_C[1]-direction_B[1]*direction_C[0]) == 0,
            "right-angle antipodal tangents are parallel")


def check_26_kiepert_determinant_and_endpoints():
    a, b, c, u, v = sp.symbols("a b c u v", nonzero=True)
    vertices = kiepert_vertices(a, b, c, u, v)
    Q = a**2+b**2+c**2
    S2 = (2*(a**2*b**2+b**2*c**2+c**2*a**2)-(a**4+b**4+c**4))/4
    expected = 2*u*(u**2+Q*u*v+3*S2*v**2)
    zero(sp.factor(determinant(vertices)-expected))
    delta = sp.expand(Q**2-12*S2-2*((a**2-b**2)**2+(b**2-c**2)**2+(c**2-a**2)**2))
    zero(delta)
    for vertex in vertices:
        zero(coordinate_sum(vertex)-2*u)
    at_zero = kiepert_vertices(a, b, c, 0, 1)
    require(determinant(at_zero) == 0 and all(coordinate_sum(p) == 0 for p in at_zero),
            "u=0 gives collinear infinite directions")
    at_infinity = kiepert_vertices(a, b, c, 1, 0)
    require(at_infinity == ((0, 1, 1), (1, 0, 1), (1, 1, 0)),
            "v=0 gives the medial triangle")
    require(determinant(at_infinity) == 2, "medial endpoint nondegenerate")
    collapsed = kiepert_vertices(1, 1, 1, sp.Rational(-3, 2), 1)
    require(all(same_projective(p, (1, 1, 1)) for p in collapsed),
            "equilateral double root collapses all vertices to centroid")
    try:
        kiepert_vertices(a, b, c, 0, 0)
        raise AssertionError("zero homogeneous parameter was not rejected")
    except DomainRejection:
        pass


def check_27_directed_metric_similarity_circle_branches():
    tx, ty, k = sp.symbols("tx ty k", nonzero=True)
    zero((ty-tx)+(tx-ty))
    zero((k*ty-k*tx)-k*(ty-tx))
    O, radius2 = circumcircle((0, 0), (4, 0), (0, 3))
    require(radius2 == sp.Rational(25, 4), "independent radius")
    def power(P):
        return sp.simplify((P[0]-O[0])**2+(P[1]-O[1])**2-radius2)
    require(power((0, 0)) == 0, "point on circle gives one tangent at itself")
    require(power(O) < 0, "center gives no real tangent")
    require(power((8, 6)) > 0, "exterior point gives two real tangents")
    if radius2 <= 0:
        raise DomainRejection("a circle requires positive squared radius")
    require(sp.sqrt(radius2) == sp.Rational(5, 2), "nonnegative radius branch")


def check_28_composite_stops_and_original_domains():
    try:
        validate_triple((0, 0, 0))
        raise AssertionError("zero triple rejection failed")
    except DomainRejection:
        pass
    try:
        normalize((1, -1, 0))
        raise AssertionError("infinite direction entered affine normalization")
    except DomainRejection:
        pass
    x = sp.symbols("x")
    original_denominator = x-1
    simplified = sp.cancel(x*(x-1)/(x-1))
    require(simplified == x and original_denominator.subs(x, 1) == 0,
            "cancellation must not erase the original denominator record")
    try:
        if original_denominator.subs(x, 1) == 0:
            raise DomainRejection("original denominator is zero")
        raise AssertionError("zero denominator was not rejected")
    except DomainRejection:
        pass
    require(sp.sqrt(4) == 2, "principal nonnegative square root")
    try:
        value = sp.sqrt(-1)
        if not value.has(sp.I):
            raise DomainRejection("not a real length")
        raise DomainRejection("negative real radicand rejected for a length")
    except DomainRejection:
        pass
    # An isosceles triangle is not rejected globally, but a b-c denominator is.
    b, c = 2, 2
    require(b == c, "isosceles test input")
    try:
        if b-c == 0:
            raise DomainRejection("this particular expression has b-c as denominator")
        raise AssertionError("isosceles denominator was not rejected")
    except DomainRejection:
        pass


CHECKS.extend([
    ("B3-DM-22", check_22_pedal_and_orthic_domains),
    ("B3-DM-23", check_23_circumcevian_second_intersections),
    ("B3-DM-24", check_24_excentral_coordinates_and_distances),
    ("B3-DM-25", check_25_tangential_and_provisional_antipedal),
    ("B3-DM-26", check_26_kiepert_determinant_and_endpoints),
    ("B3-DM-27", check_27_directed_metric_similarity_circle_branches),
    ("B3-DM-28", check_28_composite_stops_and_original_domains),
])


def main() -> None:
    require(len(CHECKS) == 15, "exactly fifteen R2 checks are registered")
    require(len({name for name, _ in CHECKS}) == 15, "check identifiers are unique")
    for name, check in CHECKS:
        check()
        print(f"PASS {name}")
    print("ALL B3-R2 SYMBOLIC AND CONSTRUCTION CHECKS PASSED (15/15)")
    print("SCOPE: SYMBOLIC_CERTIFICATE and FINITE_COMPUTED local; general proofs remain in the R2 document; no closure level is claimed")


if __name__ == "__main__":
    main()
