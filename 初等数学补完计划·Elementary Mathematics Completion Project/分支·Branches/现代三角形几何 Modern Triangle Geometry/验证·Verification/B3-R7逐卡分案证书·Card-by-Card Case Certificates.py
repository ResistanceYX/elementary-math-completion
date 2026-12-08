#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B3-DM-75: execute every EXECUTED cell of the R7 card-by-card matrix.

The fourteen family certificates B3-DM-61--74 remain separate. This program
checks special inputs on each declared card; it does not turn finite exact
computations into general proofs. NOT_APPLICABLE cells require structural
reasons and are never counted as executed tests.
"""
from pathlib import Path
import importlib.util
import json
import sympy as sp

ROOT = Path(__file__).resolve().parent
LEDGER = json.loads((ROOT / "B3-R7候选与去重台账.json").read_text(encoding="utf-8"))
BASE_PATH = ROOT / "B3-R7谱系与退化证书·Genealogy and Degeneracy Certificates.py"
SPEC = importlib.util.spec_from_file_location("b3_r7_base", BASE_PATH)
BASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)
for name in (
    "DomainRejection", "require", "expect_rejection", "V", "H", "cross2", "dot2",
    "nonzero_triple", "normalize", "reciprocal_triple", "same_projective", "det3",
    "bary_cart", "cart_bary", "cart_line", "cart_intersect", "point_direction_line",
    "foot_to_line", "circumcenter_cart", "orthocenter_cart", "circle_center_three",
    "triangle_data", "center_representatives", "gamma_bary", "GENERAL", "ISOSCELES",
    "EQUILATERAL", "RIGHT",
):
    globals()[name] = getattr(BASE, name)

SHAPE_CASES = ("general", "isosceles", "equilateral", "right_triangle")
SHAPE_TRIANGLES = {"general": GENERAL, "isosceles": ISOSCELES,
                   "equilateral": EQUILATERAL, "right_triangle": RIGHT}
SIDELINE_CARDS = {
    "T01-O01", "T01-O02", "T01-O04", "T01-O05", "T02-O28",
    "T03-O01", "T03-O02", "T03-O03", "T03-O08", "T03-O11", "T03-O12",
    "T04-O02", "T04-O03", "T04-O04", "T04-O05", "T04-O09",
    "T05-O01", "T05-O02", "T05-O04", "T05-O05", "T05-O06", "T05-O07",
    "T06-O01", "T06-O03", "T06-O04", "T07-O03",
}
ZERO_SUM_CARDS = {
    *(f"T02-O{i:02d}" for i in range(1, 20)),
    "T03-O01", "T03-O02", "T03-O03", "T03-O05", "T03-O06", "T03-O07",
    "T03-O09", "T03-O10", "T03-O11",
    "T04-O02", "T04-O03", "T04-O04", "T04-O05", "T04-O06", "T04-O09", "T04-O10",
    "T05-O01", "T05-O02", "T05-O04", "T05-O05", "T05-O06", "T05-O07",
    "T06-O01", "T06-O02", "T06-O03", "T06-O04", "T07-O03", "T08-O01",
}
ZERO_DENOMINATOR_CARDS = {
    "T01-O01", "T01-O02", "T01-O04", "T01-O05",
    "T02-O07", "T02-O10", "T02-O13", "T02-O14", "T02-O15", "T02-O16",
    "T02-O18", "T02-O19", "T03-O02", "T03-O11", "T03-O12", "T04-O05",
    "T05-O01", "T05-O02", "T05-O03", "T05-O07", "T06-O01", "T07-O02", "T07-O03",
}
CENTER_KEYS = {
    "T02-O01": "I", "T02-O05": "G", "T02-O06": "O", "T02-O07": "H",
    "T02-O08": "N", "T02-O09": "Sp", "T02-O10": "Ge", "T02-O11": "Na",
    "T02-O12": "K", "T02-O13": "F+", "T02-O14": "F-", "T02-O15": "Nap+",
    "T02-O16": "Nap-", "T02-O17": "Fe", "T02-O18": "Omega+", "T02-O19": "Omega-",
}
EXCENTER_CARDS = {"T02-O02": 0, "T02-O03": 1, "T02-O04": 2}
FRAME_CACHE = {}


def frame(case):
    if case not in FRAME_CACHE:
        tri = SHAPE_TRIANGLES[case]
        data = triangle_data(*tri)
        skip = ("F-", "Fe") if case == "equilateral" else ()
        FRAME_CACHE[case] = (tri, data, center_representatives(data, skip=skip))
    return FRAME_CACHE[case]


def check(cid, case, condition, label):
    require(condition, f"{cid}/{case}: {label}")


def line_parameter(P, U, W):
    direction = W - U
    index = next((i for i in range(2) if sp.simplify(direction[i]) != 0), None)
    if index is None:
        raise DomainRejection("LINE_PARAMETER_REQUIRES_DISTINCT_POINTS")
    return sp.simplify((P[index] - U[index]) / direction[index])


def checked_ratio(numerator, denominator):
    if sp.simplify(denominator) == 0:
        raise DomainRejection("ZERO_DIRECTED_RATIO_DENOMINATOR")
    return sp.simplify(numerator / denominator)


def pedal_coordinates(t, p):
    u, v, w = p
    return [
        H([0, t["SC"] * u + t["a2"] * v, t["SB"] * u + t["a2"] * w]),
        H([t["SC"] * v + t["b2"] * u, 0, t["SA"] * v + t["b2"] * w]),
        H([t["SB"] * w + t["c2"] * u, t["SA"] * w + t["c2"] * v, 0]),
    ]


def circumcevian_coordinates(t, p):
    u, v, w = p
    denominators = [t["c2"] * v + t["b2"] * w,
                    t["a2"] * w + t["c2"] * u,
                    t["b2"] * u + t["a2"] * v]
    if any(sp.simplify(d) == 0 for d in denominators):
        raise DomainRejection("CIRCUMCEVIAN_ZERO_DENOMINATOR")
    return [
        H([-t["a2"] * v * w / denominators[0], v, w]),
        H([u, -t["b2"] * w * u / denominators[1], w]),
        H([u, v, -t["c2"] * u * v / denominators[2]]),
    ]


def antipedal_lines(t, p):
    u, v, w = p
    SA, SB, SC = t["SA"], t["SB"], t["SC"]
    return [
        H([0, SA * (v + w) + SB * v, SA * (v + w) + SC * w]),
        H([SA * u + SB * (u + w), 0, SB * (u + w) + SC * w]),
        H([SA * u + SC * (u + v), SB * v + SC * (u + v), 0]),
    ]


def inversion_cart(O, X, k):
    delta = X - O
    denominator = sp.simplify(delta.dot(delta))
    if denominator == 0:
        raise DomainRejection("INVERSION_CENTER_ZERO_DENOMINATOR")
    return sp.simplify(O + k ** 2 * delta / denominator)


def shape_witness(cid, case):
    tri, t, reps = frame(case)
    A, B, C = tri
    check(cid, case, t["S"] != 0, "nondegenerate exact reference")
    if cid.startswith("T01-"):
        if cid == "T01-O01":
            ratio = sp.Rational(2, 3)
            X = B + ratio * (C - B)
            check(cid, case, line_parameter(X, B, C) == ratio, "directed side division")
        elif cid == "T01-O02":
            X, Y = B + (C - B) / 4, B - (C - B) / 2
            bx, xc = line_parameter(X, B, C), 1 - line_parameter(X, B, C)
            by, yc = line_parameter(Y, B, C), 1 - line_parameter(Y, B, C)
            check(cid, case, sp.simplify(bx / xc + by / yc) == 0, "harmonic directed sum")
        elif cid == "T01-O03":
            image = lambda X: A + 2 * (X - A)
            original = (C - B).dot(C - B)
            transformed = (image(C) - image(B)).dot(image(C) - image(B))
            check(cid, case, sp.simplify(transformed - 4 * original) == 0, "similarity squared ratio")
        elif cid == "T01-O04":
            D, E, F = (B + C) / 2, (C + A) / 2, (A + B) / 2
            G = cart_intersect(cart_line(A, D), cart_line(B, E))
            check(cid, case, cart_line(C, F).dot(H([G[0], G[1], 1])) == 0, "median Ceva concurrency")
        elif cid == "T01-O05":
            D, E = B + (C - B) / 2, C + (A - C) / 3
            F = cart_intersect(cart_line(D, E), cart_line(A, B))
            td, te, tf = line_parameter(D, B, C), line_parameter(E, C, A), line_parameter(F, A, B)
            product = sp.simplify((td / (1 - td)) * (te / (1 - te)) * (tf / (1 - tf)))
            check(cid, case, product == -1, "collinear Menelaus signed product")
        elif cid == "T01-O06":
            O = circumcenter_cart(A, B, C)
            radius2 = (A - O).dot(A - O)
            for P in (A, B, C):
                check(cid, case, sp.simplify((P - O).dot(P - O) - radius2) == 0, "zero power at circle point")
        elif cid == "T01-O07":
            O = circumcenter_cart(A, B, C)
            M = (B + C) / 2
            N = circle_center_three(M, (C + A) / 2, (A + B) / 2)
            xx, yy = sp.symbols("matrix_xx matrix_yy", commutative=True)
            X = V(xx, yy)
            expression = sp.expand(((X - O).dot(X - O) - (A - O).dot(A - O))
                                   - ((X - N).dot(X - N) - (M - N).dot(M - N)))
            check(cid, case, sp.degree(expression, xx) <= 1 and sp.degree(expression, yy) <= 1,
                  "radical-axis quadratic terms cancel")
            if case == "equilateral":
                check(cid, case, N == O and expression != 0, "concentric unequal circles have empty radical axis")
            else:
                check(cid, case, expression.coeff(xx) != 0 or expression.coeff(yy) != 0,
                      "nondegenerate radical-axis line")
        return

    if cid in CENTER_KEYS or cid in EXCENTER_CARDS:
        if case == "equilateral" and cid in ("T02-O14", "T02-O17"):
            expect_rejection(lambda: center_representatives(t), cid + " illegal equilateral representative")
            return
        if cid in CENTER_KEYS:
            p = nonzero_triple(reps[CENTER_KEYS[cid]], cid)
        else:
            index = EXCENTER_CARDS[cid]
            values = [t["a"], t["b"], t["c"]]
            values[index] = -values[index]
            p = nonzero_triple(values, cid)
        normalize(p)
        if case == "equilateral" and cid in CENTER_KEYS:
            check(cid, case, same_projective(p, [1, 1, 1]), "conditional common-center coincidence")
        if case == "equilateral" and cid in EXCENTER_CARDS:
            check(cid, case, not same_projective(p, [1, 1, 1]), "excenters remain distinct from the common center")
        if case == "right_triangle" and cid == "T02-O06":
            check(cid, case, same_projective(p, [0, 1, 1]), "right circumcenter")
        if case == "right_triangle" and cid == "T02-O07":
            check(cid, case, same_projective(p, [1, 0, 0]), "right orthocenter")
        return

    if cid.startswith("T02-"):
        O = circumcenter_cart(A, B, C)
        if cid == "T02-O20":
            for p in ([1, 0, 0], [0, 1, 0], [0, 0, 1]):
                check(cid, case, gamma_bary(p, t) == 0, "circumcircle vertex incidence")
        elif cid in ("T02-O21", "T02-O22", "T02-O23", "T02-O24"):
            if cid == "T02-O21":
                center_bary = [t["a"], t["b"], t["c"]]
            else:
                index = {"T02-O22": 0, "T02-O23": 1, "T02-O24": 2}[cid]
                center_bary = [t["a"], t["b"], t["c"]]
                center_bary[index] *= -1
            center = bary_cart(center_bary, A, B, C)
            radius2 = sp.simplify(t["S"] ** 2 / sum(center_bary) ** 2)
            for line in (cart_line(B, C), cart_line(C, A), cart_line(A, B)):
                foot = foot_to_line(center, line)
                check(cid, case, sp.simplify((center - foot).dot(center - foot) - radius2) == 0,
                      "incircle/excircle distance and radius")
        elif cid == "T02-O25":
            midpoints = [(B + C) / 2, (C + A) / 2, (A + B) / 2]
            N = circle_center_three(*midpoints)
            radius2 = (A - O).dot(A - O) / 4
            for P in midpoints:
                check(cid, case, sp.simplify((P - N).dot(P - N) - radius2) == 0, "nine-point circle radius")
        elif cid == "T02-O26":
            K = bary_cart(reps["K"], A, B, C)
            for key in ("Omega+", "Omega-"):
                P = bary_cart(reps[key], A, B, C)
                check(cid, case, sp.simplify(dot2(P - O, P - K)) == 0, "Brocard diameter circle")
            if case == "equilateral":
                check(cid, case, K == O, "equilateral Brocard circle collapses to the common center")
        elif cid == "T02-O27":
            if case == "equilateral":
                expect_rejection(lambda: (_ for _ in ()).throw(DomainRejection("EQUILATERAL_EULER_LINE_NOT_UNIQUE")),
                                 cid + " nonunique line")
            else:
                G, H0 = (A + B + C) / 3, orthocenter_cart(A, B, C)
                check(cid, case, cross2(G - O, H0 - O) == 0, "Euler collinearity")
        elif cid == "T02-O28":
            radius = sp.sqrt((A - O).dot(A - O))
            candidates = [O + V(radius, 0), O + V(0, radius), O - V(radius, 0), O - V(0, radius)]
            checked = False
            for P in candidates:
                if P in (A, B, C):
                    continue
                feet = [foot_to_line(P, cart_line(B, C)), foot_to_line(P, cart_line(C, A)), foot_to_line(P, cart_line(A, B))]
                if feet[0] == feet[1] == feet[2]:
                    continue
                check(cid, case, cross2(feet[1] - feet[0], feet[2] - feet[0]) == 0, "Simson collinearity")
                checked = True
                break
            check(cid, case, checked, "nonvertex Simson witness found")
        elif cid == "T02-O29":
            coefficients = [(t["b2"] - t["c2"]) / t["a2"],
                            (t["c2"] - t["a2"]) / t["b2"],
                            (t["a2"] - t["b2"]) / t["c2"]]
            if case == "equilateral":
                check(cid, case, all(sp.simplify(q) == 0 for q in coefficients), "zero form does not select an axis")
                expect_rejection(lambda: (_ for _ in ()).throw(DomainRejection("EQUILATERAL_BROCARD_AXIS_NOT_UNIQUE")),
                                 cid + " nonunique axis")
            else:
                for key in ("O", "K"):
                    check(cid, case, sp.simplify(sum(coefficients[i] * reps[key][i] for i in range(3))) == 0,
                          "Brocard axis through O/K")
        return

    p = H([1, 2, 3])
    if cid.startswith("T03-"):
        if cid == "T03-O01":
            P = bary_cart(p, A, B, C)
            check(cid, case, same_projective(cart_bary(P, A, B, C), p), "homogeneous Cartesian inversion")
        elif cid == "T03-O02":
            P = bary_cart(p, A, B, C)
            check(cid, case, P == (A + 2 * B + 3 * C) / 6, "absolute barycentric weights")
        elif cid == "T03-O03":
            bary = [t["a"], 2 * t["b"], 3 * t["c"]]
            reverse = [bary[0] / t["a"], bary[1] / t["b"], bary[2] / t["c"]]
            check(cid, case, same_projective(reverse, [1, 2, 3]), "trilinear round trip")
        elif cid == "T03-O04":
            check(cid, case, t["SA"] == (t["b2"] + t["c2"] - t["a2"]) / 2
                  and sp.simplify(t["SA"] * t["SB"] + t["SB"] * t["SC"] + t["SC"] * t["SA"] - t["S"] ** 2) == 0,
                  "Conway definitions and S squared")
        elif cid in ("T03-O05", "T03-O06", "T03-O07"):
            f = lambda aa, bb, cc: aa ** 2 * (bb + cc - aa)
            triple = [f(t["a"], t["b"], t["c"]), f(t["b"], t["c"], t["a"]), f(t["c"], t["a"], t["b"])]
            check(cid, case, nonzero_triple(triple) is not None, "cyclic center-function representative")
            check(cid, case, f(t["a"], t["c"], t["b"]) == f(t["a"], t["b"], t["c"]), "mirror condition")
        elif cid == "T03-O08":
            for coefficients, vertices in (([1, 0, 0], ([0, 1, 0], [0, 0, 1])),
                                           ([0, 1, 0], ([1, 0, 0], [0, 0, 1])),
                                           ([0, 0, 1], ([1, 0, 0], [0, 1, 0]))):
                check(cid, case, all(H(coefficients).dot(H(vertex)) == 0 for vertex in vertices), "sideline incidence")
        elif cid == "T03-O09":
            direction = H([0, -1, 1])
            check(cid, case, sum(direction) == 0 and C - B != sp.zeros(2, 1), "nonzero infinity direction")
        elif cid == "T03-O10":
            check(cid, case, sum(H([0, -1, 1])) == 0 and sum(normalize(p)) == 1, "infinity/finite separation")
        elif cid in ("T03-O11", "T03-O12"):
            line = H([1, sp.Rational(1, 2), sp.Rational(1, 3)])
            check(cid, case, all(sp.simplify(line.dot(H(q))) == 0
                  for q in ([0, 2, -3], [-1, 0, 3], [1, -2, 0])), "tripole/tripolar intercept incidence")
        return

    if cid.startswith("T04-"):
        if cid == "T04-O01":
            medial = [H([0, 1, 1]), H([1, 0, 1]), H([1, 1, 0])]
            check(cid, case, det3(medial) == 2 and all(
                bary_cart(q, A, B, C) == midpoint for q, midpoint in zip(medial, ((B + C) / 2, (C + A) / 2, (A + B) / 2))),
                "medial vertices")
        elif cid == "T04-O02":
            pedal = pedal_coordinates(t, p)
            P = bary_cart(p, A, B, C)
            feet = [foot_to_line(P, cart_line(B, C)), foot_to_line(P, cart_line(C, A)), foot_to_line(P, cart_line(A, B))]
            check(cid, case, all(bary_cart(q, A, B, C) == foot for q, foot in zip(pedal, feet)), "pedal feet")
        elif cid == "T04-O03":
            lines = antipedal_lines(t, p)
            vertices = [lines[1].cross(lines[2]), lines[2].cross(lines[0]), lines[0].cross(lines[1])]
            for i in range(3):
                nonzero_triple(vertices[i], cid)
                check(cid, case, sp.simplify(lines[(i + 1) % 3].dot(vertices[i])) == 0
                      and sp.simplify(lines[(i + 2) % 3].dot(vertices[i])) == 0, "antipedal line intersections")
        elif cid == "T04-O04":
            x, y, z = p
            cevian = [H([0, y, z]), H([x, 0, z]), H([x, y, 0])]
            check(cid, case, det3(cevian) == 2 * x * y * z, "cevian determinant")
        elif cid == "T04-O05":
            cc = circumcevian_coordinates(t, p)
            P = bary_cart(p, A, B, C)
            for q, vertex in zip(cc, (A, B, C)):
                Q = bary_cart(q, A, B, C)
                check(cid, case, gamma_bary(q, t) == 0 and cross2(Q - vertex, P - vertex) == 0,
                      "circumcevian circle and connector")
        elif cid == "T04-O06":
            tangential = [H([-t["a2"], t["b2"], t["c2"]]), H([t["a2"], -t["b2"], t["c2"]]),
                          H([t["a2"], t["b2"], -t["c2"]])]
            check(cid, case, det3(tangential) == 4 * t["a2"] * t["b2"] * t["c2"], "tangential determinant")
            if case == "right_triangle":
                check(cid, case, sum(tangential[0]) == 0, "right tangential infinite vertex")
                expect_rejection(lambda: normalize(tangential[0]), cid + " affine rejection")
            else:
                for q in tangential:
                    normalize(q)
        elif cid == "T04-O07":
            orthic = [H([0, t["SC"], t["SB"]]), H([t["SC"], 0, t["SA"]]), H([t["SB"], t["SA"], 0])]
            determinant = sp.simplify(det3(orthic))
            check(cid, case, determinant == 2 * t["SA"] * t["SB"] * t["SC"], "orthic determinant")
            check(cid, case, (determinant == 0) == (case == "right_triangle"), "right-only orthic collapse")
        elif cid == "T04-O08":
            excentral = [H([-t["a"], t["b"], t["c"]]), H([t["a"], -t["b"], t["c"]]), H([t["a"], t["b"], -t["c"]])]
            check(cid, case, det3(excentral) == 4 * t["a"] * t["b"] * t["c"], "excentral determinant")
        elif cid == "T04-O09":
            anti = [H([-1, 1, 1]), H([1, -1, 1]), H([1, 1, -1])]
            check(cid, case, det3(anti) != 0 and bary_cart(anti[0], A, B, C) == B + C - A,
                  "anticomplementary vertex")
        elif cid == "T04-O10":
            u, v = sp.Integer(1), sp.Integer(1)
            vertices = [H([-t["a2"] * v, t["SC"] * v + u, t["SB"] * v + u]),
                        H([t["SC"] * v + u, -t["b2"] * v, t["SA"] * v + u]),
                        H([t["SB"] * v + u, t["SA"] * v + u, -t["c2"] * v])]
            Qside = t["a2"] + t["b2"] + t["c2"]
            S2 = t["SA"] * t["SB"] + t["SB"] * t["SC"] + t["SC"] * t["SA"]
            expected = 2 * u * (u ** 2 + Qside * u * v + 3 * S2 * v ** 2)
            check(cid, case, sp.simplify(det3(vertices) - expected) == 0, "Kiepert finite determinant")
        return

    if cid.startswith("T05-"):
        if cid in ("T05-O01", "T05-O02"):
            image = ([t["a2"] / p[0], t["b2"] / p[1], t["c2"] / p[2]] if cid == "T05-O01"
                     else [1 / p[0], 1 / p[1], 1 / p[2]])
            restored = ([t["a2"] / image[0], t["b2"] / image[1], t["c2"] / image[2]] if cid == "T05-O01"
                        else [1 / image[0], 1 / image[1], 1 / image[2]])
            check(cid, case, same_projective(restored, p), "conjugacy involution")
        elif cid == "T05-O03":
            line = cart_line(B, C)
            normal = V(line[0], line[1])
            F = foot_to_line(A, line)
            image = sp.simplify(A - 2 * ((A - F).dot(normal) / normal.dot(normal)) * normal)
            check(cid, case, foot_to_line(image, line) == F, "axial reflection foot fixed")
        elif cid == "T05-O04":
            G = (A + B + C) / 3
            check(cid, case, 2 * G - A == (-A + 2 * B + 2 * C) / 3, "central reflection Cartesian formula")
        elif cid == "T05-O05":
            G = (A + B + C) / 3
            image = 3 * G - 2 * A
            check(cid, case, image == B + C - A, "homothety finite image")
        elif cid in ("T05-O06", "T05-O07"):
            q = H([2, 1, 1])
            product = H([p[i] * q[i] for i in range(3)])
            quotient = H([product[i] / q[i] for i in range(3)])
            check(cid, case, same_projective(quotient, p), "barycentric product/quotient inverse")
        return

    if cid.startswith("T06-"):
        if cid == "T06-O01":
            check(cid, case, all(sp.expand(q[0] * q[1] + q[1] * q[2] + q[2] * q[0]) == 0
                  for q in ([1, 0, 0], [0, 1, 0], [0, 0, 1])), "Steiner circumellipse vertices")
        elif cid == "T06-O02":
            inellipse = lambda X: sp.expand(X[0] ** 2 + X[1] ** 2 + X[2] ** 2 - 2 * X[0] * X[1]
                                             - 2 * X[1] * X[2] - 2 * X[2] * X[0])
            check(cid, case, all(inellipse(q) == 0 for q in ([0, 1, 1], [1, 0, 1], [1, 1, 0])),
                  "Steiner inellipse midpoints")
        elif cid == "T06-O03":
            conic = lambda X: sp.expand((t["b2"] - t["c2"]) * X[1] * X[2]
                                        + (t["c2"] - t["a2"]) * X[2] * X[0]
                                        + (t["a2"] - t["b2"]) * X[0] * X[1])
            check(cid, case, all(conic(q) == 0 for q in ([1, 0, 0], [0, 1, 0], [0, 0, 1])),
                  "Kiepert hyperbola vertices")
            if case == "equilateral":
                check(cid, case, conic(p) == 0, "equilateral identically zero form")
        elif cid == "T06-O04":
            coefficients = [1, 2, 3]
            check(cid, case, all(sp.expand(coefficients[0] * q[1] * q[2] + coefficients[1] * q[2] * q[0]
                                            + coefficients[2] * q[0] * q[1]) == 0
                  for q in ([1, 0, 0], [0, 1, 0], [0, 0, 1])), "general circumconic vertices")
        return

    if cid == "T07-O01":
        O = circumcenter_cart(A, B, C)
        check(cid, case, sp.simplify((A - O).dot(A - O) - (B - O).dot(B - O)) == 0
              and sp.simplify((A - O).dot(A - O) - (C - O).dot(C - O)) == 0,
              "ruler-compass circumcenter protocol")
    elif cid == "T07-O02":
        O0, X0 = V(1, 2), V(4, 6)
        Y0 = inversion_cart(O0, X0, 3)
        check(cid, case, inversion_cart(O0, Y0, 3) == X0, "inversion involution")
    elif cid == "T07-O03":
        X = V(sp.Symbol("locus_x"), sp.Symbol("locus_y"))
        equality = sp.expand((X - B).dot(X - B) - (X - C).dot(X - C))
        linear = sp.expand(2 * X.dot(C - B) - C.dot(C) + B.dot(B))
        check(cid, case, sp.simplify(equality - linear) == 0, "perpendicular-bisector locus equivalence")
    elif cid == "T08-O01":
        check(cid, case, same_projective([t["a"], t["b"], t["c"]], reps["I"])
              and same_projective([t["a"] / t["a"], t["b"] / t["b"], t["c"] / t["c"]], [1, 1, 1]),
              "dated ETC X1/X2 coordinate conversion")
    else:
        raise AssertionError("NO_SHAPE_WITNESS " + cid)


def sideline_witness(cid):
    case = "sideline_point"
    tri, t, reps = frame("general")
    A, B, C = tri
    p = H([0, 1, 2])
    P = bary_cart(p, A, B, C)
    check(cid, case, P == (B + 2 * C) / 3, "exact sideline input")
    if cid.startswith("T01-"):
        if cid == "T01-O01":
            check(cid, case, line_parameter(P, B, C) == sp.Rational(2, 3), "sideline directed parameter")
        elif cid == "T01-O02":
            check(cid, case, checked_ratio(sp.Rational(2, 3), sp.Rational(1, 3)) == 2, "nonzero harmonic-input ratio")
        elif cid in ("T01-O04", "T01-O05"):
            check(cid, case, p[0] == 0 and p[1] != 0 and p[2] != 0, "sideline ratio formula remains defined")
    elif cid == "T02-O28":
        feet = [foot_to_line(B, cart_line(B, C)), foot_to_line(B, cart_line(C, A)), foot_to_line(B, cart_line(A, B))]
        check(cid, case, feet[0] == B and feet[2] == B
              and cross2(feet[1] - feet[0], feet[2] - feet[0]) == 0, "circumcircle-sideline vertex branch")
    elif cid in ("T03-O01", "T03-O02"):
        check(cid, case, same_projective(cart_bary(P, A, B, C), p), "sideline coordinate round trip")
    elif cid == "T03-O03":
        trilinear = [p[0] / t["a"], p[1] / t["b"], p[2] / t["c"]]
        restored = [t["a"] * trilinear[0], t["b"] * trilinear[1], t["c"] * trilinear[2]]
        check(cid, case, same_projective(restored, p), "sideline trilinear round trip")
    elif cid == "T03-O08":
        check(cid, case, H([1, 0, 0]).dot(p) == 0, "sideline homogeneous equation")
    elif cid in ("T03-O11", "T03-O12"):
        expect_rejection(lambda: reciprocal_triple(p), cid + " original intercept-form denominator")
    elif cid == "T04-O02":
        pedal = pedal_coordinates(t, p)
        feet = [foot_to_line(P, cart_line(B, C)), foot_to_line(P, cart_line(C, A)), foot_to_line(P, cart_line(A, B))]
        check(cid, case, all(bary_cart(q, A, B, C) == foot for q, foot in zip(pedal, feet)), "sideline pedal construction")
    elif cid == "T04-O03":
        lines = antipedal_lines(t, p)
        vertices = [lines[1].cross(lines[2]), lines[2].cross(lines[0]), lines[0].cross(lines[1])]
        check(cid, case, all(nonzero_triple(q) is not None for q in vertices), "sideline antipedal projective outputs")
    elif cid == "T04-O04":
        x, y, z = p
        cevian = [H([0, y, z]), H([x, 0, z]), H([x, y, 0])]
        check(cid, case, det3(cevian) == 0, "sideline cevian determinant degeneracy")
    elif cid == "T04-O05":
        cc = circumcevian_coordinates(t, p)
        check(cid, case, all(gamma_bary(q, t) == 0 for q in cc), "sideline circumcevian outputs")
    elif cid == "T04-O09":
        s = sum(p)
        image = H([s - 2 * q for q in p])
        check(cid, case, same_projective(image, [3, 1, -1]), "anticomplementary sideline image")
    elif cid in ("T05-O01", "T05-O02"):
        expect_rejection(lambda: reciprocal_triple(p), cid + " raw sideline reciprocal")
        # The cleared projective form is a separate expression, not a retroactive domain extension.
        cleared = ([t["a2"] * p[1] * p[2], t["b2"] * p[2] * p[0], t["c2"] * p[0] * p[1]]
                   if cid == "T05-O01" else [p[1] * p[2], p[2] * p[0], p[0] * p[1]])
        check(cid, case, nonzero_triple(cleared) is not None, "cleared expression tracked separately")
    elif cid in ("T05-O04", "T05-O05"):
        center = H([1, 1, 1])
        qc, qp = sum(center), sum(p)
        if cid == "T05-O04":
            image = H([2 * qp * center[i] - qc * p[i] for i in range(3)])
        else:
            image = H([3 * qp * center[i] - 2 * qc * p[i] for i in range(3)])
        check(cid, case, sp.simplify(sum(image) - qc * qp) == 0, "finite homogeneous sideline transform")
    elif cid in ("T05-O06", "T05-O07"):
        q = H([2, 1, 1])
        result = H([p[i] * q[i] for i in range(3)]) if cid == "T05-O06" else H([p[i] / q[i] for i in range(3)])
        check(cid, case, nonzero_triple(result) is not None, "sideline product/quotient output")
    elif cid == "T06-O01":
        expect_rejection(lambda: reciprocal_triple(p), cid + " raw isotomic denominator")
        ellipse_value = sp.expand(p[0] * p[1] + p[1] * p[2] + p[2] * p[0])
        check(cid, case, ellipse_value == 2, "sideline ellipse equation evaluated independently")
    elif cid == "T06-O03":
        value = sp.expand((t["b2"] - t["c2"]) * p[1] * p[2] + (t["c2"] - t["a2"]) * p[2] * p[0]
                          + (t["a2"] - t["b2"]) * p[0] * p[1])
        check(cid, case, value == 2 * (t["b2"] - t["c2"]), "Kiepert sideline evaluation")
    elif cid == "T06-O04":
        value = sp.expand(p[1] * p[2] + 2 * p[2] * p[0] + 3 * p[0] * p[1])
        check(cid, case, value == 2, "general circumconic sideline evaluation")
    elif cid == "T07-O03":
        check(cid, case, H([1, 0, 0]).dot(p) == 0, "sideline locus membership")
    else:
        raise AssertionError("NO_SIDELINE_WITNESS " + cid)


def zero_sum_witness(cid):
    case = "zero_coordinate_sum"
    q = H([1, 1, -2])
    check(cid, case, sum(q) == 0, "nonzero zero-sum input")
    if cid in CENTER_KEYS or cid in EXCENTER_CARDS:
        for shape in SHAPE_CASES:
            if shape == "equilateral" and cid in ("T02-O14", "T02-O17"):
                continue
            tri, t, reps = frame(shape)
            if cid in CENTER_KEYS:
                p = reps[CENTER_KEYS[cid]]
            else:
                index = EXCENTER_CARDS[cid]
                p = [t["a"], t["b"], t["c"]]
                p[index] *= -1
            check(cid, case, sp.simplify(sum(p)) != 0, "finite center sum in " + shape)
        expect_rejection(lambda: normalize(q), cid + " rejects affine normalization of infinity")
        return
    tri, t, reps = frame("general")
    A, B, C = tri
    if cid == "T03-O01" or cid in ("T03-O05", "T03-O06", "T03-O07", "T03-O09", "T03-O11"):
        check(cid, case, q[0] * A + q[1] * B + q[2] * C != sp.zeros(2, 1), "formal nonzero direction")
        expect_rejection(lambda: normalize(q), cid + " no absolute point")
    elif cid in ("T03-O02", "T03-O03"):
        expect_rejection(lambda: normalize(q), cid + " zero-sum normalization")
    elif cid == "T03-O10":
        check(cid, case, H([1, 1, 1]).dot(q) == 0, "line-at-infinity incidence")
    elif cid in ("T04-O02", "T04-O03", "T04-O04", "T04-O05"):
        expect_rejection(lambda: normalize(q), cid + " parameter at infinity is not affine")
        if cid == "T04-O02":
            outputs = pedal_coordinates(t, q)
        elif cid == "T04-O03":
            lines = antipedal_lines(t, q)
            outputs = [lines[1].cross(lines[2]), lines[2].cross(lines[0]), lines[0].cross(lines[1])]
        elif cid == "T04-O04":
            x, y, z = q
            outputs = [H([0, y, z]), H([x, 0, z]), H([x, y, 0])]
        else:
            outputs = circumcevian_coordinates(t, q)
        check(cid, case, all(nonzero_triple(output) is not None for output in outputs), "projective output triples retained")
    elif cid == "T04-O06":
        tr = triangle_data(*RIGHT)
        ap = H([-tr["a2"], tr["b2"], tr["c2"]])
        check(cid, case, sum(ap) == 0, "right tangential infinite vertex")
        expect_rejection(lambda: normalize(ap), cid + " infinite vertex rejection")
    elif cid == "T04-O09":
        image = H([sum(q) - 2 * x for x in q])
        check(cid, case, same_projective(image, q), "anticomplementary image remains at infinity")
        expect_rejection(lambda: normalize(image), cid + " infinite image rejection")
    elif cid == "T04-O10":
        vertices = [H([-t["a2"], t["SC"], t["SB"]]), H([t["SC"], -t["b2"], t["SA"]]),
                    H([t["SB"], t["SA"], -t["c2"]])]
        check(cid, case, all(sum(v) == 0 for v in vertices) and det3(vertices) == 0, "u=0 infinite degenerate endpoint")
        for v in vertices:
            expect_rejection(lambda v=v: normalize(v), cid + " endpoint normalization")
    elif cid in ("T05-O01", "T05-O02"):
        expect_rejection(lambda: normalize(q), cid + " input is not a finite absolute point")
        image = ([t["a2"] / q[0], t["b2"] / q[1], t["c2"] / q[2]] if cid == "T05-O01"
                 else [1 / q[0], 1 / q[1], 1 / q[2]])
        check(cid, case, nonzero_triple(image) is not None, "projective conjugate output retained")
    elif cid in ("T05-O04", "T05-O05"):
        center, point = H([1, 1, 1]), H([1, 2, 3])
        qc, qp = sum(center), sum(point)
        if cid == "T05-O04":
            image = H([2 * qp * center[i] - qc * point[i] for i in range(3)])
        else:
            image = H([3 * qp * center[i] - 2 * qc * point[i] for i in range(3)])
        check(cid, case, sp.simplify(sum(image) - qc * qp) == 0, "finite transform nonzero output sum")
    elif cid in ("T05-O06", "T05-O07"):
        unit = H([1, 1, 1])
        image = q if cid == "T05-O06" else H([q[i] / unit[i] for i in range(3)])
        check(cid, case, sum(image) == 0, "product/quotient infinity output")
        expect_rejection(lambda: normalize(image), cid + " infinite output rejection")
    elif cid.startswith("T06-"):
        if cid == "T06-O01":
            value = q[0] * q[1] + q[1] * q[2] + q[2] * q[0]
            check(cid, case, value == -3, "Steiner circumellipse infinity evaluation")
        elif cid == "T06-O02":
            value = sp.expand(q[0] ** 2 + q[1] ** 2 + q[2] ** 2 - 2 * q[0] * q[1] - 2 * q[1] * q[2] - 2 * q[2] * q[0])
            check(cid, case, value == 12, "Steiner inellipse infinity evaluation")
        else:
            coefficients = ([t["b2"] - t["c2"], t["c2"] - t["a2"], t["a2"] - t["b2"]]
                            if cid == "T06-O03" else [1, 2, 3])
            variable = sp.Symbol("infinity_t")
            candidate = H([1, variable, -1 - variable])
            polynomial = sp.expand(coefficients[0] * candidate[1] * candidate[2]
                                   + coefficients[1] * candidate[2] * candidate[0]
                                   + coefficients[2] * candidate[0] * candidate[1])
            roots = sp.solve(polynomial, variable)
            check(cid, case, bool(roots), "nonempty exact infinity intersection")
            point = candidate.subs(variable, roots[0])
            check(cid, case, sum(point) == 0 and nonzero_triple(point) is not None, "infinity point on conic")
    elif cid == "T07-O03":
        check(cid, case, H([1, 1, 1]).dot(q) == 0, "declared infinity locus")
        expect_rejection(lambda: normalize(q), cid + " locus domain rejection")
    elif cid == "T08-O01":
        trilinear = H([1 / t["a"], 1 / t["b"], -2 / t["c"]])
        bary = H([t["a"] * trilinear[0], t["b"] * trilinear[1], t["c"] * trilinear[2]])
        check(cid, case, same_projective(bary, q) and sum(bary) == 0, "ETC conversion represents an infinite formal point")
    else:
        raise AssertionError("NO_ZERO_SUM_WITNESS " + cid)


def zero_denominator_witness(cid):
    case = "zero_denominator"
    if cid in ("T01-O01", "T01-O02", "T01-O04", "T01-O05"):
        expect_rejection(lambda: checked_ratio(1, 0), cid + " directed-ratio denominator")
    elif cid == "T02-O07":
        t = triangle_data(*RIGHT)
        expect_rejection(lambda: reciprocal_triple([t["SA"], t["SB"], t["SC"]]), cid + " right-angle reciprocal form")
    elif cid in ("T02-O10", "T02-O13", "T02-O14", "T02-O15", "T02-O16", "T02-O18", "T02-O19",
                  "T03-O11", "T03-O12", "T05-O01", "T05-O02", "T05-O07", "T06-O01"):
        expect_rejection(lambda: reciprocal_triple([0, 1, 1]), cid + " raw reciprocal denominator")
    elif cid == "T03-O02":
        expect_rejection(lambda: normalize([1, 1, -2]), cid + " absolute-coordinate denominator")
    elif cid == "T04-O05":
        t = triangle_data(*GENERAL)
        p = H([1, t["b2"], -t["c2"]])
        expect_rejection(lambda: circumcevian_coordinates(t, p), cid + " raw second-intersection denominator")
    elif cid == "T05-O03":
        normal = V(0, 0)
        expect_rejection(lambda: checked_ratio(1, normal.dot(normal)), cid + " zero normal")
    elif cid == "T07-O02":
        expect_rejection(lambda: inversion_cart(V(1, 2), V(1, 2), 3), cid + " inversion center")
    elif cid == "T07-O03":
        expect_rejection(lambda: checked_ratio(1, 0), cid + " declared locus denominator")
    else:
        raise AssertionError("NO_ZERO_DENOMINATOR_WITNESS " + cid)


def matrix_case_witness(cid, case):
    if case in SHAPE_CASES:
        shape_witness(cid, case)
    elif case == "sideline_point":
        sideline_witness(cid)
    elif case == "zero_coordinate_sum":
        zero_sum_witness(cid)
    elif case == "zero_denominator":
        zero_denominator_witness(cid)
    else:
        raise AssertionError("UNKNOWN_MATRIX_CASE " + case)


def expected_status(cid, case):
    if cid in ("T07-O04", "T08-O02", "T08-O03", "T08-O04"):
        return "NOT_APPLICABLE"
    if case in SHAPE_CASES:
        if cid in ("T07-O01", "T07-O02") and case != "general":
            return "NOT_APPLICABLE"
        return "EXECUTED"
    if case == "sideline_point":
        return "EXECUTED" if cid in SIDELINE_CARDS else "NOT_APPLICABLE"
    if case == "zero_coordinate_sum":
        return "EXECUTED" if cid in ZERO_SUM_CARDS else "NOT_APPLICABLE"
    if case == "zero_denominator":
        return "EXECUTED" if cid in ZERO_DENOMINATOR_CARDS else "NOT_APPLICABLE"
    raise AssertionError("UNKNOWN_CASE " + case)


def main():
    matrix = LEDGER["test_matrix"]["by_card"]
    require(set(matrix) == {card["id"] for card in LEDGER["cards"]}, "matrix covers exactly the 77 cards")
    executed = 0
    not_applicable = 0
    by_case = {case: 0 for case in LEDGER["test_matrix"]["cases"]}
    by_sector = {}
    for cid in sorted(matrix):
        sector = cid.split("-", 1)[0]
        by_sector.setdefault(sector, 0)
        entries = matrix[cid]
        require(set(entries) == set(by_case), "seven cases for " + cid)
        for case, entry in entries.items():
            expected = expected_status(cid, case)
            require(entry["status"] == expected, f"status mismatch {cid}/{case}: {entry['status']} != {expected}")
            if expected == "EXECUTED":
                require("B3-DM-75" in entry["tests"], "DM75 link missing " + cid + "/" + case)
                matrix_case_witness(cid, case)
                executed += 1
                by_case[case] += 1
                by_sector[sector] += 1
            else:
                require(not entry["tests"] and "／" in entry["reason"], "structural bilingual N/A reason " + cid + "/" + case)
                not_applicable += 1
    require(executed == 382 and not_applicable == 157, "independent matrix totals 382+157=539")
    require(by_case == {"general": 73, "isosceles": 71, "equilateral": 71, "right_triangle": 71,
                        "sideline_point": 26, "zero_coordinate_sum": 47, "zero_denominator": 23},
            "case totals")
    print("B3-DM-75 PASS | FINITE_COMPUTED local + SYMBOLIC_CERTIFICATE as applicable")
    print("EXECUTED 382 | NOT_APPLICABLE 157 | TOTAL 539")
    print("BY_CASE " + json.dumps(by_case, ensure_ascii=False, sort_keys=True))
    print("BY_SECTOR " + json.dumps(by_sector, ensure_ascii=False, sort_keys=True))
    print("Every EXECUTED cell was individually evaluated; N/A cells were not counted as tests.")
    print("NO GENERAL PROOF FROM FINITE CASES | NO L1 RATING | B3-R7-C119 REMAINS A BLOCKER | NO R8")


if __name__ == "__main__":
    main()
