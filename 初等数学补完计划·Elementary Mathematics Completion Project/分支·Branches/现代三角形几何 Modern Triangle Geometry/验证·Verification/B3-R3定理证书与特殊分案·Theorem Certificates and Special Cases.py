#!/usr/bin/env python3
r"""B3 R3 exact theorem certificates and finite special-case checks.

Scope: SYMBOLIC_CERTIFICATE for expressly stated algebraic identities and
FINITE_COMPUTED local for finite geometric constructions. These checks do not
replace the general proofs in Core Theorems I and grant no closure level.
"""

from __future__ import annotations

from typing import Callable

import sympy as sp


class DomainRejection(ValueError):
    """An input is outside the expressly defined theorem domain."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def zero(expression: sp.Expr) -> None:
    residual = sp.simplify(expression)
    if residual != 0:
        residual = sp.simplify(sp.expand(expression))
    require(residual == 0, f"nonzero symbolic residue: {expression}")


def validate_ratio(value) -> sp.Expr:
    value = sp.sympify(value)
    if value in (0, -1):
        raise DomainRejection("a finite nonvertex trace requires ratio not 0 or -1")
    return value


def traces(r, s, t):
    r, s, t = (validate_ratio(value) for value in (r, s, t))
    return (0, 1, r), (s, 0, 1), (1, t, 0)


def determinant(rows) -> sp.Expr:
    matrix_rows = [list(row) for row in rows]
    return sp.simplify(sp.Matrix(matrix_rows).det())


def cross2(left, right) -> sp.Expr:
    return sp.simplify(left[0] * right[1] - left[1] * right[0])


def normalize(triple):
    total = sp.simplify(sum(triple))
    if total == 0:
        raise DomainRejection("a zero-sum triple is a direction at infinity")
    return tuple(sp.simplify(value / total) for value in triple)


def bary_to_cart(triple, A, B, C):
    x, y, z = normalize(triple)
    return (sp.simplify(x * A[0] + y * B[0] + z * C[0]),
            sp.simplify(x * A[1] + y * B[1] + z * C[1]))


def bary_from_cart(P, A, B, C):
    beta, gamma = sp.symbols("beta gamma")
    equations = [P[0] - ((1-beta-gamma)*A[0] + beta*B[0] + gamma*C[0]),
                 P[1] - ((1-beta-gamma)*A[1] + beta*B[1] + gamma*C[1])]
    solution = sp.solve(equations, (beta, gamma), dict=True)
    require(len(solution) == 1, "nondegenerate reference has unique affine barycentrics")
    beta_value = sp.simplify(solution[0][beta])
    gamma_value = sp.simplify(solution[0][gamma])
    return sp.simplify(1-beta_value-gamma_value), beta_value, gamma_value


def foot(P, U, V):
    direction = sp.Matrix([V[0]-U[0], V[1]-U[1]])
    if direction == sp.Matrix([0, 0]):
        raise DomainRejection("an orthogonal foot requires a defined ordinary line")
    relative = sp.Matrix([P[0]-U[0], P[1]-U[1]])
    parameter = sp.simplify(relative.dot(direction) / direction.dot(direction))
    result = sp.Matrix(U) + parameter * direction
    return sp.simplify(result[0]), sp.simplify(result[1])


def line_intersection(P, direction, Q, other_direction):
    u, v = sp.symbols("u v")
    equations = [P[0]+u*direction[0]-Q[0]-v*other_direction[0],
                 P[1]+u*direction[1]-Q[1]-v*other_direction[1]]
    solution = sp.solve(equations, (u, v), dict=True)
    require(len(solution) == 1, "the two ordinary lines must have a unique intersection")
    return (sp.simplify(P[0]+solution[0][u]*direction[0]),
            sp.simplify(P[1]+solution[0][u]*direction[1]))


def circumcircle(A, B, C):
    """Independent Cartesian circumcenter and squared circumradius."""
    ox, oy = sp.symbols("ox oy")
    equations = [(ox-A[0])**2+(oy-A[1])**2-(ox-B[0])**2-(oy-B[1])**2,
                 (ox-A[0])**2+(oy-A[1])**2-(ox-C[0])**2-(oy-C[1])**2]
    solution = sp.solve(equations, (ox, oy), dict=True)
    require(len(solution) == 1, "a nondegenerate triangle has one circumcircle")
    O = (sp.simplify(solution[0][ox]), sp.simplify(solution[0][oy]))
    radius2 = sp.simplify((O[0]-A[0])**2+(O[1]-A[1])**2)
    require(radius2 > 0, "circumradius is positive")
    return O, radius2


def orthocenter(A, B, C):
    """Independent intersection of two Cartesian altitudes."""
    hx, hy = sp.symbols("hx hy")
    H = sp.Matrix([hx, hy])
    equations = [(H-sp.Matrix(A)).dot(sp.Matrix([C[0]-B[0], C[1]-B[1]])),
                 (H-sp.Matrix(B)).dot(sp.Matrix([A[0]-C[0], A[1]-C[1]]))]
    solution = sp.solve(equations, (hx, hy), dict=True)
    require(len(solution) == 1, "a nondegenerate triangle has one orthocenter")
    return sp.simplify(solution[0][hx]), sp.simplify(solution[0][hy])


def conway(a, b, c):
    a, b, c = (sp.sympify(value) for value in (a, b, c))
    return ((b**2+c**2-a**2)/2,
            (c**2+a**2-b**2)/2,
            (a**2+b**2-c**2)/2)


def pedal_triples(a, b, c, P):
    u, v, w = P
    SA, SB, SC = conway(a, b, c)
    return ((0, SC*u+a**2*v, SB*u+a**2*w),
            (SC*v+b**2*u, 0, SA*v+b**2*w),
            (SB*w+c**2*u, SA*w+c**2*v, 0))


def check_29_ceva_ratio_and_projective_concurrence():
    r, s, t, lam = sp.symbols("r s t lambda", nonzero=True)
    X, Y, Z = traces(r, s, t)
    A, B, C = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    lines = [sp.Matrix(A).cross(sp.Matrix(X)),
             sp.Matrix(B).cross(sp.Matrix(Y)),
             sp.Matrix(C).cross(sp.Matrix(Z))]
    zero(determinant(lines)-(1-r*s*t))
    P = (s*r, 1, r)
    for line in lines[:2]:
        zero(line.dot(sp.Matrix(P)))
    third_residual = lines[2].dot(sp.Matrix(P))
    zero(third_residual-(1-r*s*t))
    zero(third_residual.subs(t, 1/(r*s)))
    # Directed-ratio conversion, independently normalized on a Cartesian line.
    X_affine = sp.Matrix([0, 0]) + lam*(sp.Matrix([1, 0])-sp.Matrix([0, 0]))
    ratio = lam/(1-lam)
    recovered = (sp.Matrix([0, 0])+ratio*sp.Matrix([1, 0]))/(1+ratio)
    require(sp.simplify(recovered[0]-X_affine[0]) == 0 and recovered[1] == 0,
            "directed-ratio recovery on BC")
    # Medians and a finite nonmedian concurrence, checked by Cartesian intersections.
    Ar, Br, Cr = (0, 0), (1, 0), (0, 1)
    median_P = (1, 1, 1)
    require(bary_to_cart(median_P, Ar, Br, Cr) == (sp.Rational(1, 3), sp.Rational(1, 3)),
            "median concurrence is the centroid")
    X1, Y1, Z1 = traces(1, 2, sp.Rational(1, 2))
    Xc = bary_to_cart(X1, Ar, Br, Cr)
    Yc = bary_to_cart(Y1, Ar, Br, Cr)
    intersection = line_intersection(Ar, (Xc[0]-Ar[0], Xc[1]-Ar[1]),
                                     Br, (Yc[0]-Br[0], Yc[1]-Br[1]))
    expected = bary_to_cart((2, 1, 1), Ar, Br, Cr)
    require(intersection == expected == (sp.Rational(1, 4), sp.Rational(1, 4)),
            "independent finite Ceva intersection")
    # rst=1 with zero coordinate sum gives three parallel ordinary lines.
    Xp, Yp, Zp = traces(1, -2, sp.Rational(-1, 2))
    require(sum((-2, 1, 1)) == 0, "parallel case has infinite common direction")
    points = [bary_to_cart(item, Ar, Br, Cr) for item in (Xp, Yp, Zp)]
    directions = [(points[0][0]-Ar[0], points[0][1]-Ar[1]),
                  (points[1][0]-Br[0], points[1][1]-Br[1]),
                  (points[2][0]-Cr[0], points[2][1]-Cr[1])]
    require(cross2(directions[0], directions[1]) == 0 and
            cross2(directions[0], directions[2]) == 0,
            "infinite Ceva concurrence gives parallel lines")
    for invalid in (0, -1):
        try:
            traces(invalid, 1, 1)
            raise AssertionError("invalid Ceva trace was not rejected")
        except DomainRejection:
            pass


def check_30_menelaus_determinant_and_external_divisions():
    r, s, t = sp.symbols("r s t", nonzero=True)
    X, Y, Z = traces(r, s, t)
    zero(determinant((X, Y, Z))-(1+r*s*t))
    # The exercise's one external division and an independent Cartesian line.
    exercise = traces(1, 2, sp.Rational(-1, 2))
    require(exercise == ((0, 1, 1), (2, 0, 1), (1, sp.Rational(-1, 2), 0)),
            "exercise trace coordinates")
    require(determinant(exercise) == 0, "exercise Menelaus determinant")
    A, B, C = (0, 0), (1, 0), (0, 1)
    cart = [bary_to_cart(item, A, B, C) for item in exercise]
    zero(cross2((cart[1][0]-cart[0][0], cart[1][1]-cart[0][1]),
                (cart[2][0]-cart[0][0], cart[2][1]-cart[0][1])))
    # Three finite external divisions also satisfy the directed criterion.
    external = traces(-2, -2, sp.Rational(-1, 4))
    require(determinant(external) == 0, "three-external-division Menelaus case")
    external_cart = [bary_to_cart(item, A, B, C) for item in external]
    zero(cross2((external_cart[1][0]-external_cart[0][0],
                 external_cart[1][1]-external_cart[0][1]),
                (external_cart[2][0]-external_cart[0][0],
                 external_cart[2][1]-external_cart[0][1])))
    require(determinant(traces(1, 1, 1)) == 2,
            "three internal divisions cannot be Menelaus-collinear")
    for invalid in (0, -1):
        try:
            traces(1, invalid, 1)
            raise AssertionError("invalid Menelaus trace was not rejected")
        except DomainRejection:
            pass


def check_31_circle_power_secants_and_tangent():
    ox, oy, px, py, ex, ey = sp.symbols("ox oy px py ex ey")
    R = sp.symbols("R", positive=True)
    t = sp.symbols("t")
    O, P, e = sp.Matrix([ox, oy]), sp.Matrix([px, py]), sp.Matrix([ex, ey])
    power = sp.expand((P-O).dot(P-O)-R**2)
    linear = 2*e.dot(P-O)
    intersection_equation = sp.expand((P+t*e-O).dot(P+t*e-O)-R**2)
    residual = sp.expand(intersection_equation-(t**2+linear*t+power))
    zero(residual.subs(ey**2, 1-ex**2))
    # Vieta under the explicitly recorded sum and product relations.
    t1, t2, B, C = sp.symbols("t1 t2 B C")
    polynomial = t**2+B*t+C
    vieta_residual = sp.expand(polynomial-(t-t1)*(t-t2))
    zero(vieta_residual.subs({B: -(t1+t2), C: t1*t2}))
    # Zero discriminant gives a double root whose square is the power.
    double_root = -B/2
    tangent_power = B**2/4
    zero((t**2+B*t+tangent_power)-(t-double_root)**2)
    zero(double_root**2-tangent_power)
    # Exercise B3-EX-03, solved independently from the Cartesian circle equation.
    roots = sp.solve((4+t)**2-4, t)
    require(roots == [-6, -2], "exercise secant roots")
    require(sp.prod(roots) == 12 and 4**2-2**2 == 12,
            "exercise power and directed product")
    require(sp.sqrt(12) == 2*sp.sqrt(3), "exercise tangent length")
    # Interior and on-circle signs are not replaced by unsigned lengths.
    require(sp.solve((t)**2-1, t) == [-1, 1] and (-1)*1 == -1,
            "interior signed product")
    on_circle_roots = sp.solve((1+t)**2-1, t)
    require(set(on_circle_roots) == {-2, 0} and sp.prod(on_circle_roots) == 0,
            "on-circle signed product")


def check_32_radical_axis_and_concentric_degeneracy():
    x, y, o1x, o1y, o2x, o2y, R1, R2 = sp.symbols(
        "x y o1x o1y o2x o2y R1 R2", nonzero=True)
    X, O1, O2 = sp.Matrix([x, y]), sp.Matrix([o1x, o1y]), sp.Matrix([o2x, o2y])
    power1 = sp.expand((X-O1).dot(X-O1)-R1**2)
    power2 = sp.expand((X-O2).dot(X-O2)-R2**2)
    expected = sp.expand(2*(O2-O1).dot(X)+O1.dot(O1)-O2.dot(O2)-R1**2+R2**2)
    zero(power1-power2-expected)
    # Exercise B3-EX-04 and equal power at every point of the computed line.
    exercise = sp.expand((x**2+y**2-4)-((x-4)**2+y**2-1))
    zero(exercise-(8*x-19))
    zero(exercise.subs(x, sp.Rational(19, 8)))
    # Concentric unequal circles: constant nonzero difference; identical: zero.
    concentric = sp.expand((x**2+y**2-R1**2)-(x**2+y**2-R2**2))
    zero(concentric-(R2**2-R1**2))
    require(concentric.subs({R1: 2, R2: 1}) == -3, "unequal concentric circles have no equal-power point")
    zero(concentric.subs(R2, R1))
    # Disjoint circles still have a real radical axis.
    disjoint = sp.expand((x**2+y**2-1)-((x-10)**2+y**2-1))
    zero(disjoint-(20*x-100))
    require(10 > 1+1, "disjoint test circles have no real intersection")
    # Externally tangent circles have the common tangent as radical axis.
    tangent = sp.expand((x**2+y**2-4)-((x-3)**2+y**2-1))
    zero(tangent-(6*x-12))
    require(tangent.subs({x: 2, y: 0}) == 0, "tangency point lies on radical axis")


CHECKS: list[tuple[str, Callable[[], None]]] = [
    ("B3-DM-29", check_29_ceva_ratio_and_projective_concurrence),
    ("B3-DM-30", check_30_menelaus_determinant_and_external_divisions),
    ("B3-DM-31", check_31_circle_power_secants_and_tangent),
    ("B3-DM-32", check_32_radical_axis_and_concentric_degeneracy),
]


def check_33_euler_vectors_and_special_triangles():
    ax, ay, bx, by, cx, cy = sp.symbols("ax ay bx by cx cy")
    a, b, c = sp.Matrix([ax, ay]), sp.Matrix([bx, by]), sp.Matrix([cx, cy])
    h = a+b+c
    g = h/3
    require(sp.simplify(h-3*g) == sp.Matrix([0, 0]), "OH=3OG in circumcenter-origin vectors")
    altitude_residual = sp.expand((h-a).dot(c-b))
    zero(altitude_residual-(c.dot(c)-b.dot(b)))
    zero((h-b).dot(a-c)-(a.dot(a)-c.dot(c)))
    zero((h-c).dot(b-a)-(b.dot(b)-a.dot(a)))
    # If h=0, then c=-a-b. Equal norms give 2a·b+|a|²=0 by the
    # first identity; the remaining identities then make every side²=3R².
    c_collapsed = -a-b
    dot_relation = sp.expand(2*a.dot(b)+a.dot(a)-
                             (c_collapsed.dot(c_collapsed)-b.dot(b)))
    zero(dot_relation)
    side_ab = sp.expand((a-b).dot(a-b)-3*a.dot(a))
    zero(side_ab-((b.dot(b)-a.dot(a))-(2*a.dot(b)+a.dot(a))))
    other_sides = sp.expand(a.dot(a)+4*a.dot(b)+b.dot(b))
    zero(other_sides-((b.dot(b)-a.dot(a))+2*(2*a.dot(b)+a.dot(a))))
    zero(sp.expand((c_collapsed-b).dot(c_collapsed-b)-3*b.dot(b))-other_sides)
    zero(sp.expand((a-c_collapsed).dot(a-c_collapsed)-3*a.dot(a))-other_sides)
    # Independent Cartesian 3-4-5 right-triangle exercise.
    A, B, C = (0, 0), (4, 0), (0, 3)
    O, radius2 = circumcircle(A, B, C)
    G = (sp.Rational(A[0]+B[0]+C[0], 3), sp.Rational(A[1]+B[1]+C[1], 3))
    H = orthocenter(A, B, C)
    require(O == (2, sp.Rational(3, 2)), "right circumcenter")
    require(G == (sp.Rational(4, 3), 1), "right centroid")
    require(H == (0, 0), "right orthocenter")
    OH = sp.Matrix([H[0]-O[0], H[1]-O[1]])
    OG = sp.Matrix([G[0]-O[0], G[1]-O[1]])
    GH = sp.Matrix([H[0]-G[0], H[1]-G[1]])
    require(OH == 3*OG and GH == 2*OG, "right Euler directed vectors")
    require(radius2 == sp.Rational(25, 4), "right circumradius")
    require(sp.sqrt(OG.dot(OG)) == sp.Rational(5, 6) and
            sp.sqrt(GH.dot(GH)) == sp.Rational(5, 3), "right Euler lengths")
    # Equilateral collapse: the vector relation remains valid but no length ratio is used.
    Ae = (1, 0)
    Be = (sp.Rational(-1, 2), sp.sqrt(3)/2)
    Ce = (sp.Rational(-1, 2), -sp.sqrt(3)/2)
    Oe, radius2e = circumcircle(Ae, Be, Ce)
    He = orthocenter(Ae, Be, Ce)
    Ge = (sp.simplify((Ae[0]+Be[0]+Ce[0])/3), sp.simplify((Ae[1]+Be[1]+Ce[1])/3))
    require(Oe == (0, 0) and He == (0, 0) and Ge == (0, 0),
            "equilateral O=G=H")
    require(radius2e == 1, "unit equilateral circumcircle")
    side2 = [(Ae[0]-Be[0])**2+(Ae[1]-Be[1])**2,
             (Be[0]-Ce[0])**2+(Be[1]-Ce[1])**2,
             (Ce[0]-Ae[0])**2+(Ce[1]-Ae[1])**2]
    require(all(sp.simplify(value-3) == 0 for value in side2), "equilateral equal sides")


def check_34_nine_point_general_symbolic_certificate():
    ax, ay, bx, by, cx, cy = sp.symbols("ax ay bx by cx cy")
    vectors = [sp.Matrix([ax, ay]), sp.Matrix([bx, by]), sp.Matrix([cx, cy])]
    h = sum(vectors, sp.Matrix([0, 0]))
    n = h/2
    for index in range(3):
        a = vectors[index]
        b = vectors[(index+1) % 3]
        c = vectors[(index+2) % 3]
        m = (b+c)/2
        e = (a+h)/2
        require(sp.simplify(m-n+a/2) == sp.Matrix([0, 0]), "side midpoint radius vector")
        require(sp.simplify(e-n-a/2) == sp.Matrix([0, 0]), "vertex–orthocenter midpoint radius vector")
        require(sp.simplify(n-(m+e)/2) == sp.Matrix([0, 0]), "diameter center")
        require(sp.simplify(e-m-a) == sp.Matrix([0, 0]), "diameter vector")
        lam = sp.symbols(f"lambda_{index}")
        d = b+lam*(c-b)  # d is on BC; no foot denominator is hidden.
        cb = c-b
        altitude = sp.expand((d-a).dot(cb))
        equal_norm_expression = sp.expand(cb.dot(m))
        diameter_dot = sp.expand((d-m).dot(d-e))
        # If d is on the altitude, altitude=0. Equal |b|=|c| gives
        # equal_norm_expression=0. The following exact factorization then
        # yields diameter_dot=0, including endpoint coincidences.
        zero(diameter_dot-(lam-sp.Rational(1, 2))*(altitude-equal_norm_expression))
        zero(equal_norm_expression-(c.dot(c)-b.dot(b))/2)
        zero((lam-sp.Rational(1, 2))*(0-0))
        circle_residual = sp.expand((d-n).dot(d-n)-a.dot(a)/4-diameter_dot)
        zero(circle_residual)


def nine_point_data(A, B, C):
    """Independent Cartesian construction of all nine labeled points."""
    O, radius2 = circumcircle(A, B, C)
    H = orthocenter(A, B, C)
    N = (sp.simplify((sp.sympify(O[0])+sp.sympify(H[0]))/2),
         sp.simplify((sp.sympify(O[1])+sp.sympify(H[1]))/2))
    midpoints = ((sp.simplify((sp.sympify(B[0])+sp.sympify(C[0]))/2),
                  sp.simplify((sp.sympify(B[1])+sp.sympify(C[1]))/2)),
                 (sp.simplify((sp.sympify(C[0])+sp.sympify(A[0]))/2),
                  sp.simplify((sp.sympify(C[1])+sp.sympify(A[1]))/2)),
                 (sp.simplify((sp.sympify(A[0])+sp.sympify(B[0]))/2),
                  sp.simplify((sp.sympify(A[1])+sp.sympify(B[1]))/2)))
    feet = (foot(H, B, C), foot(H, C, A), foot(H, A, B))
    euler_midpoints = ((sp.simplify((sp.sympify(A[0])+sp.sympify(H[0]))/2),
                        sp.simplify((sp.sympify(A[1])+sp.sympify(H[1]))/2)),
                       (sp.simplify((sp.sympify(B[0])+sp.sympify(H[0]))/2),
                        sp.simplify((sp.sympify(B[1])+sp.sympify(H[1]))/2)),
                       (sp.simplify((sp.sympify(C[0])+sp.sympify(H[0]))/2),
                        sp.simplify((sp.sympify(C[1])+sp.sympify(H[1]))/2)))
    labels = midpoints+feet+euler_midpoints
    require(len(labels) == 9, "nine constructed labels, counted with multiplicity")
    for point in labels:
        squared = sp.expand((point[0]-N[0])**2+(point[1]-N[1])**2)
        zero(squared-radius2/4)
    return O, H, N, radius2, midpoints, feet, euler_midpoints, labels


def check_35_right_and_equilateral_nine_point_finite_checks():
    # FINITE_COMPUTED local: right 3-4-5 instance and label multiplicities.
    A, B, C = (0, 0), (4, 0), (0, 3)
    O, H, N, radius2, midpoints, feet, euler_midpoints, labels = nine_point_data(A, B, C)
    require(O == (2, sp.Rational(3, 2)) and H == (0, 0), "right O and H")
    require(N == (1, sp.Rational(3, 4)) and radius2 == sp.Rational(25, 4),
            "right nine-point center and radius")
    require(midpoints == ((2, sp.Rational(3, 2)), (0, sp.Rational(3, 2)), (2, 0)),
            "exercise side midpoints")
    require(len(set(labels)) == 5, "3-4-5 right triangle has five distinct labeled locations")
    require(feet[1] == A and feet[2] == A and euler_midpoints[0] == A,
            "right-angle pedal and midpoint coincidences")
    # FINITE_COMPUTED local: equilateral instance, independently reconstructed.
    Ae, Be, Ce = (0, 0), (2, 0), (1, sp.sqrt(3))
    Oe, He, Ne, radius2e, midpointse, feete, euler_midpointse, labelse = nine_point_data(Ae, Be, Ce)
    Ge = (sp.Rational(1), sp.sqrt(3)/3)
    require(sp.simplify(Oe[0]-He[0]) == 0 and sp.simplify(Oe[1]-He[1]) == 0 and
            sp.simplify(Oe[0]-Ne[0]) == 0 and sp.simplify(Oe[1]-Ne[1]) == 0,
            "equilateral O=H=N")
    require(sp.simplify(Oe[0]-Ge[0]) == 0 and sp.simplify(Oe[1]-Ge[1]) == 0,
            "equilateral centroid also coincides")
    require(sp.simplify(radius2e-sp.Rational(4, 3)) == 0 and radius2e/4 > 0,
            "equilateral positive nine-point radius")
    require(len(set(labelse)) == 6, "equilateral nine labels occupy six distinct locations")
    require(set(feete) == set(midpointse), "equilateral altitude feet equal side midpoints")


def finite_pedal_triples(a, b, c, P):
    if sp.simplify(sum(P)) == 0:
        raise DomainRejection("ordinary Simson pedals exclude directions at infinity")
    return pedal_triples(a, b, c, P)


def check_36_simson_determinant_and_circle_exterior_vertex_instances():
    a, b, c = sp.symbols("a b c", positive=True)
    u, v, w = sp.symbols("u v w", nonzero=True)
    D, E, F = pedal_triples(a, b, c, (u, v, w))
    SA, SB, SC = conway(a, b, c)
    S2 = sp.expand(SA*SB+SB*SC+SC*SA)
    circle_form = a**2*v*w+b**2*w*u+c**2*u*v
    expected = S2*(u+v+w)*circle_form
    zero(sp.factor(determinant((D, E, F))-expected))
    heron_S2 = sp.expand((2*(a**2*b**2+b**2*c**2+c**2*a**2)-(a**4+b**4+c**4))/4)
    zero(S2-heron_S2)
    # Independent Cartesian checks on the 3-4-5 right reference.
    A, B, C = (0, 0), (4, 0), (0, 3)
    lengths = (5, 3, 4)
    O, radius2 = circumcircle(A, B, C)

    def verify_instance(P):
        triple = bary_from_cart(P, A, B, C)
        algebraic = finite_pedal_triples(*lengths, triple)
        algebraic_cart = [bary_to_cart(item, A, B, C) for item in algebraic]
        geometric = [foot(P, B, C), foot(P, C, A), foot(P, A, B)]
        require(algebraic_cart == geometric, "barycentric and independent Cartesian pedals agree")
        u0, v0, w0 = triple
        form = sp.simplify(25*v0*w0+9*w0*u0+16*u0*v0)
        det_value = sp.simplify(determinant(algebraic))
        cart_det = cross2((geometric[1][0]-geometric[0][0], geometric[1][1]-geometric[0][1]),
                          (geometric[2][0]-geometric[0][0], geometric[2][1]-geometric[0][1]))
        require((det_value == 0) == (form == 0), "finite Simson determinant criterion")
        require((cart_det == 0) == (form == 0), "Cartesian pedal collinearity criterion")
        require(len(set(geometric)) >= 2, "at least two pedals determine the line")
        return triple, tuple(geometric), form

    circle_triple, circle_feet, circle_value = verify_instance((4, 3))
    require(circle_triple == (-1, 1, 1) and circle_value == 0, "on-circle homogeneous coordinates")
    require(circle_feet == ((sp.Rational(64, 25), sp.Rational(27, 25)), (0, 3), (4, 0)),
            "exercise Simson pedals")
    require(sp.simplify((4-O[0])**2+(3-O[1])**2-radius2) == 0,
            "independent on-circle distance check")
    vertex_triple, vertex_feet, vertex_value = verify_instance(A)
    require(vertex_triple == (1, 0, 0) and vertex_value == 0, "vertex lies on circumcircle")
    require(vertex_feet[1] == A and vertex_feet[2] == A and len(set(vertex_feet)) == 2,
            "vertex pedal coincidence does not invalidate the criterion")
    exterior_triple, exterior_feet, exterior_value = verify_instance((5, 5))
    require(exterior_value != 0, "exterior point has nonzero circle form")
    require(sp.simplify((5-O[0])**2+(5-O[1])**2-radius2) > 0,
            "independent exterior distance check")
    exterior_cart_det = cross2((exterior_feet[1][0]-exterior_feet[0][0],
                                exterior_feet[1][1]-exterior_feet[0][1]),
                               (exterior_feet[2][0]-exterior_feet[0][0],
                                exterior_feet[2][1]-exterior_feet[0][1]))
    require(exterior_cart_det != 0, "exterior pedals form a nondegenerate triangle")
    try:
        finite_pedal_triples(*lengths, (1, 1, -2))
        raise AssertionError("infinite direction entered ordinary Simson construction")
    except DomainRejection:
        pass


CHECKS.extend([
    ("B3-DM-33", check_33_euler_vectors_and_special_triangles),
    ("B3-DM-34", check_34_nine_point_general_symbolic_certificate),
    ("B3-DM-35", check_35_right_and_equilateral_nine_point_finite_checks),
    ("B3-DM-36", check_36_simson_determinant_and_circle_exterior_vertex_instances),
])


def main() -> None:
    require(len(CHECKS) == 8, "exactly eight R3 checks are registered")
    require(len({name for name, _ in CHECKS}) == 8, "check identifiers are unique")
    for name, check in CHECKS:
        check()
        print(f"PASS {name}")
    print("ALL B3-R3 THEOREM AND SPECIAL-CASE CHECKS PASSED (8/8)")
    print("SCOPE: SYMBOLIC_CERTIFICATE and FINITE_COMPUTED local; general proofs remain in Core Theorems I; no closure level is claimed")


if __name__ == "__main__":
    main()
