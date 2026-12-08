#!/usr/bin/env python3
r"""B3 R5 exact derived-construction, conjugacy and parameter certificates.

Scope: SYMBOLIC_CERTIFICATE for expressly stated algebraic identities and
FINITE_COMPUTED local for finite independent constructions. These checks do
not replace the general proofs in Core Theorems III and grant no closure level.
"""

from __future__ import annotations

from functools import lru_cache

import sympy as sp


class DomainRejection(ValueError):
    """An input is outside the expressly defined construction domain."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def zero(expression: sp.Expr) -> None:
    residual = sp.simplify(expression)
    if residual != 0:
        residual = sp.simplify(sp.expand(expression))
    if residual != 0:
        residual = sp.simplify(sp.factor(expression))
    require(residual == 0, f"nonzero symbolic residue: {expression}")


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


def rot90(P):
    return (-P[1], P[0])


def dist2(P, Q):
    return sp.simplify(dot(sub(P, Q), sub(P, Q)))


def normalize(triple):
    if all(sp.simplify(value) == 0 for value in triple):
        raise DomainRejection("the zero triple is not a projective point")
    total = sp.simplify(sum(triple))
    if total == 0:
        raise DomainRejection("a zero-sum triple is a direction at infinity")
    return tuple(sp.simplify(value / total) for value in triple)


def bary_to_cart(triple, A, B, C):
    x, y, z = normalize(triple)
    return (sp.simplify(x * A[0] + y * B[0] + z * C[0]),
            sp.simplify(x * A[1] + y * B[1] + z * C[1]))


def cart_to_bary(P, A, B, C):
    denominator = sp.simplify(cross2(sub(B, A), sub(C, A)))
    if denominator == 0:
        raise DomainRejection("barycentric coordinates require a nondegenerate reference")
    return tuple(sp.simplify(value / denominator) for value in (
        cross2(sub(B, P), sub(C, P)),
        cross2(sub(C, P), sub(A, P)),
        cross2(sub(A, P), sub(B, P)),
    ))


def direction_to_cart(triple, A, B, C):
    require(not all(sp.simplify(value) == 0 for value in triple),
            "the zero triple is not a direction")
    require(sp.simplify(sum(triple)) == 0, "an infinite direction must have coordinate sum zero")
    return tuple(sp.simplify(triple[0] * A[i] + triple[1] * B[i] + triple[2] * C[i])
                 for i in range(2))


def same_point(P, Q, message="Cartesian points differ"):
    for left, right in zip(P, Q):
        zero(left - right)
    return True


def same_projective(P, Q, message="projective triples differ"):
    require(not all(sp.simplify(value) == 0 for value in P), message + ": left zero")
    require(not all(sp.simplify(value) == 0 for value in Q), message + ": right zero")
    zero(P[0] * Q[1] - P[1] * Q[0])
    zero(P[0] * Q[2] - P[2] * Q[0])
    zero(P[1] * Q[2] - P[2] * Q[1])
    return True


def determinant(rows):
    return sp.simplify(sp.Matrix([list(row) for row in rows]).det())


def cross3(P, Q):
    return (sp.simplify(P[1] * Q[2] - P[2] * Q[1]),
            sp.simplify(P[2] * Q[0] - P[0] * Q[2]),
            sp.simplify(P[0] * Q[1] - P[1] * Q[0]))


def line_through(P, Q):
    line = cross3(P, Q)
    if all(value == 0 for value in line):
        raise DomainRejection("a connector requires two distinct projective points")
    return line


def line_value(line, P):
    return sp.simplify(sum(line[i] * P[i] for i in range(3)))


def line_intersection(P, direction, Q, other_direction):
    if sp.simplify(cross2(direction, other_direction)) == 0:
        raise DomainRejection("parallel or undefined lines have no unique finite intersection")
    u, v = sp.symbols("u v")
    equations = [P[i] + u * direction[i] - Q[i] - v * other_direction[i] for i in range(2)]
    solution = sp.solve(equations, (u, v), dict=True)
    require(len(solution) == 1, "the two ordinary lines must have a unique intersection")
    return tuple(sp.simplify(P[i] + solution[0][u] * direction[i]) for i in range(2))


def cart_line_coefficients(P, direction):
    if sp.simplify(dot(direction, direction)) == 0:
        raise DomainRejection("an ordinary line requires a nonzero direction")
    normal = (direction[1], -direction[0])
    return (normal[0], normal[1], sp.simplify(-dot(normal, P)))


def foot(P, U, V):
    direction = sub(V, U)
    denominator = sp.simplify(dot(direction, direction))
    if denominator == 0:
        raise DomainRejection("an orthogonal foot requires a defined ordinary line")
    parameter = sp.simplify(dot(sub(P, U), direction) / denominator)
    return add(U, scale(parameter, direction))


def unit(P):
    norm2 = sp.simplify(dot(P, P))
    if norm2 == 0:
        raise DomainRejection("a zero vector has no unit direction")
    return scale(1 / sp.sqrt(norm2), P)


def internal_bisector_direction(P, Q, R):
    """Internal bisector at Q in triangle PQR."""
    return add(unit(sub(P, Q)), unit(sub(R, Q)))


def reflect_direction(direction, axis):
    denominator = sp.simplify(dot(axis, axis))
    if denominator == 0:
        raise DomainRejection("reflection requires a defined axis")
    return sub(scale(2 * dot(direction, axis) / denominator, axis), direction)


def circumcircle(A, B, C):
    ox, oy = sp.symbols("ox oy")
    equations = [(ox-A[0])**2+(oy-A[1])**2-(ox-B[0])**2-(oy-B[1])**2,
                 (ox-A[0])**2+(oy-A[1])**2-(ox-C[0])**2-(oy-C[1])**2]
    solution = sp.solve(equations, (ox, oy), dict=True)
    require(len(solution) == 1, "a nondegenerate triangle has one circumcircle")
    O = tuple(sp.simplify(solution[0][symbol]) for symbol in (ox, oy))
    return O, sp.simplify(dist2(O, A))


def orthocenter(A, B, C):
    hx, hy = sp.symbols("hx hy")
    H = (hx, hy)
    equations = [dot(sub(H, A), sub(C, B)), dot(sub(H, B), sub(A, C))]
    solution = sp.solve(equations, (hx, hy), dict=True)
    require(len(solution) == 1, "a nondegenerate triangle has one orthocenter")
    return tuple(sp.simplify(solution[0][symbol]) for symbol in (hx, hy))


def side_data(A, B, C):
    a = sp.sqrt(dist2(B, C))
    b = sp.sqrt(dist2(C, A))
    c = sp.sqrt(dist2(A, B))
    area = sp.simplify(cross2(sub(B, A), sub(C, A)) / 2)
    require(area != 0 and area > 0, "a positively oriented nondegenerate reference is required")
    return sp.simplify(a), sp.simplify(b), sp.simplify(c), sp.simplify(area)


def conway_from_squared(a2, b2, c2):
    a2, b2, c2 = (sp.sympify(value) for value in (a2, b2, c2))
    return ((b2+c2-a2)/2, (c2+a2-b2)/2, (a2+b2-c2)/2)


def conway(a, b, c):
    return conway_from_squared(a**2, b**2, c**2)


def S2_from_squared(a2, b2, c2):
    SA, SB, SC = conway_from_squared(a2, b2, c2)
    return sp.expand(SA*SB + SB*SC + SC*SA)


def gamma_from_squared(a2, b2, c2, P):
    x, y, z = P
    return sp.expand(a2*y*z + b2*z*x + c2*x*y)


def pedal_from_squared(a2, b2, c2, P):
    u, v, w = P
    SA, SB, SC = conway_from_squared(a2, b2, c2)
    return ((0, SC*u+a2*v, SB*u+a2*w),
            (SC*v+b2*u, 0, SA*v+b2*w),
            (SB*w+c2*u, SA*w+c2*v, 0))


def antipedal_lines_from_squared(a2, b2, c2, P):
    u, v, w = P
    if sp.simplify(sum(P)) == 0:
        raise DomainRejection("the ordinary antipedal input must be finite")
    SA, SB, SC = conway_from_squared(a2, b2, c2)
    return ((0, SA*(v+w)+SB*v, SA*(v+w)+SC*w),
            (SA*u+SB*(u+w), 0, SB*(u+w)+SC*w),
            (SA*u+SC*(u+v), SB*v+SC*(u+v), 0))


def isogonal_from_squared(a2, b2, c2, P):
    x, y, z = P
    result = (sp.expand(a2*y*z), sp.expand(b2*z*x), sp.expand(c2*x*y))
    if all(value == 0 for value in result):
        raise DomainRejection("a vertex produces the isogonal zero triple")
    return result


def isotomic(P):
    x, y, z = P
    result = (sp.expand(y*z), sp.expand(z*x), sp.expand(x*y))
    if all(value == 0 for value in result):
        raise DomainRejection("a vertex produces the isotomic zero triple")
    return result


def kiepert_vertices_from_squared(a2, b2, c2, u, v):
    if sp.simplify(u) == 0 and sp.simplify(v) == 0:
        raise DomainRejection("the homogeneous parameter 0:0 is rejected")
    SA, SB, SC = conway_from_squared(a2, b2, c2)
    return ((-a2*v, SC*v+u, SB*v+u),
            (SC*v+u, -b2*v, SA*v+u),
            (SB*v+u, SA*v+u, -c2*v))


def kiepert_perspector_from_squared(a2, b2, c2, u, v):
    SA, SB, SC = conway_from_squared(a2, b2, c2)
    dA, dB, dC = SA*v+u, SB*v+u, SC*v+u
    result = (sp.expand(dB*dC), sp.expand(dC*dA), sp.expand(dA*dB))
    if all(value == 0 for value in result):
        raise DomainRejection("the Kiepert product representative is the zero triple")
    return result


def expect_rejection(function, *arguments):
    try:
        function(*arguments)
    except DomainRejection:
        return
    raise AssertionError(f"expected DomainRejection from {getattr(function, '__name__', function)}")


TRIANGLES = {
    "general": ((sp.Integer(0), sp.Integer(0)), (sp.Integer(4), sp.Integer(0)), (sp.Integer(1), sp.Integer(3))),
    "isosceles": ((sp.Integer(0), sp.Integer(2)), (sp.Integer(-1), sp.Integer(0)), (sp.Integer(1), sp.Integer(0))),
    "equilateral": ((sp.Integer(0), sp.sqrt(3)), (sp.Integer(-1), sp.Integer(0)), (sp.Integer(1), sp.Integer(0))),
    "right": ((sp.Integer(0), sp.Integer(0)), (sp.Integer(4), sp.Integer(0)), (sp.Integer(0), sp.Integer(3))),
}


@lru_cache(maxsize=None)
def finite_data(A, B, C):
    a, b, c, area = side_data(A, B, C)
    O, R2 = circumcircle(A, B, C)
    H = orthocenter(A, B, C)
    G = scale(sp.Rational(1, 3), add(add(A, B), C))
    return {"a": a, "b": b, "c": c, "area": area, "S": 2*area,
            "O": O, "R2": R2, "H": H, "G": G}


def check_45_derived_coordinates_and_perspectivity():
    a2, b2, c2 = sp.symbols("a2 b2 c2")
    u, v, w, x, y, z = sp.symbols("u v w x y z")
    SA, SB, SC = conway_from_squared(a2, b2, c2)
    S2 = S2_from_squared(a2, b2, c2)
    P = (u, v, w)
    q = u+v+w
    Gamma = gamma_from_squared(a2, b2, c2, P)
    zero(Gamma-(SA*u*(v+w)+SB*v*(w+u)+SC*w*(u+v)))

    halfway = ((q+u, v, w), (u, q+v, w), (u, v, q+w))
    zero(determinant(halfway)-2*q**3)
    medial = ((0, 1, 1), (1, 0, 1), (1, 1, 0))
    anticomplement = ((-1, 1, 1), (1, -1, 1), (1, 1, -1))
    for triangle in (medial, anticomplement):
        for vertex, reference in zip(triangle, ((1, 0, 0), (0, 1, 0), (0, 0, 1))):
            zero(line_value(line_through(reference, vertex), (1, 1, 1)))

    cevian = ((0, y, z), (x, 0, z), (x, y, 0))
    zero(determinant(cevian)-2*x*y*z)
    tangential = ((-a2, b2, c2), (a2, -b2, c2), (a2, b2, -c2))
    zero(determinant(tangential)-4*a2*b2*c2)
    for total, expected in zip(map(sum, tangential), (2*SA, 2*SB, 2*SC)):
        zero(total-expected)
    K = (a2, b2, c2)
    for vertex, reference in zip(tangential, ((1, 0, 0), (0, 1, 0), (0, 0, 1))):
        zero(line_value(line_through(reference, vertex), K))

    sa, sb, sc = sp.symbols("sa sb sc", positive=True)
    excentral = ((-sa, sb, sc), (sa, -sb, sc), (sa, sb, -sc))
    zero(determinant(excentral)-4*sa*sb*sc)
    for vertex, reference in zip(excentral, ((1, 0, 0), (0, 1, 0), (0, 0, 1))):
        zero(line_value(line_through(reference, vertex), (sa, sb, sc)))

    pedal = pedal_from_squared(a2, b2, c2, P)
    zero(determinant(pedal)-q*S2*Gamma)
    O = (a2*SA, b2*SB, c2*SC)
    H = (SB*SC, SC*SA, SA*SB)
    zero(sum(O)-2*S2)
    zero(sum(K)-(a2+b2+c2))
    zero(sum(H)-S2)
    pedal_O = pedal_from_squared(a2, b2, c2, O)
    pedal_H = pedal_from_squared(a2, b2, c2, H)
    orthic = ((0, SC, SB), (SC, 0, SA), (SB, SA, 0))
    for actual, expected in zip(pedal_O, medial):
        same_projective(actual, expected, "pedal(O) is not medial")
    for actual, expected in zip(pedal_H, orthic):
        same_projective(actual, expected, "pedal(H) is not orthic")
    zero(determinant(orthic)-2*SA*SB*SC)

    lines = antipedal_lines_from_squared(a2, b2, c2, P)
    zero(determinant(lines)-q*S2*Gamma)
    vertices = (cross3(lines[1], lines[2]), cross3(lines[2], lines[0]), cross3(lines[0], lines[1]))
    zero(determinant(vertices)-q**2*S2**2*Gamma**2)
    lines_O = antipedal_lines_from_squared(a2, b2, c2, O)
    tangent_lines = ((0, c2, b2), (c2, 0, a2), (b2, a2, 0))
    for actual, expected in zip(lines_O, tangent_lines):
        same_projective(actual, expected, "antipedal(O) line is not a circumcircle tangent")
    vertices_O = (cross3(lines_O[1], lines_O[2]), cross3(lines_O[2], lines_O[0]),
                  cross3(lines_O[0], lines_O[1]))
    for actual, expected in zip(vertices_O, tangential):
        same_projective(actual, expected, "antipedal(O) is not tangential")


def independent_antipedal(P, A, B, C):
    lines = []
    for U in (A, B, C):
        direction = sub(P, U)
        if sp.simplify(dot(direction, direction)) == 0:
            raise DomainRejection("the ordinary antipedal construction rejects a vertex input")
        lines.append((U, rot90(direction)))
    vertices = (line_intersection(*lines[1], *lines[2]),
                line_intersection(*lines[2], *lines[0]),
                line_intersection(*lines[0], *lines[1]))
    return lines, vertices


def check_46_independent_pedal_antipedal_and_rejections():
    for case, (A, B, C) in TRIANGLES.items():
        data = finite_data(A, B, C)
        a, b, c = data["a"], data["b"], data["c"]
        P = data["G"]
        P_bary = (sp.Integer(1), sp.Integer(1), sp.Integer(1))
        independent_feet = (foot(P, B, C), foot(P, C, A), foot(P, A, B))
        pedal = pedal_from_squared(a**2, b**2, c**2, P_bary)
        for actual, triple in zip(independent_feet, pedal):
            require(same_point(actual, bary_to_cart(triple, A, B, C)),
                    f"{case}: independent pedal construction")

        independent_lines, independent_vertices = independent_antipedal(P, A, B, C)
        lines = antipedal_lines_from_squared(a**2, b**2, c**2, P_bary)
        vertices = (cross3(lines[1], lines[2]), cross3(lines[2], lines[0]), cross3(lines[0], lines[1]))
        for actual, triple in zip(independent_vertices, vertices):
            require(same_point(actual, bary_to_cart(triple, A, B, C)),
                    f"{case}: independent antipedal construction")
        cart_coefficients = [cart_line_coefficients(U, direction) for U, direction in independent_lines]
        require(determinant(cart_coefficients) != 0, f"{case}: off-circumcircle antipedal lines must not concur")

        O = data["O"]
        circle_point = add(O, rot90(sub(A, O)))
        require(sp.simplify(dist2(circle_point, O)-data["R2"]) == 0,
                f"{case}: independent circumcircle test point")
        require(all(sp.simplify(dist2(circle_point, U)) != 0 for U in (A, B, C)),
                f"{case}: circumcircle test point must not be a vertex")
        circle_feet = (foot(circle_point, B, C), foot(circle_point, C, A), foot(circle_point, A, B))
        zero(cross2(sub(circle_feet[1], circle_feet[0]), sub(circle_feet[2], circle_feet[0])))
        circle_lines, _ = independent_antipedal(circle_point, A, B, C)
        circle_coefficients = [cart_line_coefficients(U, direction) for U, direction in circle_lines]
        zero(determinant(circle_coefficients))

        if case == "right":
            SA, SB, SC = conway(a, b, c)
            require(SA == 0 and SB != 0 and SC != 0, "right-triangle Conway pattern")
            tangential_A = (-a**2, b**2, c**2)
            expect_rejection(normalize, tangential_A)
            H = data["H"]
            require(same_point(H, A), "the right-triangle orthocenter is its right-angle vertex")
            orthic_feet = (foot(H, B, C), foot(H, C, A), foot(H, A, B))
            require(same_point(orthic_feet[1], A) and same_point(orthic_feet[2], A),
                    "two orthic feet must coincide at the right-angle vertex")
            zero(cross2(sub(orthic_feet[1], orthic_feet[0]), sub(orthic_feet[2], orthic_feet[0])))

    expect_rejection(normalize, (0, 0, 0))
    expect_rejection(normalize, (1, -1, 0))
    expect_rejection(antipedal_lines_from_squared, 25, 9, 16, (1, 2, -3))
    expect_rejection(independent_antipedal, (0, 0), *TRIANGLES["right"])


def independent_isogonal(P, A, B, C):
    lines = []
    for U, V, W in ((A, B, C), (B, C, A), (C, A, B)):
        axis = internal_bisector_direction(V, U, W)
        direction = reflect_direction(sub(P, U), axis)
        lines.append((U, direction))
    Q = line_intersection(*lines[0], *lines[1])
    zero(cross2(sub(Q, C), lines[2][1]))
    return Q


def check_47_isogonal_reflection_involution_and_exceptions():
    a2, b2, c2, x, y, z = sp.symbols("a2 b2 c2 x y z")
    P = (x, y, z)
    Q = isogonal_from_squared(a2, b2, c2, P)
    same_projective(isogonal_from_squared(a2, b2, c2, Q), P, "isogonal involution failed")
    zero(sum(Q)-gamma_from_squared(a2, b2, c2, P))
    zero(line_value((0, c2*y, -b2*z), Q))
    Gamma_Q = gamma_from_squared(a2, b2, c2, Q)
    zero(Gamma_Q.subs(z, -x-y))
    same_projective(isogonal_from_squared(a2, b2, c2, (0, y, z)), (1, 0, 0),
                    "one-zero isogonal extension")
    expect_rejection(isogonal_from_squared, a2, b2, c2, (1, 0, 0))

    for case, (A, B, C) in TRIANGLES.items():
        data = finite_data(A, B, C)
        a, b, c = data["a"], data["b"], data["c"]
        P_cart = (sp.Integer(1), sp.Integer(1))
        P_bary = cart_to_bary(P_cart, A, B, C)
        require(all(sp.simplify(value) != 0 for value in P_bary),
                f"{case}: independent isogonal test must avoid sidelines")
        Q_bary = isogonal_from_squared(a**2, b**2, c**2, P_bary)
        Q_cart = independent_isogonal(P_cart, A, B, C)
        require(same_point(Q_cart, bary_to_cart(Q_bary, A, B, C)),
                f"{case}: independent internal-bisector reflection")

        O = data["O"]
        circle_point = add(O, rot90(sub(A, O)))
        circle_bary = cart_to_bary(circle_point, A, B, C)
        require(all(sp.simplify(value) != 0 for value in circle_bary),
                f"{case}: circumcircle isogonal test must use the principal domain")
        circle_conjugate = isogonal_from_squared(a**2, b**2, c**2, circle_bary)
        expect_rejection(normalize, circle_conjugate)

    right_star = isogonal_from_squared(25, 9, 16, (1, 2, 3))
    require(right_star == (150, 27, 32) and sum(right_star) == 209,
            "B3-EX-13 isogonal answer")
    require(gamma_from_squared(25, 9, 16, (1, 2, 3)) == 209,
            "B3-EX-13 coordinate sum")


def independent_isotomic(P, A, B, C):
    traces = (line_intersection(A, sub(P, A), B, sub(C, B)),
              line_intersection(B, sub(P, B), C, sub(A, C)),
              line_intersection(C, sub(P, C), A, sub(B, A)))
    reflected = (sub(scale(2, midpoint(B, C)), traces[0]),
                 sub(scale(2, midpoint(C, A)), traces[1]),
                 sub(scale(2, midpoint(A, B)), traces[2]))
    Q = line_intersection(A, sub(reflected[0], A), B, sub(reflected[1], B))
    zero(cross2(sub(Q, C), sub(reflected[2], C)))
    return Q


def check_48_isotomic_midpoint_involution_and_steiner():
    x, y, z = sp.symbols("x y z")
    P = (x, y, z)
    Q = isotomic(P)
    same_projective(isotomic(Q), P, "isotomic involution failed")
    zero(sum(Q)-(x*y+y*z+z*x))
    reflected_traces = ((0, Q[1], Q[2]), (Q[0], 0, Q[2]), (Q[0], Q[1], 0))
    for actual, expected in zip(reflected_traces, ((0, z, y), (z, 0, x), (y, x, 0))):
        same_projective(actual, expected, "midpoint-reflected trace mismatch")
    zero(Q[0]*Q[1]+Q[1]*Q[2]+Q[2]*Q[0]-x*y*z*(x+y+z))
    zero((Q[0]*Q[1]+Q[1]*Q[2]+Q[2]*Q[0]).subs(z, -x-y))
    same_projective(isotomic((0, y, z)), (1, 0, 0), "one-zero isotomic extension")
    expect_rejection(isotomic, (1, 0, 0))
    ellipse_point = (3, 6, -2)
    require(ellipse_point[0]*ellipse_point[1]+ellipse_point[1]*ellipse_point[2]
            +ellipse_point[2]*ellipse_point[0] == 0 and sum(ellipse_point) != 0,
            "finite Steiner-ellipse test point")
    expect_rejection(normalize, isotomic(ellipse_point))

    for case, (A, B, C) in TRIANGLES.items():
        data = finite_data(A, B, C)
        P_cart = (sp.Integer(1), sp.Integer(1))
        P_bary = cart_to_bary(P_cart, A, B, C)
        require(all(sp.simplify(value) != 0 for value in P_bary),
                f"{case}: independent isotomic test must avoid sidelines")
        Q_bary = isotomic(P_bary)
        Q_cart = independent_isotomic(P_cart, A, B, C)
        require(same_point(Q_cart, bary_to_cart(Q_bary, A, B, C)),
                f"{case}: independent midpoint reflection")

    Ge = (6, 2, 3)
    Na = (1, 3, 2)
    same_projective(isotomic(Ge), Na, "B3-EX-14 Gergonne to Nagel")
    same_projective(isotomic(Na), Ge, "B3-EX-14 Nagel to Gergonne")
    require(sum(isotomic(Ge)) == 36 and sum(Ge) == 11 and sum(Na) == 6,
            "B3-EX-14 coordinate sums")


def tangent_chord_circle(P, Q, tangent_direction):
    """Circle through P,Q, tangent at P to the given direction."""
    center = line_intersection(P, rot90(tangent_direction),
                               midpoint(P, Q), rot90(sub(Q, P)))
    return center, sp.simplify(dist2(center, P))


def second_circle_intersection(O1, R1sq, O2, R2sq, known):
    center_difference = sub(O2, O1)
    if sp.simplify(dot(center_difference, center_difference)) == 0:
        raise DomainRejection("two concentric circles do not determine a second intersection here")
    direction = rot90(center_difference)
    parameter = sp.symbols("tau")
    expression = sp.expand(dist2(add(known, scale(parameter, direction)), O1)-R1sq)
    roots = sp.solve(expression, parameter)
    require(len(roots) == 2 and any(root == 0 for root in roots),
            "the known common point must be one of exactly two circle intersections")
    other = [root for root in roots if root != 0]
    require(len(other) == 1, "a unique second circle intersection is required")
    result = add(known, scale(other[0], direction))
    zero(dist2(result, O1)-R1sq)
    zero(dist2(result, O2)-R2sq)
    return result


def cot_angle(U, V, W):
    first, second = sub(U, V), sub(W, V)
    cross = sp.simplify(cross2(first, second))
    if cross == 0:
        raise DomainRejection("an ordinary angle requires two nonzero nonparallel rays")
    return sp.simplify(dot(first, second)/sp.Abs(cross))


def brocard_axis_from_squared(a2, b2, c2):
    a2, b2, c2 = (sp.sympify(value) for value in (a2, b2, c2))
    line = ((b2-c2)/a2, (c2-a2)/b2, (a2-b2)/c2)
    if all(sp.simplify(value) == 0 for value in line):
        raise DomainRejection("the equilateral zero form does not determine a Brocard axis")
    return line


def check_49_brocard_circles_isogonal_relation_and_angles():
    a2, b2, c2 = sp.symbols("a2 b2 c2")
    SA, SB, SC = conway_from_squared(a2, b2, c2)
    Qside = a2+b2+c2
    Omega_plus = (1/c2, 1/a2, 1/b2)
    Omega_minus = (1/b2, 1/c2, 1/a2)
    for Omega in (Omega_plus, Omega_minus):
        zero(gamma_from_squared(a2, b2, c2, Omega)-sum(Omega))
    same_projective(isogonal_from_squared(a2, b2, c2, Omega_plus), Omega_minus,
                    "positive-to-reverse Brocard isogonal relation")
    same_projective(isogonal_from_squared(a2, b2, c2, Omega_minus), Omega_plus,
                    "reverse-to-positive Brocard isogonal relation")
    x, y, z = sp.symbols("x y z")
    X = (x, y, z)
    qX = x+y+z
    circles = (gamma_from_squared(a2, b2, c2, X)-b2*z*qX,
               gamma_from_squared(a2, b2, c2, X)-c2*x*qX,
               gamma_from_squared(a2, b2, c2, X)-a2*y*qX)
    for circle in circles:
        zero(sp.simplify(circle.subs(dict(zip((x, y, z), Omega_plus)))))
    ycoef, zcoef = 1/a2, 1/b2
    zero((ycoef*SA+zcoef*b2)/ycoef-(SA+a2))
    zero(SA+a2-Qside/2)
    zero(SA+SB+SC-Qside/2)

    for case, (A, B, C) in TRIANGLES.items():
        data = finite_data(A, B, C)
        a, b, c, S = data["a"], data["b"], data["c"], data["S"]
        circle1 = tangent_chord_circle(A, B, sub(C, A))
        circle2 = tangent_chord_circle(B, C, sub(A, B))
        circle3 = tangent_chord_circle(C, A, sub(B, C))
        Omega_cart = second_circle_intersection(*circle1, *circle2, B)
        zero(dist2(Omega_cart, circle3[0])-circle3[1])
        Omega_plus = (1/c**2, 1/a**2, 1/b**2)
        Omega_minus = (1/b**2, 1/c**2, 1/a**2)
        require(same_point(Omega_cart, bary_to_cart(Omega_plus, A, B, C)),
                f"{case}: independent tangent-chord Brocard construction")
        reverse_cart = independent_isogonal(Omega_cart, A, B, C)
        require(same_point(reverse_cart, bary_to_cart(Omega_minus, A, B, C)),
                f"{case}: independent reverse Brocard construction")
        angle_checks = ((A, B, Omega_cart), (B, C, Omega_cart), (C, A, Omega_cart),
                        (B, A, reverse_cart), (C, B, reverse_cart), (A, C, reverse_cart))
        for U, V, W in angle_checks:
            zero(cot_angle(U, V, W)-(a**2+b**2+c**2)/(2*S))
        if case == "equilateral":
            require(same_point(Omega_cart, data["G"]) and same_point(reverse_cart, data["G"]),
                    "equilateral conditional Brocard coincidence")
            zero((a**2+b**2+c**2)/(2*S)-sp.sqrt(3))

    require(tuple(sp.simplify(value*3600) for value in (sp.Rational(1, 16), sp.Rational(1, 25), sp.Rational(1, 9)))
            == (225, 144, 400), "B3-EX-15 positive coordinates")
    require(tuple(sp.simplify(value*3600) for value in (sp.Rational(1, 9), sp.Rational(1, 16), sp.Rational(1, 25)))
            == (400, 225, 144), "B3-EX-15 reverse coordinates")
    require(sp.Rational(25+9+16, 2*12) == sp.Rational(25, 12), "B3-EX-15 angle")


def check_50_brocard_circle_axis_and_point_circle():
    a2, b2, c2 = sp.symbols("a2 b2 c2")
    SA, SB, SC = conway_from_squared(a2, b2, c2)
    S2 = S2_from_squared(a2, b2, c2)
    Qside = a2+b2+c2
    lam = a2*b2*c2/Qside
    O = (a2*SA, b2*SB, c2*SC)
    K = (a2, b2, c2)
    Omega_plus = (1/c2, 1/a2, 1/b2)
    Omega_minus = (1/b2, 1/c2, 1/a2)

    def L(P):
        return sp.simplify(P[0]/a2+P[1]/b2+P[2]/c2)

    def circle_residual(P):
        return sp.simplify(gamma_from_squared(a2, b2, c2, P)-lam*sum(P)*L(P))

    zero(L(K)-3)
    zero(gamma_from_squared(a2, b2, c2, K)-3*a2*b2*c2)
    zero(L(O)-(SA+SB+SC))
    zero(gamma_from_squared(a2, b2, c2, O)-a2*b2*c2*S2)
    for P in (O, K, Omega_plus, Omega_minus):
        zero(circle_residual(P))
    for Omega in (Omega_plus, Omega_minus):
        zero(lam*L(Omega)-1)
    axis = brocard_axis_from_squared(a2, b2, c2)
    zero(line_value(axis, O))
    zero(line_value(axis, K))
    zero((b2-c2)*SA+(c2-a2)*SB+(a2-b2)*SC)
    zero((SA-SB)-(b2-a2))
    zero((SB-SC)-(c2-b2))
    expect_rejection(brocard_axis_from_squared, 4, 4, 4)

    for case, (A, B, C) in TRIANGLES.items():
        data = finite_data(A, B, C)
        a, b, c = data["a"], data["b"], data["c"]
        SA, SB, SC = conway(a, b, c)
        Qside = a**2+b**2+c**2
        lam = a**2*b**2*c**2/Qside
        O_bary = (a**2*SA, b**2*SB, c**2*SC)
        K_bary = (a**2, b**2, c**2)
        O_cart = bary_to_cart(O_bary, A, B, C)
        K_cart = bary_to_cart(K_bary, A, B, C)
        center = midpoint(O_cart, K_cart)
        radius2 = sp.simplify(dist2(O_cart, K_cart)/4)
        points = (O_cart, K_cart,
                  bary_to_cart((1/c**2, 1/a**2, 1/b**2), A, B, C),
                  bary_to_cart((1/b**2, 1/c**2, 1/a**2), A, B, C))
        for P in points:
            zero(dist2(P, center)-radius2)
        zero(data["R2"]-lam*sum(O_bary[i]/(a**2, b**2, c**2)[i] for i in range(3))/sum(O_bary))

        X = sp.symbols("X0 X1")
        Y = sp.symbols("Y0 Y1")
        X_cart, Y_cart = tuple(X), tuple(Y)

        def normalized_L(P):
            bary = cart_to_bary(P, A, B, C)
            return sp.simplify(sum(bary[i]/(a**2, b**2, c**2)[i] for i in range(3)))

        LX, LY = normalized_L(X_cart), normalized_L(Y_cart)
        zero(lam*(LX-LY)-dot(sub(O_cart, K_cart), sub(X_cart, Y_cart)))
        bary_X = cart_to_bary(X_cart, A, B, C)
        residual = sp.simplify(gamma_from_squared(a**2, b**2, c**2, bary_X)-lam*LX)
        diameter = dot(sub(X_cart, O_cart), sub(X_cart, K_cart))
        zero(residual+diameter)
        if case != "equilateral":
            axis = brocard_axis_from_squared(a**2, b**2, c**2)
            axis_X = line_value(axis, bary_X)
            axis_Y = line_value(axis, cart_to_bary(Y_cart, A, B, C))
            cross_X = cross2(sub(K_cart, O_cart), sub(X_cart, O_cart))
            cross_Y = cross2(sub(K_cart, O_cart), sub(Y_cart, O_cart))
            zero(axis_X*cross_Y-axis_Y*cross_X)
        else:
            require(same_point(O_cart, data["G"]) and same_point(K_cart, data["G"]),
                    "equilateral O=K=G")
            require(radius2 == 0 and same_point(center, data["G"]),
                    "equilateral Brocard point circle")
            expect_rejection(brocard_axis_from_squared, a**2, b**2, c**2)

    axis_right = brocard_axis_from_squared(25, 9, 16)
    same_projective(axis_right, (-sp.Rational(7, 25), -1, 1), "B3-EX-16 axis")
    zero(line_value(axis_right, (0, 1, 1)))
    zero(line_value(axis_right, (25, 9, 16)))


def independent_kiepert_vertices(u, v, A, B, C):
    data = finite_data(A, B, C)
    if u == 0 or v == 0:
        raise DomainRejection("the independent finite apex formula is reserved for nonzero u and v")
    factor = sp.simplify(data["S"]*v/(2*u))
    return (add(midpoint(B, C), scale(-factor, rot90(sub(C, B)))),
            add(midpoint(C, A), scale(-factor, rot90(sub(A, C)))),
            add(midpoint(A, B), scale(-factor, rot90(sub(B, A)))))


def kiepert_conic_value(a2, b2, c2, P):
    x, y, z = P
    return sp.expand((b2-c2)*y*z+(c2-a2)*z*x+(a2-b2)*x*y)


def kiepert_curve_matrix(a2, b2, c2):
    p, q, r = b2-c2, c2-a2, a2-b2
    return sp.Matrix([[0, r/2, q/2], [r/2, 0, p/2], [q/2, p/2, 0]])


def check_51_kiepert_concurrence_endpoints_and_infinity():
    a2, b2, c2, u, v = sp.symbols("a2 b2 c2 u v")
    SA, SB, SC = conway_from_squared(a2, b2, c2)
    S2 = S2_from_squared(a2, b2, c2)
    Qside = a2+b2+c2
    vertices = kiepert_vertices_from_squared(a2, b2, c2, u, v)
    for vertex in vertices:
        zero(sum(vertex)-2*u)
    DK = determinant(vertices)
    zero(DK-2*u*(u**2+Qside*u*v+3*S2*v**2))
    K = kiepert_perspector_from_squared(a2, b2, c2, u, v)
    zero(sum(K)-(3*u**2+Qside*u*v+S2*v**2))
    for reference, vertex in zip(((1, 0, 0), (0, 1, 0), (0, 0, 1)), vertices):
        zero(line_value(line_through(reference, vertex), K))
    traces = ((0, vertices[0][1], vertices[0][2]),
              (vertices[1][0], 0, vertices[1][2]),
              (vertices[2][0], vertices[2][1], 0))
    dA, dB, dC = SA*v+u, SB*v+u, SC*v+u
    for actual, expected in zip(traces, ((0, dC, dB), (dC, 0, dA), (dB, dA, 0))):
        same_projective(actual, expected, "Kiepert trace mismatch")
    zero(sp.discriminant(u**2+Qside*u*v+3*S2*v**2, u)
         -2*v**2*((a2-b2)**2+(b2-c2)**2+(c2-a2)**2))

    at_u0 = kiepert_vertices_from_squared(a2, b2, c2, 0, v)
    for vertex in at_u0:
        zero(sum(vertex))
    same_projective(kiepert_perspector_from_squared(a2, b2, c2, 0, v),
                    (SB*SC, SC*SA, SA*SB), "u=0 must give H")
    zero(determinant(at_u0))
    at_v0 = kiepert_vertices_from_squared(a2, b2, c2, u, 0)
    for actual, expected in zip(at_v0, ((0, 1, 1), (1, 0, 1), (1, 1, 0))):
        same_projective(actual, expected, "v=0 must give the medial triangle")
    same_projective(kiepert_perspector_from_squared(a2, b2, c2, u, 0), (1, 1, 1),
                    "v=0 must give G")
    zero(determinant(at_v0)-2*u**3)
    expect_rejection(kiepert_vertices_from_squared, a2, b2, c2, 0, 0)

    for case, (A, B, C) in TRIANGLES.items():
        data = finite_data(A, B, C)
        a, b, c = data["a"], data["b"], data["c"]
        independent = independent_kiepert_vertices(1, 1, A, B, C)
        vertices = kiepert_vertices_from_squared(a**2, b**2, c**2, 1, 1)
        for actual, triple in zip(independent, vertices):
            require(same_point(actual, bary_to_cart(triple, A, B, C)),
                    f"{case}: independent Kiepert isosceles-apex construction")
        K_cart = line_intersection(A, sub(independent[0], A), B, sub(independent[1], B))
        zero(cross2(sub(K_cart, C), sub(independent[2], C)))
        K = kiepert_perspector_from_squared(a**2, b**2, c**2, 1, 1)
        require(same_point(K_cart, bary_to_cart(K, A, B, C)),
                f"{case}: independent Kiepert concurrence")
        altitude_directions = kiepert_vertices_from_squared(a**2, b**2, c**2, 0, 1)
        for triple, side in zip(altitude_directions, (sub(C, B), sub(A, C), sub(B, A))):
            direction = direction_to_cart(triple, A, B, C)
            zero(cross2(direction, rot90(side)))
        zero(determinant(altitude_directions))
        same_projective(kiepert_perspector_from_squared(a**2, b**2, c**2, 0, 1),
                        cart_to_bary(data["H"], A, B, C), f"{case}: u=0 orthocenter")

    SA, SB, SC = conway(5, 3, 4)
    Qside = 50
    S2 = S2_from_squared(25, 9, 16)
    t = sp.symbols("t")
    roots = sp.solve(3*t**2+Qside*t+S2, t)
    require(len(roots) == 2, "the right-triangle perspector sum must have two roots")
    for root in roots:
        K = kiepert_perspector_from_squared(25, 9, 16, root, 1)
        expect_rejection(normalize, K)

    # In the isosceles test b=c and SB=SC=2: t=-2 makes two d's vanish.
    expect_rejection(kiepert_perspector_from_squared, 4, 5, 5, -2, 1)
    A, B, C = TRIANGLES["isosceles"]
    degenerate_A = kiepert_vertices_from_squared(4, 5, 5, -2, 1)[0]
    expect_rejection(line_through, (1, 0, 0), degenerate_A)

    # Equilateral exercise: zero triple at t=-a^2/2, but D_K=0 at t=0,-3a^2/2.
    expect_rejection(kiepert_perspector_from_squared, 4, 4, 4, -2, 1)
    for root in (0, -6):
        vertices_eq = kiepert_vertices_from_squared(4, 4, 4, root, 1)
        zero(determinant(vertices_eq))
    zero(2*t*(t**2+12*t+36)-2*t*(t+6)**2)


def check_52_kiepert_conic_classification_and_finite_instances():
    a2, b2, c2, u, v, t = sp.symbols("a2 b2 c2 u v t")
    SA, SB, SC = conway_from_squared(a2, b2, c2)
    K = kiepert_perspector_from_squared(a2, b2, c2, u, v)
    zero(kiepert_conic_value(a2, b2, c2, K))
    M = sp.Matrix([[SB*SC, a2, 1], [SC*SA, b2, 1], [SA*SB, c2, 1]])
    zero(M.det()-(a2-b2)*(a2-c2)*(b2-c2))
    Kt = kiepert_perspector_from_squared(a2, b2, c2, t, 1)
    for actual, expected in zip(Kt, M*sp.Matrix([1, t, t**2])):
        zero(actual-expected)
    p, q, r = b2-c2, c2-a2, a2-b2
    curve_matrix = kiepert_curve_matrix(a2, b2, c2)
    zero(curve_matrix.det()-p*q*r/4)
    for P in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1), (SB*SC, SC*SA, SA*SB)):
        zero(kiepert_conic_value(a2, b2, c2, P))
    discriminant = sp.expand((p+q-r)**2-4*p*q)
    zero(discriminant-2*((a2-b2)**2+(b2-c2)**2+(c2-a2)**2))
    zero(p*SA+q*SB+r*SC)
    root_sum = -(p+q-r)/p
    root_product = q/p
    perpendicular_numerator = SA+SC+SC*root_sum+(SB+SC)*root_product
    zero(perpendicular_numerator-(p*SA+q*SB+r*SC)/p)

    iso_value = sp.factor(kiepert_conic_value(a2, c2, c2, sp.symbols("x y z")))
    x, y, z = sp.symbols("x y z")
    zero(iso_value-(c2-a2)*x*(z-y))
    iso_K = kiepert_perspector_from_squared(a2, c2, c2, u, v)
    zero(iso_K[1]-iso_K[2])
    zero(kiepert_conic_value(4, 4, 4, (x, y, z)))
    eq_K = kiepert_perspector_from_squared(4, 4, 4, u, v)
    same_projective(eq_K, (1, 1, 1), "equilateral nonzero Kiepert representative")

    for case in ("general", "right"):
        A, B, C = TRIANGLES[case]
        data = finite_data(A, B, C)
        a, b, c = data["a"], data["b"], data["c"]
        p, q, r = b**2-c**2, c**2-a**2, a**2-b**2
        require(p != 0 and q != 0 and r != 0, f"{case}: scalene conic test")
        require((p+q-r)**2-4*p*q > 0, f"{case}: two real infinite directions")
        require(kiepert_curve_matrix(a**2, b**2, c**2).det() != 0,
                f"{case}: nondegenerate conic")
        roots = sp.solve(p*t**2+(p+q-r)*t+q, t)
        require(len(roots) == 2, f"{case}: quadratic infinity roots")
        directions = [direction_to_cart((1, root, -1-root), A, B, C) for root in roots]
        zero(dot(directions[0], directions[1]))

    for case, (A, B, C) in TRIANGLES.items():
        data = finite_data(A, B, C)
        a, b, c = data["a"], data["b"], data["c"]
        rejected = 0
        for parameter in (-3, -2, -1, 0, 1, 2):
            try:
                K = kiepert_perspector_from_squared(a**2, b**2, c**2, parameter, 1)
            except DomainRejection:
                rejected += 1
                continue
            zero(kiepert_conic_value(a**2, b**2, c**2, K))
            if case in ("isosceles", "equilateral"):
                zero(K[1]-K[2])
        if case in ("isosceles", "equilateral"):
            require(rejected >= 1, f"{case}: expected zero-triple parameter was not rejected")
        matrix = kiepert_curve_matrix(a**2, b**2, c**2)
        if case == "isosceles":
            require(matrix.rank() == 2 and matrix.det() == 0, "isosceles split-conic rank")
        if case == "equilateral":
            require(matrix.rank() == 0 and matrix == sp.zeros(3), "equilateral zero curve matrix")
            same_projective(kiepert_perspector_from_squared(a**2, b**2, c**2, 1, 0),
                            (1, 1, 1), "equilateral t=infinity representative")


CHECKS = (
    ("B3-DM-45", check_45_derived_coordinates_and_perspectivity),
    ("B3-DM-46", check_46_independent_pedal_antipedal_and_rejections),
    ("B3-DM-47", check_47_isogonal_reflection_involution_and_exceptions),
    ("B3-DM-48", check_48_isotomic_midpoint_involution_and_steiner),
    ("B3-DM-49", check_49_brocard_circles_isogonal_relation_and_angles),
    ("B3-DM-50", check_50_brocard_circle_axis_and_point_circle),
    ("B3-DM-51", check_51_kiepert_concurrence_endpoints_and_infinity),
    ("B3-DM-52", check_52_kiepert_conic_classification_and_finite_instances),
)


def main() -> None:
    for identifier, check in CHECKS:
        check()
        print(f"PASS {identifier}")
    print("ALL B3-R5 DERIVED CONJUGACY AND PARAMETER CHECKS PASSED (8/8)")
    print("SCOPE: exact symbolic certificates and local finite computations only; no closure rating")


if __name__ == "__main__":
    main()
