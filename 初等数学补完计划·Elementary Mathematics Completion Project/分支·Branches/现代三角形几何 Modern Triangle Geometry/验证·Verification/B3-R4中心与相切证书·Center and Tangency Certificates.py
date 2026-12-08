#!/usr/bin/env python3
r"""B3 R4 exact center, pedal and Feuerbach certificates.

Scope: SYMBOLIC_CERTIFICATE for expressly stated algebraic identities and
FINITE_COMPUTED local for finite independent constructions. These checks do
not replace the general proofs in Core Theorems II and grant no closure level.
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


def dist2(P, Q):
    return sp.simplify(dot(sub(P, Q), sub(P, Q)))


def cross2(P, Q):
    return sp.simplify(P[0] * Q[1] - P[1] * Q[0])


def unit(P):
    norm2 = sp.simplify(dot(P, P))
    if norm2 == 0:
        raise DomainRejection("a zero vector has no unit direction")
    return scale(1 / sp.sqrt(norm2), P)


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


def line_intersection(P, direction, Q, other_direction):
    if sp.simplify(cross2(direction, other_direction)) == 0:
        raise DomainRejection("parallel or undefined lines have no unique finite intersection")
    u, v = sp.symbols("u v")
    equations = [P[i] + u * direction[i] - Q[i] - v * other_direction[i] for i in range(2)]
    solution = sp.solve(equations, (u, v), dict=True)
    require(len(solution) == 1, "the two ordinary lines must have a unique intersection")
    return tuple(sp.simplify(P[i] + solution[0][u] * direction[i]) for i in range(2))


def foot(P, U, V):
    direction = sub(V, U)
    if sp.simplify(dot(direction, direction)) == 0:
        raise DomainRejection("an orthogonal foot requires a defined ordinary line")
    parameter = sp.simplify(dot(sub(P, U), direction) / dot(direction, direction))
    return add(U, scale(parameter, direction))


def distance2_to_line(P, U, V):
    direction = sub(V, U)
    denominator = sp.simplify(dot(direction, direction))
    if denominator == 0:
        raise DomainRejection("distance to an undefined line")
    return sp.simplify(cross2(sub(P, U), direction) ** 2 / denominator)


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


def internal_bisector_direction(P, Q, R):
    """Internal bisector at Q in triangle PQR."""
    return add(unit(sub(P, Q)), unit(sub(R, Q)))


def external_bisector_direction(P, Q, R):
    """External bisector at Q in triangle PQR."""
    return sub(unit(sub(P, Q)), unit(sub(R, Q)))


def incenter_cart(A, B, C):
    first = internal_bisector_direction(B, A, C)
    second = internal_bisector_direction(A, B, C)
    return line_intersection(A, first, B, second)


def excenter_cart(A, B, C, label):
    if label == "a":
        return line_intersection(A, internal_bisector_direction(B, A, C),
                                 B, external_bisector_direction(A, B, C))
    if label == "b":
        return line_intersection(B, internal_bisector_direction(A, B, C),
                                 A, external_bisector_direction(B, A, C))
    if label == "c":
        return line_intersection(C, internal_bisector_direction(A, C, B),
                                 A, external_bisector_direction(B, A, C))
    raise DomainRejection("unknown excenter label")


def conway(a, b, c):
    a, b, c = (sp.sympify(value) for value in (a, b, c))
    return ((b**2+c**2-a**2)/2,
            (c**2+a**2-b**2)/2,
            (a**2+b**2-c**2)/2)


def validate_triangle(a, b, c):
    a, b, c = (sp.sympify(value) for value in (a, b, c))
    if a <= 0 or b <= 0 or c <= 0 or not (a < b+c and b < c+a and c < a+b):
        raise DomainRejection("positive side lengths and strict triangle inequalities required")
    return a, b, c


def side_data(A, B, C):
    a = sp.sqrt(dist2(B, C))
    b = sp.sqrt(dist2(C, A))
    c = sp.sqrt(dist2(A, B))
    area = sp.simplify(cross2(sub(B, A), sub(C, A)) / 2)
    require(area != 0, "nondegenerate positively oriented finite reference required")
    return sp.simplify(a), sp.simplify(b), sp.simplify(c), sp.simplify(area)


def center_functions(a, b, c):
    a, b, c = (sp.sympify(value) for value in (a, b, c))
    sigma = (a+b+c)/2
    SA, SB, SC = conway(a, b, c)
    S2 = sp.expand(SA*SB+SB*SC+SC*SA)
    return {
        "G": (sp.Integer(1), 0),
        "I": (a, 1),
        "O": (a**2*SA, 4),
        "H": (SB*SC, 4),
        "N": (S2+SB*SC, 4),
        "Sp": (b+c, 1),
        "Ge": (1/(sigma-a), -1),
        "Na": (sigma-a, 1),
        "K": (a**2, 2),
        "F": ((sigma-a)*(b-c)**2, 3),
    }


def center_triples(a, b, c):
    a, b, c = (sp.sympify(value) for value in (a, b, c))
    sigma = (a+b+c)/2
    SA, SB, SC = conway(a, b, c)
    S2 = sp.expand(SA*SB+SB*SC+SC*SA)
    return {
        "G": (sp.Integer(1), sp.Integer(1), sp.Integer(1)),
        "I": (a, b, c),
        "O": (a**2*SA, b**2*SB, c**2*SC),
        "H": (SB*SC, SC*SA, SA*SB),
        "N": (S2+SB*SC, S2+SC*SA, S2+SA*SB),
        "Sp": (b+c, c+a, a+b),
        "Ge": (1/(sigma-a), 1/(sigma-b), 1/(sigma-c)),
        "Na": (sigma-a, sigma-b, sigma-c),
        "K": (a**2, b**2, c**2),
        "F": ((sigma-a)*(b-c)**2, (sigma-b)*(c-a)**2, (sigma-c)*(a-b)**2),
        "Ia": (-a, b, c),
        "Ib": (a, -b, c),
        "Ic": (a, b, -c),
    }


def feuerbach_point_triple(a, b, c):
    a, b, c = validate_triangle(a, b, c)
    triple = center_triples(a, b, c)["F"]
    if all(sp.simplify(value) == 0 for value in triple):
        raise DomainRejection("equilateral input has no unique Feuerbach point")
    normalize(triple)
    return triple


@lru_cache(maxsize=None)
def independent_geometry(A, B, C):
    a, b, c, area = side_data(A, B, C)
    I = incenter_cart(A, B, C)
    O, R2 = circumcircle(A, B, C)
    H = orthocenter(A, B, C)
    N = midpoint(O, H)
    G = scale(sp.Rational(1, 3), add(add(A, B), C))
    D, E, F = midpoint(B, C), midpoint(C, A), midpoint(A, B)
    Sp = incenter_cart(D, E, F)
    excenters = {label: excenter_cart(A, B, C, label) for label in "abc"}
    return {"a": a, "b": b, "c": c, "area": area, "I": I, "O": O,
            "R2": R2, "H": H, "N": N, "G": G, "Sp": Sp,
            "midpoints": (D, E, F), "excenters": excenters}


TRIANGLES = {
    "general": ((sp.Integer(0), sp.Integer(0)), (sp.Integer(4), sp.Integer(0)), (sp.Integer(1), sp.Integer(3))),
    "isosceles": ((sp.Integer(0), sp.Integer(2)), (sp.Integer(-1), sp.Integer(0)), (sp.Integer(1), sp.Integer(0))),
    "equilateral": ((sp.Integer(0), sp.sqrt(3)), (sp.Integer(-1), sp.Integer(0)), (sp.Integer(1), sp.Integer(0))),
    "right": ((sp.Integer(0), sp.Integer(0)), (sp.Integer(4), sp.Integer(0)), (sp.Integer(0), sp.Integer(3))),
}


def check_37_center_functions_and_classical_centers():
    a, b, c, lam = sp.symbols("a b c lambda", positive=True)
    for name, (function, degree) in center_functions(a, b, c).items():
        mirrored = center_functions(a, c, b)[name][0]
        scaled = center_functions(lam*a, lam*b, lam*c)[name][0]
        zero(function-mirrored)
        zero(scaled-lam**degree*function)
    sigma = (a+b+c)/2
    SA, SB, SC = conway(a, b, c)
    S2 = sp.expand(SA*SB+SB*SC+SC*SA)
    triples = center_triples(a, b, c)
    zero(sum(triples["G"])-3)
    zero(sum(triples["I"])-2*sigma)
    zero(sum(triples["O"])-2*S2)
    zero(sum(triples["H"])-S2)
    zero(sum(triples["N"])-4*S2)
    zero(sum(triples["Sp"])-4*sigma)
    zero(sum(triples["Na"])-sigma)
    zero(sum(triples["K"])-(a**2+b**2+c**2))
    zero(sum(triples["F"])-(a*b*c-8*(sigma-a)*(sigma-b)*(sigma-c)))
    for case, (A, B, C) in TRIANGLES.items():
        data = independent_geometry(A, B, C)
        triples = center_triples(data["a"], data["b"], data["c"])
        for name in ("G", "I", "O", "H", "N", "Sp"):
            expected = bary_to_cart(triples[name], A, B, C)
            require(same_point(expected, data[name]), f"{case}: independent {name} construction")
        if case == "right":
            require(triples["O"][0] == 0 and triples["H"][1:] == (0, 0),
                    "right-triangle zero-coordinate pattern")
        if case == "equilateral":
            require(all(value == 0 for value in triples["F"]),
                    "equilateral Feuerbach representative must vanish")
    try:
        validate_triangle(1, 1, 2)
        raise AssertionError("degenerate triangle was not rejected")
    except DomainRejection:
        pass


def gergonne_traces(a, b, c):
    sigma = (a+b+c)/2
    return ((0, sigma-c, sigma-b),
            (sigma-c, 0, sigma-a),
            (sigma-b, sigma-a, 0))


def nagel_traces(a, b, c):
    sigma = (a+b+c)/2
    return ((0, sigma-b, sigma-c),
            (sigma-a, 0, sigma-c),
            (sigma-a, sigma-b, 0))


def check_38_gergonne_symbolic_contacts_and_ceva():
    x, y, z = sp.symbols("x y z", positive=True)
    a, b, c = y+z, z+x, x+y
    sigma = x+y+z
    X, Y, Z = gergonne_traces(a, b, c)
    product = ((sigma-b)/(sigma-c))*((sigma-c)/(sigma-a))*((sigma-a)/(sigma-b))
    zero(product-1)
    Ge = center_triples(a, b, c)["Ge"]
    for actual, trace in zip((X, Y, Z), ((0, Ge[1], Ge[2]), (Ge[0], 0, Ge[2]), (Ge[0], Ge[1], 0))):
        same_projective(actual, trace, "Gergonne trace mismatch")
    zero(sum(Ge)-(x*y+y*z+z*x)/(x*y*z))
    require(sigma-a == x and sigma-b == y and sigma-c == z,
            "positive Heron parameters must match tangent lengths")


def check_39_gergonne_independent_special_cases():
    for case, (A, B, C) in TRIANGLES.items():
        data = independent_geometry(A, B, C)
        a, b, c = data["a"], data["b"], data["c"]
        I = data["I"]
        contacts = (foot(I, B, C), foot(I, C, A), foot(I, A, B))
        Ge = line_intersection(A, sub(contacts[0], A), B, sub(contacts[1], B))
        zero(cross2(sub(Ge, C), sub(contacts[2], C)))
        expected = bary_to_cart(center_triples(a, b, c)["Ge"], A, B, C)
        require(same_point(Ge, expected), f"{case}: independent Gergonne construction")
        if case == "right":
            require(same_point(Ge, (sp.Rational(8, 11), sp.Rational(9, 11))),
                    "Gergonne exercise answer")
        if case == "equilateral":
            require(same_point(Ge, data["G"]), "equilateral conditional coincidence")
        if case == "isosceles":
            zero(Ge[0])


def check_40_nagel_symbolic_and_independent_cases():
    x, y, z = sp.symbols("x y z", positive=True)
    a, b, c = y+z, z+x, x+y
    sigma = x+y+z
    traces = nagel_traces(a, b, c)
    product = ((sigma-c)/(sigma-b))*((sigma-a)/(sigma-c))*((sigma-b)/(sigma-a))
    zero(product-1)
    Na = center_triples(a, b, c)["Na"]
    for actual, trace in zip(traces, ((0, Na[1], Na[2]), (Na[0], 0, Na[2]), (Na[0], Na[1], 0))):
        same_projective(actual, trace, "Nagel trace mismatch")
    zero(sum(Na)-sigma)
    for case, (A, B, C) in TRIANGLES.items():
        data = independent_geometry(A, B, C)
        a, b, c = data["a"], data["b"], data["c"]
        Ia, Ib, Ic = (data["excenters"][label] for label in "abc")
        contacts = (foot(Ia, B, C), foot(Ib, C, A), foot(Ic, A, B))
        Na_cart = line_intersection(A, sub(contacts[0], A), B, sub(contacts[1], B))
        zero(cross2(sub(Na_cart, C), sub(contacts[2], C)))
        expected = bary_to_cart(center_triples(a, b, c)["Na"], A, B, C)
        require(same_point(Na_cart, expected), f"{case}: independent Nagel construction")
        for label, excenter, triple, U, V in (
                ("a", Ia, center_triples(a, b, c)["Ia"], B, C),
                ("b", Ib, center_triples(a, b, c)["Ib"], C, A),
                ("c", Ic, center_triples(a, b, c)["Ic"], A, B)):
            require(same_point(excenter, bary_to_cart(triple, A, B, C)),
                    f"{case}: independent {label}-excenter")
            contact = contacts["abc".index(label)]
            zero(dist2(excenter, contact)-distance2_to_line(excenter, U, V))
        if case == "right":
            require(same_point(Na_cart, (sp.Integer(2), sp.Integer(1))), "Nagel exercise answer")
        if case == "equilateral":
            require(same_point(Na_cart, data["G"]), "equilateral Nagel coincidence")
        if case == "isosceles":
            zero(Na_cart[0])


def reflect_direction(direction, axis):
    denominator = sp.simplify(dot(axis, axis))
    if denominator == 0:
        raise DomainRejection("reflection requires a defined axis")
    return sub(scale(2*dot(direction, axis)/denominator, axis), direction)


def symmedian_trace(A, B, C):
    median = sub(midpoint(B, C), A)
    axis = internal_bisector_direction(B, A, C)
    reflected = reflect_direction(median, axis)
    return line_intersection(A, reflected, B, sub(C, B))


def pedal_triples(a, b, c, P):
    u, v, w = P
    SA, SB, SC = conway(a, b, c)
    return ((0, SC*u+a**2*v, SB*u+a**2*w),
            (SC*v+b**2*u, 0, SA*v+b**2*w),
            (SB*w+c**2*u, SA*w+c**2*v, 0))


def pedal_centroid_system(a, b, c, P):
    u, v, w = P
    SA, SB, SC = conway(a, b, c)
    return (-u+SC*v/b**2+SB*w/c**2,
            SC*u/a**2-v+SA*w/c**2,
            SB*u/a**2+SA*v/b**2-w)


def check_41_symmedian_ratio_and_reflection():
    a, b, c = sp.symbols("a b c", positive=True)
    K = center_triples(a, b, c)["K"]
    traces = ((0, b**2, c**2), (a**2, 0, c**2), (a**2, b**2, 0))
    zero((c**2/b**2)*(a**2/c**2)*(b**2/a**2)-1)
    for actual, trace in zip(traces, ((0, K[1], K[2]), (K[0], 0, K[2]), (K[0], K[1], 0))):
        same_projective(actual, trace, "symmedian trace mismatch")
    for case, (A, B, C) in TRIANGLES.items():
        data = independent_geometry(A, B, C)
        a, b, c = data["a"], data["b"], data["c"]
        Ka, Kb, Kc = symmedian_trace(A, B, C), symmedian_trace(B, C, A), symmedian_trace(C, A, B)
        K_cart = line_intersection(A, sub(Ka, A), B, sub(Kb, B))
        zero(cross2(sub(K_cart, C), sub(Kc, C)))
        expected = bary_to_cart(center_triples(a, b, c)["K"], A, B, C)
        require(same_point(K_cart, expected), f"{case}: reflected-median Lemoine construction")
        zero(dist2(B, Ka)/dist2(Ka, C)-c**4/b**4)
        if case == "equilateral":
            require(same_point(K_cart, data["G"]), "equilateral symmedians are medians")
        if case == "isosceles":
            zero(K_cart[0])


def check_42_pedal_centroid_rank_and_independent_cases():
    a, b, c, u, v, w = sp.symbols("a b c u v w", nonzero=True)
    SA, SB, SC = conway(a, b, c)
    S2 = sp.expand(SA*SB+SB*SC+SC*SA)
    D, E, F = pedal_triples(a, b, c, (u, v, w))
    zero(sum(D)-a**2*(u+v+w))
    zero(sum(E)-b**2*(u+v+w))
    zero(sum(F)-c**2*(u+v+w))
    system = pedal_centroid_system(a, b, c, (u, v, w))
    matrix = sp.Matrix([[sp.expand(sp.diff(equation, variable)) for variable in (u, v, w)]
                        for equation in system])
    zero(matrix.det())
    minor = sp.simplify(matrix[:2, :2].det())
    zero(minor-S2/(a**2*b**2))
    for residual in pedal_centroid_system(a, b, c, (a**2, b**2, c**2)):
        zero(residual)
    for case, (A, B, C) in TRIANGLES.items():
        data = independent_geometry(A, B, C)
        a, b, c = data["a"], data["b"], data["c"]
        K_cart = bary_to_cart(center_triples(a, b, c)["K"], A, B, C)
        pedals = (foot(K_cart, B, C), foot(K_cart, C, A), foot(K_cart, A, B))
        centroid = scale(sp.Rational(1, 3), add(add(*pedals[:2]), pedals[2]))
        require(same_point(K_cart, centroid), f"{case}: independent pedal centroid")
        G_pedals = (foot(data["G"], B, C), foot(data["G"], C, A), foot(data["G"], A, B))
        G_centroid = scale(sp.Rational(1, 3), add(add(*G_pedals[:2]), G_pedals[2]))
        if case == "equilateral":
            require(same_point(data["G"], G_centroid), "equilateral centroid pedal property")
        else:
            require(any(sp.simplify(G_centroid[i]-data["G"][i]) != 0 for i in range(2)),
                    f"{case}: non-Lemoine centroid must fail pedal-centroid property")


def check_43_feuerbach_symbolic_distance_and_contact_identities():
    x, y, z = sp.symbols("x y z", positive=True)
    a, b, c = y+z, z+x, x+y
    sigma = x+y+z
    D2 = sigma*x*y*z
    R2 = a**2*b**2*c**2/(16*D2)
    Q = a**2+b**2+c**2

    def NP2(xb, yb, zb):
        return ((R2+Q)/4-(a**2*xb+b**2*yb+c**2*zb)/2
                -(a**2*yb*zb+b**2*zb*xb+c**2*xb*yb))

    IN2 = NP2(a/(2*sigma), b/(2*sigma), c/(2*sigma))
    target_IN2 = R2/4-a*b*c/(4*sigma)+D2/sigma**2
    zero(IN2-target_IN2)
    t = x
    IaN2 = NP2(-a/(2*t), b/(2*t), c/(2*t))
    target_IaN2 = R2/4+a*b*c/(4*t)+D2/t**2
    zero(IaN2-target_IaN2)
    zero(4*(sigma-a)*(sigma-b)*(sigma-c)
         -(sigma*Q-(a**3+b**3+c**3)-a*b*c))
    zero(4*sigma*(sigma-b)*(sigma-c)
         -(t*Q+a**3-b**3-c**3+a*b*c))
    zero(a*b*c-8*x*y*z-(x*(y-z)**2+y*(z-x)**2+z*(x-y)**2))

    triples = center_triples(a, b, c)
    Nraw, Iraw, Fraw = triples["N"], triples["I"], triples["F"]
    for i in range(3):
        zero(Nraw[i]-a*b*c*Iraw[i]+2*sigma*Fraw[i])
    zero(sum(Nraw)-16*D2)
    zero(sum(Iraw)-2*sigma)
    zero(sum(Fraw)-(a*b*c-8*x*y*z))
    Delta = sp.symbols("Delta", positive=True)
    rho = a*b*c/(8*Delta)
    r = Delta/sigma
    for i in range(3):
        zero(rho*Iraw[i]/(2*sigma)-r*Nraw[i]/(16*Delta**2)-Fraw[i]/(8*Delta))
    residual = sp.simplify(8*Delta*sigma*(rho-r-sum(Fraw)/(8*Delta)))
    zero(residual.subs(Delta**2, D2))
    require(all(sp.simplify(value.subs({x: 1, y: 1, z: 1})) == 0 for value in Fraw),
            "equilateral substitution must annihilate the Feuerbach representative")


def check_44_feuerbach_independent_special_cases_and_rejections():
    for case, (A, B, C) in TRIANGLES.items():
        data = independent_geometry(A, B, C)
        a, b, c = data["a"], data["b"], data["c"]
        I, N = data["I"], data["N"]
        R = sp.sqrt(data["R2"])
        rho = R/2
        r = sp.sqrt(distance2_to_line(I, B, C))
        zero(dist2(I, N)-(rho-r)**2)
        excenter_data = (("a", B, C), ("b", C, A), ("c", A, B))
        for label, U, V in excenter_data:
            E = data["excenters"][label]
            radius = sp.sqrt(distance2_to_line(E, U, V))
            zero(dist2(E, N)-(rho+radius)**2)
            contact = scale(1/(rho+radius), add(scale(radius, N), scale(rho, E)))
            zero(dist2(contact, N)-rho**2)
            zero(dist2(contact, E)-radius**2)
        if case != "equilateral":
            Ftriple = feuerbach_point_triple(a, b, c)
            F = bary_to_cart(Ftriple, A, B, C)
            geometric = add(N, scale(rho/(rho-r), sub(I, N)))
            require(same_point(F, geometric), f"{case}: Feuerbach section formula")
            zero(dist2(F, I)-r**2)
            zero(dist2(F, N)-rho**2)
            if case == "right":
                same_projective(Ftriple, (1, 3, 8), "Feuerbach exercise triple")
                require(same_point(F, (sp.Integer(1), sp.Integer(2))), "Feuerbach exercise point")
            if case == "isosceles":
                same_projective(Ftriple, (0, 1, 1), "isosceles Feuerbach midpoint")
                require(same_point(F, midpoint(B, C)), "isosceles Feuerbach Cartesian midpoint")
        else:
            require(same_point(I, N), "equilateral incircle and nine-point center coincide")
            zero(rho-r)
            try:
                feuerbach_point_triple(a, b, c)
                raise AssertionError("equilateral zero triple was not rejected")
            except DomainRejection:
                pass
    for sides in ((1, 1, 2), (0, 1, 1)):
        try:
            feuerbach_point_triple(*sides)
            raise AssertionError("invalid triangle was not rejected")
        except DomainRejection:
            pass


CHECKS = (
    ("B3-DM-37", check_37_center_functions_and_classical_centers),
    ("B3-DM-38", check_38_gergonne_symbolic_contacts_and_ceva),
    ("B3-DM-39", check_39_gergonne_independent_special_cases),
    ("B3-DM-40", check_40_nagel_symbolic_and_independent_cases),
    ("B3-DM-41", check_41_symmedian_ratio_and_reflection),
    ("B3-DM-42", check_42_pedal_centroid_rank_and_independent_cases),
    ("B3-DM-43", check_43_feuerbach_symbolic_distance_and_contact_identities),
    ("B3-DM-44", check_44_feuerbach_independent_special_cases_and_rejections),
)


def main():
    for identifier, check in CHECKS:
        check()
        print(f"PASS {identifier}")
    print(f"ALL B3-R4 CENTER AND TANGENCY CHECKS PASSED ({len(CHECKS)}/{len(CHECKS)})")
    print("SCOPE: SYMBOLIC_CERTIFICATE and FINITE_COMPUTED local; general proofs remain in Core Theorems II; no closure level is claimed")


if __name__ == "__main__":
    main()
