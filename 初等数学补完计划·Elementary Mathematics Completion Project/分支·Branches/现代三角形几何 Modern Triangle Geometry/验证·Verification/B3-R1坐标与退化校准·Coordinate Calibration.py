#!/usr/bin/env python3
"""B3 R1 exact coordinate and degeneracy calibration.

This program checks finite instances only. It does not prove general coordinate
Theorems and does not constitute external independent review.
"""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


class DomainRejection(ValueError):
    """An input is outside the expressly frozen domain."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def vec(x, y):
    return sp.Matrix([sp.sympify(x), sp.sympify(y)])


def simplify_expr(value):
    return sp.simplify(sp.expand(value))


def same_scalar(left, right) -> bool:
    return simplify_expr(left - right) == 0


def same_point(left, right) -> bool:
    return all(same_scalar(left[i], right[i]) for i in range(2))


def validate_triple(triple):
    require(len(triple) == 3, "a homogeneous triple must have three entries")
    triple = tuple(sp.sympify(value) for value in triple)
    if all(value == 0 for value in triple):
        raise DomainRejection("the zero triple is not a homogeneous coordinate")
    return triple


def normalize(triple, A, B, C):
    x, y, z = validate_triple(triple)
    total = simplify_expr(x + y + z)
    if total == 0:
        raise DomainRejection("zero coordinate sum has no affine normalization")
    return sp.simplify((x * A + y * B + z * C) / total)


def direction(triple, A, B, C):
    x, y, z = validate_triple(triple)
    return sp.simplify(x * A + y * B + z * C)


def cartesian_to_barycentric(P, A, B, C):
    matrix = sp.Matrix([
        [A[0], B[0], C[0]],
        [A[1], B[1], C[1]],
        [1, 1, 1],
    ])
    require(matrix.det() != 0, "the Cartesian reference triangle is degenerate")
    return tuple(sp.simplify(value) for value in matrix.LUsolve(P.col_join(sp.Matrix([1]))))


def same_projective_triple(left, right) -> bool:
    left = validate_triple(left)
    right = validate_triple(right)
    return simplify_expr(sp.Matrix(left).cross(sp.Matrix(right))) == sp.zeros(3, 1)


def det3(rows):
    return simplify_expr(sp.Matrix(rows).det())


def distance(P, Q):
    return sp.sqrt(simplify_expr((P - Q).dot(P - Q)))


def side_lengths(A, B, C):
    return distance(B, C), distance(C, A), distance(A, B)


def conway(A, B, C):
    a, b, c = side_lengths(A, B, C)
    return (
        simplify_expr((b**2 + c**2 - a**2) / 2),
        simplify_expr((c**2 + a**2 - b**2) / 2),
        simplify_expr((a**2 + b**2 - c**2) / 2),
    )


def line_through(P, Q):
    require(not same_point(P, Q), "a line requires two distinct points")
    return sp.Matrix([P[0], P[1], 1]).cross(sp.Matrix([Q[0], Q[1], 1]))


def line_with_normal(P, normal):
    require(normal != sp.zeros(2, 1), "a line normal must be nonzero")
    return sp.Matrix([normal[0], normal[1], -normal.dot(P)])


def intersect_lines(line1, line2):
    homogeneous = sp.simplify(line1.cross(line2))
    if homogeneous[2] == 0:
        raise DomainRejection("the two Cartesian lines do not have a finite intersection")
    return sp.simplify(sp.Matrix([homogeneous[0], homogeneous[1]]) / homogeneous[2])


def perpendicular_bisector(P, Q):
    return line_with_normal((P + Q) / 2, Q - P)


def altitude(P, Q, R):
    """Line through P perpendicular to QR."""
    return line_with_normal(P, R - Q)


def internal_bisector(P, Q, R):
    """Internal angle bisector at P of angle QPR."""
    unit_q = (Q - P) / distance(P, Q)
    unit_r = (R - P) / distance(P, R)
    bisector_direction = sp.simplify(unit_q + unit_r)
    require(bisector_direction != sp.zeros(2, 1), "angle bisector direction vanished")
    normal = sp.Matrix([-bisector_direction[1], bisector_direction[0]])
    return line_with_normal(P, normal)


def circumcenter(A, B, C):
    return intersect_lines(perpendicular_bisector(A, B), perpendicular_bisector(B, C))


def orthocenter(A, B, C):
    return intersect_lines(altitude(A, B, C), altitude(B, C, A))


def incenter_by_bisectors(A, B, C):
    return intersect_lines(internal_bisector(A, B, C), internal_bisector(B, C, A))


def centroid(A, B, C):
    return sp.simplify((A + B + C) / 3)


def trilinear_to_barycentric(triple, sides):
    x, y, z = validate_triple(triple)
    a, b, c = sides
    if any(side == 0 for side in sides):
        raise DomainRejection("side lengths must be nonzero")
    return validate_triple((a * x, b * y, c * z))


def reciprocal_triple(triple):
    triple = validate_triple(triple)
    if any(value == 0 for value in triple):
        raise DomainRejection("reciprocal coordinates have a zero denominator")
    return tuple(1 / value for value in triple)


def trigonometric_orthocenter(angle_a, angle_b, angle_c):
    angles = (angle_a, angle_b, angle_c)
    if any(sp.cos(angle) == 0 for angle in angles):
        raise DomainRejection("tan(angle) is undefined at a right angle")
    return validate_triple(tuple(sp.tan(angle) for angle in angles))


def expect_rejection(function, *args):
    try:
        function(*args)
    except DomainRejection:
        return True
    raise AssertionError("an expected DomainRejection did not occur")


class Ledger:
    def __init__(self):
        self.records = []

    def passed(self, test_id, detail):
        self.records.append({"id": test_id, "status": "PASS", "detail": detail})
        print(f"PASS {test_id} | {detail}")


def main():
    ledger = Ledger()
    A = vec(0, 0)
    B = vec(4, 0)
    C = vec(1, 3)

    # B3-DM-01: direct homogeneous arithmetic versus independent Cartesian inversion.
    P = normalize((1, 2, 3), A, B, C)
    require(same_point(P, (A + 2 * B + 3 * C) / 6), "DM-01 normalization mismatch")
    inverted = cartesian_to_barycentric(P, A, B, C)
    require(same_projective_triple(inverted, (1, 2, 3)), "DM-01 Cartesian inversion mismatch")
    ledger.passed("B3-DM-01", "normalization and independent Cartesian inversion agree exactly")

    # B3-DM-02: projective scaling, including a required rejection.
    scaled = normalize((-2, -4, -6), A, B, C)
    require(same_point(P, scaled), "DM-02 nonzero scaling changed the point")
    expect_rejection(normalize, (0, 0, 0), A, B, C)
    ledger.passed("B3-DM-02", "nonzero scaling is invariant and zero scaling is rejected")

    # B3-DM-03: isosceles incenter from angle bisectors versus side-weighted barycentrics.
    Ai, Bi, Ci = vec(0, 2), vec(-1, 0), vec(1, 0)
    ai, bi, ci = side_lengths(Ai, Bi, Ci)
    require(same_scalar(ai, 2) and same_scalar(bi, sp.sqrt(5)) and same_scalar(ci, sp.sqrt(5)),
            "DM-03 side lengths mismatch")
    incenter_i = incenter_by_bisectors(Ai, Bi, Ci)
    incenter_bary_i = normalize((ai, bi, ci), Ai, Bi, Ci)
    require(same_point(incenter_i, incenter_bary_i), "DM-03 incenter constructions disagree")
    require(incenter_i[0] == 0, "DM-03 mirror symmetry failed")
    ledger.passed("B3-DM-03", "isosceles angle-bisector and barycentric incenters agree on the mirror axis")

    # B3-DM-04: five independent constructions in an equilateral triangle.
    Ae, Be, Ce = vec(0, sp.sqrt(3)), vec(-1, 0), vec(1, 0)
    Ie = incenter_by_bisectors(Ae, Be, Ce)
    Ge = centroid(Ae, Be, Ce)
    Oe = circumcenter(Ae, Be, Ce)
    He = orthocenter(Ae, Be, Ce)
    Ne = circumcenter((Ae + Be) / 2, (Be + Ce) / 2, (Ce + Ae) / 2)
    for name, point in (("I", Ie), ("G", Ge), ("O", Oe), ("H", He), ("N", Ne)):
        require(same_point(point, Ge), f"DM-04 {name} does not coincide with G")
        bary = cartesian_to_barycentric(point, Ae, Be, Ce)
        require(same_projective_triple(bary, (1, 1, 1)), f"DM-04 {name} barycentrics mismatch")
    ledger.passed("B3-DM-04", "five independent constructions coincide only in the equilateral instance")

    # B3-DM-05: right-triangle algebraic representation and trigonometric rejection.
    Ar, Br, Cr = vec(0, 0), vec(4, 0), vec(0, 3)
    SA, SB, SC = conway(Ar, Br, Cr)
    require((SA, SB, SC) == (0, 16, 9), "DM-05 Conway values mismatch")
    Hr = orthocenter(Ar, Br, Cr)
    Or = circumcenter(Ar, Br, Cr)
    require(same_point(Hr, Ar), "DM-05 orthocenter is not A")
    require(same_point(Or, (Br + Cr) / 2), "DM-05 circumcenter is not the hypotenuse midpoint")
    require(same_projective_triple(cartesian_to_barycentric(Hr, Ar, Br, Cr), (1, 0, 0)),
            "DM-05 H barycentrics mismatch")
    require(same_projective_triple(cartesian_to_barycentric(Or, Ar, Br, Cr), (0, 1, 1)),
            "DM-05 O barycentrics mismatch")
    expect_rejection(trigonometric_orthocenter, sp.pi / 2, sp.atan(sp.Rational(3, 4)),
                     sp.atan(sp.Rational(4, 3)))
    ledger.passed("B3-DM-05", "right-triangle algebraic centers agree and tan(pi/2) is rejected")

    # B3-DM-06: a finite point on BC.
    P_edge = normalize((0, 1, 2), A, B, C)
    require(same_point(P_edge, (B + 2 * C) / 3), "DM-06 edge normalization mismatch")
    require(simplify_expr(line_through(B, C).dot(sp.Matrix([P_edge[0], P_edge[1], 1]))) == 0,
            "DM-06 point is not on BC")
    ledger.passed("B3-DM-06", "finite sideline normalization and Cartesian line incidence agree")

    # B3-DM-07: zero-sum coordinates are a direction, not an affine point.
    Q = (0, -1, 1)
    expect_rejection(normalize, Q, A, B, C)
    require(same_point(direction(Q, A, B, C), C - B), "DM-07 direction mismatch")
    require(sum(Q) == 0 and direction(Q, A, B, C) != sp.zeros(2, 1), "DM-07 infinity checks failed")
    ledger.passed("B3-DM-07", "zero-sum normalization is rejected and the nonzero direction is C-B")

    # B3-DM-08: reciprocal coordinates at a zero denominator.
    expect_rejection(reciprocal_triple, (0, 1, 1))
    ledger.passed("B3-DM-08", "zero-denominator reciprocal coordinates are expressly rejected")

    # B3-DM-09: zero triple before cancellation; no continuity theorem is inferred.
    t = sp.symbols("t")
    raw = (t - 1, t**2 - 1, t - 1)
    raw_at_one = tuple(value.subs(t, 1) for value in raw)
    expect_rejection(validate_triple, raw_at_one)
    cancelled = (sp.cancel(value / (t - 1)) for value in raw)
    cancelled_at_one = tuple(value.subs(t, 1) for value in cancelled)
    require(cancelled_at_one == (1, 2, 1), "DM-09 cancelled expression mismatch")
    ledger.passed("B3-DM-09", "raw zero triple is rejected; cancelled expression is tracked separately")

    # B3-DM-10: determinant smoke tests, with three finite points for Cartesian comparison.
    finite_rows = ((0, 1, 1), (0, 1, 2), (0, 2, 1))
    require(det3(finite_rows) == 0, "DM-10 collinear determinant is not zero")
    finite_points = [normalize(row, A, B, C) for row in finite_rows]
    for point in finite_points:
        require(simplify_expr(line_through(B, C).dot(sp.Matrix([point[0], point[1], 1]))) == 0,
                "DM-10 Cartesian collinearity failed")
    require(det3(((1, 0, 0), (0, 1, 0), (0, 0, 1))) == 1, "DM-10 noncollinear determinant mismatch")
    ledger.passed("B3-DM-10", "finite determinant and Cartesian collinearity smoke tests agree")

    # B3-DM-11: a finite compatibility instance involving a direction at infinity.
    require(det3(((1, 0, 0), (0, 1, 0), (-1, 1, 0))) == 0, "DM-11 determinant mismatch")
    require(sum((-1, 1, 0)) == 0, "DM-11 third row is not zero-sum")
    ledger.passed("B3-DM-11", "determinant instance with a zero-sum direction is recorded without general proof")

    # B3-DM-12: exact source-coordinate conversions for X(1) and X(2).
    a, b, c = sp.symbols("a b c", positive=True)
    x1 = trilinear_to_barycentric((1, 1, 1), (a, b, c))
    x2 = trilinear_to_barycentric((1 / a, 1 / b, 1 / c), (a, b, c))
    require(x1 == (a, b, c), "DM-12 X(1) conversion mismatch")
    require(x2 == (1, 1, 1), "DM-12 X(2) conversion mismatch")
    ledger.passed("B3-DM-12", "ETC X(1) and X(2) trilinear-to-barycentric conversions agree")

    # B3-DM-13: principal nonnegative square root for distance.
    u = -3
    require(sp.sqrt(u**2) == 3 and abs(u) == 3 and sp.sqrt(u**2) != u,
            "DM-13 square-root branch mismatch")
    ledger.passed("B3-DM-13", "sqrt(u^2) returns the nonnegative distance 3 for u=-3")

    require(len(ledger.records) == 13, "the calibration ledger is incomplete")
    print("ALL B3-R1 COORDINATE CHECKS PASSED (13/13)")
    print("SCOPE: FINITE_COMPUTED local; no general theorem or external review is claimed")

    # An optional machine-readable ledger is emitted only when explicitly requested.
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, help="optional output path for the pass ledger")
    args = parser.parse_args()
    if args.json:
        args.json.write_text(json.dumps({"records": ledger.records}, ensure_ascii=False, indent=2) + "\n",
                             encoding="utf-8")


if __name__ == "__main__":
    main()
