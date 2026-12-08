#!/usr/bin/env python3
"""Round 12 even-quotient two-dimensional window certificates.

General coverage comes from the manual R12 packet/tail induction. Fixed-instance
SMT queries and finite grids check the compiler only; they are not a substitute
for that proof and do not cover the remaining reversed even-quotient region.
"""

import argparse
import hashlib
import importlib.util
import json
from functools import lru_cache
from pathlib import Path

R11_PATH = Path(__file__).with_name(
    "第十一轮商偶数全跨度静态证书生成与一般证明验证器·Round 11 Even-Quotient All-Span Static Certificate Generator and General-Proof Verifier.py"
)
SPEC = importlib.util.spec_from_file_location("round11_verifier", R11_PATH)
r11 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(r11)
r6 = r11.r6
r5 = r11.r5
z3 = r6.z3

FORMAT = "L3-A-2D3V-R12-EVEN-QUOTIENT-WINDOW-V1"
SOLVER_TIMEOUT_MS = 120000
r5.SOLVER_TIMEOUT_MS = SOLVER_TIMEOUT_MS


def ls(base, periods, label):
    return {"base": tuple(base), "periods": tuple(tuple(p) for p in periods), "label": label}


parameters = r11.parameters
f_set = r11.f_set
direct_static = r11.direct_static


@lru_cache(None)
def c_set(c, a, m):
    data = parameters(c, a)
    assert 0 <= m < data["N"]
    result = f_set(c, a)[:c * (m + 1)]
    assert len(result) == c * (m + 1)
    if m == data["N"] - 1:
        assert result == f_set(c, a)
    return result


@lru_cache(None)
def c_frozenset(c, a, m):
    return frozenset(c_set(c, a, m))


def contains(frozen, x):
    return x >= 0 and x in frozen


@lru_cache(None)
def packet_data(c, a, m):
    """Classify one c-point packet and audit its R12 band geometry."""
    data = parameters(c, a)
    assert 1 <= m < data["N"]
    F = f_set(c, a)
    D = F[c * m:c * (m + 1)]
    assert len(D) == c
    s, L = D[0], D[-1]
    band_end = s + a + c
    assert band_end <= data["R"]
    P = frozenset(F)
    assert all(x not in P for x in range(s - c, s))
    if D == tuple(range(s, s + c)):
        kind = "I_full_internal_block"
        beta = None
        later = [x for x in range(L + 1, band_end) if x in P]
        assert all(x - 2 * c >= s and x - 2 * c in P for x in later)
    else:
        kind = "II_cross_component_pair"
        matches = [
            beta for beta in range(1, c)
            if D == tuple(range(s, s + beta)) + tuple(range(s + beta + a, s + a + c))
        ]
        assert len(matches) == 1, (c, a, m, D)
        beta = matches[0]
        assert L == band_end - 1
        assert all(x not in P for x in range(L + 1, band_end))
        for x in D:
            h = x - 2 * c
            if x >= s + c:
                assert not (h >= s and h in D), (c, a, m, x, h)
    return {
        "kind": kind, "beta": beta, "D": D, "s": s, "L": L,
        "band_end": band_end, "packet_index": m,
    }


def tail_epsilon(c, a, m, u):
    """First-half tail selector, computed only from the preceding finite prefix."""
    data = parameters(c, a)
    assert 1 <= m < data["N"] and 0 <= u < a
    C = c_frozenset(c, a, m - 1)
    s = packet_data(c, a, m)["s"]
    z = s + u
    return (not contains(C, z - a - c)) and (z < a or not contains(C, z - a))


@lru_cache(None)
def tail_residues(c, a, m):
    assert 1 <= m < parameters(c, a)["N"]
    first = [u for u in range(a) if tail_epsilon(c, a, m, u)]
    second = [u + a for u in range(a) if not tail_epsilon(c, a, m, u)]
    result = tuple(sorted(first + second))
    assert len(result) == a
    return result


def tail_member(c, a, m, x):
    s = packet_data(c, a, m)["s"]
    return x >= s and (x - s) % (2 * a) in tail_residues(c, a, m)


def base_contains(c, a, row, x):
    N = parameters(c, a)["N"]
    assert 0 <= row < 2 * N
    if x < 0:
        return False
    if row == 0:
        return (x // a) % 2 == 0
    if row % 2 == 1:
        return x in c_frozenset(c, a, (row - 1) // 2)
    m = row // 2
    return x in c_frozenset(c, a, m - 1) or tail_member(c, a, m, x)


def certificate_even(c, a, d, r_override=None):
    data = parameters(c, a)
    N, H = data["N"], 2 * data["N"]
    R = data["R"] if r_override is None else r_override
    result = []
    for rho in range(d):
        for row in range(H):
            for b in f_set(c, a):
                result.append(ls(
                    (b, d * (H + row) + rho), ((R, d * H), (0, d * H)),
                    f"permanent_r{row}_b{b}_rho{rho}",
                ))
            if row == 0:
                finite = ()
            elif row % 2 == 1:
                finite = c_set(c, a, (row - 1) // 2)
            else:
                finite = c_set(c, a, row // 2 - 1)
            for b in finite:
                result.append(ls(
                    (b, d * row + rho), ((R, d * H),),
                    f"current_r{row}_b{b}_rho{rho}",
                ))
            if row == 0:
                bases = tuple(range(a))
            elif row % 2 == 0:
                m = row // 2
                s = packet_data(c, a, m)["s"]
                bases = tuple(s + u for u in tail_residues(c, a, m))
            else:
                bases = ()
            for b in bases:
                result.append(ls(
                    (b, d * row + rho), ((R, d * H), (2 * a, 0)),
                    f"tail_r{row}_b{b}_rho{rho}",
                ))
    expected = d * N * (3 * c * N + a)
    assert len(result) == expected, (c, a, d, len(result), expected)
    return result


def direct_candidate_even(c, a, d, x, y, r_override=None):
    data = parameters(c, a)
    H = 2 * data["N"]
    R = data["R"] if r_override is None else r_override
    n, _rho = divmod(y, d)
    q, row = divmod(n, H)
    j, offset = divmod(x, R)
    if j < q and offset in f_set(c, a):
        return True
    return base_contains(c, a, row, x - q * R)


def z3_c_prefix(c, a, m, x):
    return z3.Or(*[x == b for b in c_set(c, a, m)])


def z3_base_contains(c, a, row, z, disabled_tail_residue=None):
    if row == 0:
        tail = z3.And(z >= 0, (z / a) % 2 == 0)
        if disabled_tail_residue is not None:
            dr, du = disabled_tail_residue
            if dr == 0:
                tail = z3.And(tail, z % (2 * a) != du)
        return tail
    if row % 2 == 1:
        return z3_c_prefix(c, a, (row - 1) // 2, z)
    m = row // 2
    s = packet_data(c, a, m)["s"]
    residues = tail_residues(c, a, m)
    tail = z3.And(z >= s, z3.Or(*[(z - s) % (2 * a) == u for u in residues]))
    if disabled_tail_residue is not None:
        dr, du = disabled_tail_residue
        if dr == row:
            tail = z3.And(tail, (z - s) % (2 * a) != du)
    return z3.Or(z3_c_prefix(c, a, m - 1, z), tail)


def direct_z3_even(c, a, d, x, y, r_override=None,
                   disabled_permanent_phase=None, disabled_tail_residue=None):
    """Quantifier-free candidate with one combined vertical div/mod layer.

    If W=d*H, then y=d*(H*q+row)+rho is equivalently encoded by q=y/W and
    y%W=d*row+rho.  This is exactly direct_candidate_even on nonnegative
    coordinates, but avoids the former nested (y/d)/H encoding.  No auxiliary
    variable is left free, so negation in the global B query has the intended
    meaning.  Only the SMT implementation changes here.
    """
    data = parameters(c, a)
    H = 2 * data["N"]
    R = data["R"] if r_override is None else r_override
    W = d * H
    q = y / W
    phase = y % W
    j = x / R
    offset = x % R
    permanent = z3.And(j < q, z3.Or(*[offset == b for b in f_set(c, a)]))
    alternatives = []
    z = x - q * R
    for rho in range(d):
        for row in range(H):
            allowed = permanent if disabled_permanent_phase != row else z3.BoolVal(False)
            current = z3_base_contains(c, a, row, z, disabled_tail_residue)
            alternatives.append(z3.And(
                phase == d * row + rho,
                z3.Or(allowed, current),
            ))
    return z3.And(x >= 0, y >= 0, z3.Or(*alternatives))


def positive_z3_even(c, a, d, x, y):
    """Positive-occurrence linear-set encoding used only in query A.

    Free fresh variables are existential at the top-level SAT query.  This is
    valid because A contains candidate atoms only positively.  The function must
    not be placed below a negation; query B uses direct_z3_even instead.
    """
    data = parameters(c, a)
    H, R = 2 * data["N"], data["R"]
    q = z3.FreshInt("r12_positive_window_q")
    j = z3.FreshInt("r12_positive_permanent_j")
    t = z3.FreshInt("r12_positive_tail_t")
    alternatives = []
    for rho in range(d):
        for row in range(H):
            permanent = z3.And(j < q, z3.Or(*[x == j * R + b for b in f_set(c, a)]))
            terms = []
            residues = ()
            start = 0
            if row == 0:
                residues = tuple(range(a))
            elif row % 2 == 1:
                terms.extend(x == q * R + b for b in c_set(c, a, (row - 1) // 2))
            else:
                m = row // 2
                terms.extend(x == q * R + b for b in c_set(c, a, m - 1))
                start = packet_data(c, a, m)["s"]
                residues = tail_residues(c, a, m)
            if row == 0 or row % 2 == 0:
                terms.append(z3.Or(*[
                    x == q * R + start + 2 * a * t + u for u in residues
                ]))
            alternatives.append(z3.And(
                y == d * (H * q + row) + rho,
                z3.Or(permanent, z3.Or(*terms)),
            ))
    return z3.And(x >= 0, y >= 0, q >= 0, j >= 0, t >= 0, z3.Or(*alternatives))


def family_positive_z3(family, c, a, d, x, y):
    if family == "even_transpose":
        return positive_z3_even(c, a, d, y, x)
    return positive_z3_even(c, a, d, x, y)


def phase_z3_even(c, a, d, x, y, phase):
    """Candidate restricted to one exact vertical phase modulo d*H."""
    data = parameters(c, a)
    H, R = 2 * data["N"], data["R"]
    W = d * H
    row, rho = divmod(phase, d)
    assert 0 <= row < H and phase == d * row + rho
    q = y / W
    j = x / R
    offset = x % R
    z = x - q * R
    permanent = z3.And(j < q, z3.Or(*[offset == b for b in f_set(c, a)]))
    current = z3_base_contains(c, a, row, z)
    return z3.And(x >= 0, y >= 0, y % W == phase, z3.Or(permanent, current))


def family_phase_z3(family, c, a, d, x, y, phase):
    if family == "even_transpose":
        return phase_z3_even(c, a, d, y, x, phase)
    return phase_z3_even(c, a, d, x, y, phase)


def global_ab_even(family, c, a, d, rule):
    """Global A/B with polarity-correct encodings and exact B phase splitting."""
    x, y, u, v = z3.Ints("x y u v")
    legal_uv = [z3.And(x >= dx, y >= dy, u == x - dx, v == y - dy) for dx, dy in rule]
    query_a = z3.And(
        x >= 0, y >= 0, u >= 0, v >= 0,
        family_positive_z3(family, c, a, d, x, y),
        z3.Or(*legal_uv),
        family_positive_z3(family, c, a, d, u, v),
    )
    query_a_record = r5.solve_query(query_a, [x, y, u, v])

    W = d * (2 * parameters(c, a)["N"])
    phase_records = []
    for phase in range(W):
        vertical = x if family == "even_transpose" else y
        to_candidate = []
        for dx, dy in rule:
            vertical_step = dx if family == "even_transpose" else dy
            successor_phase = (phase - vertical_step) % W
            to_candidate.append(z3.And(
                x >= dx, y >= dy,
                family_phase_z3(family, c, a, d, x - dx, y - dy, successor_phase),
            ))
        query_b_phase = z3.And(
            x >= 0, y >= 0, vertical % W == phase,
            z3.Not(family_phase_z3(family, c, a, d, x, y, phase)),
            z3.Not(z3.Or(*to_candidate)),
        )
        record = r5.solve_query(query_b_phase, [x, y])
        record["phase"] = phase
        phase_records.append(record)
        if record["status"] != "unsat":
            break
    statuses = [record["status"] for record in phase_records]
    if "unknown" in statuses:
        failed = next(record for record in phase_records if record["status"] == "unknown")
        query_b_record = {
            "status": "unknown", "reason": failed.get("reason", "unknown"),
            "phase": failed["phase"], "phase_query_count": len(phase_records),
        }
    elif "sat" in statuses:
        failed = next(record for record in phase_records if record["status"] == "sat")
        query_b_record = {
            "status": "sat", "model": failed["model"], "phase": failed["phase"],
            "phase_query_count": len(phase_records),
        }
    else:
        query_b_record = {
            "status": "unsat", "phase_query_count": W, "phase_unsat_count": W,
        }
    return {
        "A_P_TO_P_COUNTEREXAMPLE": query_a_record,
        "B_N_WITHOUT_P_COUNTEREXAMPLE": query_b_record,
    }


def rule_even(c, a, d):
    return ((a, 0), (c, d), (a + c, d))


def make_box(c, a, d):
    data = parameters(c, a)
    return 4 * data["R"] + 3 * a + 2 * c + 10, d * (3 * (2 * data["N"]) + 4)


def family_candidate(family, c, a, d, x, y, **kwargs):
    if family == "even_transpose":
        return direct_candidate_even(c, a, d, y, x, **kwargs)
    return direct_candidate_even(c, a, d, x, y, **kwargs)


def family_z3(family, c, a, d, x, y, **kwargs):
    if family == "even_transpose":
        return direct_z3_even(c, a, d, y, x, **kwargs)
    return direct_z3_even(c, a, d, x, y, **kwargs)


def verify_true_instance(family, c, a, d, rule, certificate, box):
    certified = r5.enumerate_linear_sets(certificate, *box)
    actual = r5.exact_p_positions(rule, *box)
    direct = {
        (x, y) for x in range(box[0]) for y in range(box[1])
        if family_candidate(family, c, a, d, x, y)
    }
    if certified != actual or direct != actual:
        raise AssertionError({
            "representation_mismatch": (family, c, a, d),
            "certificate_minus_actual": sorted(certified - actual)[:20],
            "actual_minus_certificate": sorted(actual - certified)[:20],
            "direct_minus_actual": sorted(direct - actual)[:20],
            "actual_minus_direct": sorted(actual - direct)[:20],
        })
    queries = global_ab_even(family, c, a, d, rule)
    if [q["status"] for q in queries.values()] != ["unsat", "unsat"]:
        raise AssertionError({"global_failure": (family, c, a, d), "queries": queries})
    data = parameters(c, a)
    packet_types = {
        kind: sum(packet_data(c, a, m)["kind"] == kind for m in range(1, data["N"]))
        for kind in ("I_full_internal_block", "II_cross_component_pair")
    }
    return {
        "family": family, "c": c, "a": a, "d": d,
        "k": data["k"], "r": data["r"], "g": data["g"],
        "lambda": data["lambda"], "r_prime": data["r_prime"], "N": data["N"],
        "H": 2 * data["N"], "R": data["R"],
        "packet_types": packet_types,
        "rule": [list(move) for move in rule], "box": list(box),
        "position_comparisons_per_representation": box[0] * box[1],
        "linear_set_count": len(certificate),
        "expected_linear_set_count": d * data["N"] * (3 * c * data["N"] + a),
        "certificate_sha256": r5.certificate_sha256(certificate),
        "queries": queries,
        "finite_certificate_equals_exact_dp": True,
        "finite_direct_formula_equals_exact_dp": True,
    }


def true_instances():
    values = [
        (2, 5, 1), (2, 9, 2), (2, 13, 1),
        (3, 7, 1), (3, 8, 2), (3, 13, 1),
        (4, 9, 1), (4, 10, 2), (4, 11, 1), (4, 19, 1),
        (5, 11, 1), (5, 12, 2), (5, 14, 1), (5, 22, 1),
        (6, 14, 1), (6, 15, 2), (6, 25, 1),
        (7, 15, 1), (7, 20, 2), (7, 31, 1),
        (8, 18, 1), (8, 20, 2), (9, 21, 1), (10, 22, 1),
    ]
    for c, a, d in values:
        yield "even", c, a, d, rule_even(c, a, d), certificate_even(c, a, d), make_box(c, a, d)
    for c, a, d in [(2, 9, 1), (3, 8, 1), (5, 12, 1), (6, 15, 1)]:
        box = make_box(c, a, d)
        yield (
            "even_transpose", c, a, d, r6.transpose_rule(rule_even(c, a, d)),
            r6.transpose_certificate(certificate_even(c, a, d)), (box[1], box[0]),
        )


def static_instances():
    return [
        (2, 5), (2, 9), (3, 7), (3, 8), (4, 10), (4, 19),
        (5, 12), (5, 22), (6, 15), (7, 20), (8, 20), (10, 22),
    ]


def mutants():
    c, a, d = 5, 12, 1
    R = parameters(c, a)["R"]
    rule = rule_even(c, a, d)
    yield (
        "wrong_window_slope", rule, certificate_even(c, a, d, r_override=R + 1),
        make_box(c, a, d),
        lambda x, y: direct_z3_even(c, a, d, x, y, r_override=R + 1),
    )

    c, a, d = 3, 8, 1
    rule = rule_even(c, a, d)
    certificate = [
        item for item in certificate_even(c, a, d)
        if not item["label"].startswith("permanent_r0_")
    ]
    yield (
        "missing_permanent_blocks_in_phase_zero", rule, certificate, make_box(c, a, d),
        lambda x, y: direct_z3_even(c, a, d, x, y, disabled_permanent_phase=0),
    )

    c, a, d = 2, 5, 1
    row, residue = 4, tail_residues(c, a, 2)[0]
    s = packet_data(c, a, 2)["s"]
    label = f"tail_r{row}_b{s + residue}_rho0"
    rule = rule_even(c, a, d)
    certificate = [item for item in certificate_even(c, a, d) if item["label"] != label]
    yield (
        "missing_even_row_selector_residue", rule, certificate, make_box(c, a, d),
        lambda x, y: direct_z3_even(c, a, d, x, y, disabled_tail_residue=(row, residue)),
    )

    c, a, d = 5, 12, 1
    rule = rule_even(c, a, d)
    certificate = certificate_even(c, a, d) + [ls((a, 0), (), "deliberate_extra_P_point")]
    yield (
        "extra_P_point_with_P_successor", rule, certificate, make_box(c, a, d),
        lambda x, y: z3.Or(direct_z3_even(c, a, d, x, y), z3.And(x == a, y == 0)),
    )


def next_row(previous, a, c):
    width = len(previous)
    current = [False] * width
    for x in range(width):
        current[x] = (
            (x < a or not current[x - a])
            and (x < c or not previous[x - c])
            and (x < a + c or not previous[x - a - c])
        )
    return current


def base_packet_grid_sweep():
    values = 0
    even_rows = 0
    row_comparisons = 0
    selector_assertions = 0
    packet_types = {"I_full_internal_block": 0, "II_cross_component_pair": 0}
    gcd_reduced_values = 0
    c_counts = {}
    k_counts = {2: 0, 4: 0, 6: 0}
    for c in range(2, 13):
        c_counts[c] = 0
        for k in (2, 4, 6):
            for r in range(1, c):
                a = k * c + r
                values += 1
                c_counts[c] += 1
                k_counts[k] += 1
                data = parameters(c, a)
                if data["lambda"] < c:
                    gcd_reduced_values += 1
                for m in range(1, data["N"]):
                    packet = packet_data(c, a, m)
                    packet_types[packet["kind"]] += 1
                    assert len(tail_residues(c, a, m)) == a
                    selector_assertions += 1
                    width = packet["band_end"] + 4 * a + 10
                    previous = [x in c_frozenset(c, a, m - 1) for x in range(width)]
                    exact_even = next_row(previous, a, c)
                    exact_odd = next_row(exact_even, a, c)
                    direct_even = [base_contains(c, a, 2 * m, x) for x in range(width)]
                    if exact_even != direct_even:
                        diff = next(x for x in range(width) if exact_even[x] != direct_even[x])
                        raise AssertionError({"even_row_formula_mismatch": (c, a, m, diff)})
                    odd_points = tuple(x for x, value in enumerate(exact_odd) if value)
                    if odd_points != c_set(c, a, m):
                        raise AssertionError({
                            "odd_row_prefix_mismatch": (c, a, m),
                            "actual": odd_points[:20], "expected": c_set(c, a, m)[:20],
                        })
                    even_rows += 1
                    row_comparisons += 2 * width
    return {
        "c_range": [2, 12], "quotient_values": [2, 4, 6],
        "all_r_from_1_to_c_minus_1": True,
        "parameter_values": values, "c_counts": c_counts, "k_counts": k_counts,
        "gcd_reduced_parameter_values": gcd_reduced_values,
        "even_rows_checked": even_rows, "row_position_comparisons": row_comparisons,
        "selector_size_assertions": selector_assertions, "packet_types": packet_types,
        "mismatch_count": 0,
        "scope": "Finite formula and packet-geometry sweep; all-parameter W1 comes from the manual R12 induction.",
    }


def two_dimensional_grid_sweep():
    values = 0
    comparisons = 0
    c_counts = {}
    k_counts = {2: 0, 4: 0}
    for c in range(2, 8):
        c_counts[c] = 0
        for k in (2, 4):
            for r in range(1, c):
                a = k * c + r
                values += 1
                c_counts[c] += 1
                k_counts[k] += 1
                data = parameters(c, a)
                R, H = data["R"], 2 * data["N"]
                width, height = 3 * R + 2 * a + 10, 2 * H + 4
                actual = r5.exact_p_positions(rule_even(c, a, 1), width, height)
                direct = {
                    (x, y) for x in range(width) for y in range(height)
                    if direct_candidate_even(c, a, 1, x, y)
                }
                if actual != direct:
                    raise AssertionError({
                        "two_dimensional_grid_mismatch": (c, a),
                        "actual_minus_direct": sorted(actual - direct)[:20],
                        "direct_minus_actual": sorted(actual - direct)[:20],
                    })
                comparisons += width * height
    return {
        "c_range": [2, 7], "quotient_values": [2, 4],
        "all_r_from_1_to_c_minus_1": True, "normalized_d": 1,
        "parameter_values": values, "c_counts": c_counts, "k_counts": k_counts,
        "position_comparisons": comparisons, "mismatch_count": 0,
        "scope": "Finite two-dimensional implementation sweep only.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    parser.add_argument("--skip-grid", action="store_true")
    args = parser.parse_args()

    true_records = [verify_true_instance(*item) for item in true_instances()]
    static_records = [r11.verify_static_instance(c, a) for c, a in static_instances()]
    mutant_records = [r6.verify_mutant(*item) for item in mutants()]
    base_grid = None if args.skip_grid else base_packet_grid_sweep()
    two_d_grid = None if args.skip_grid else two_dimensional_grid_sweep()

    true_queries = [q for record in true_records for q in record["queries"].values()]
    static_queries = [q for record in static_records for q in record["queries"].values()]
    mutant_queries = [q for record in mutant_records for q in record["queries"].values()]
    all_queries = true_queries + static_queries + mutant_queries
    true_b_phase_query_count = sum(
        record["queries"]["B_N_WITHOUT_P_COUNTEREXAMPLE"].get("phase_query_count", 1)
        for record in true_records
    )
    true_b_phase_unsat_count = sum(
        record["queries"]["B_N_WITHOUT_P_COUNTEREXAMPLE"].get("phase_unsat_count", 0)
        for record in true_records
    )
    unknown_count = sum(q["status"] == "unknown" for q in all_queries)
    if unknown_count:
        raise AssertionError("unknown SMT state encountered")

    log = {
        "format": FORMAT,
        "mathematical_scope": (
            "R12 proves W1 and the complete two-dimensional window for every c>=2 and "
            "a=kc+r with even k>=2 and 0<r<c, for every d>=1 and coordinate transposes. "
            "Together with prior rounds this covers all c<=a. The reversed region "
            "c=Ka+r with even K>=2 and 0<r<a remains open."
        ),
        "general_proof_basis": (
            "Manual component run/packet decomposition, two packet geometries, finite "
            "first-half selector and complementary second half, then the R12 odd-row "
            "band induction and R6 window closure."
        ),
        "general_proof_lemmas": [
            "R12_COMPONENT_RUNS", "R12_PACKET_DECOMPOSITION", "R12_PACKET_GEOMETRY",
            "R12_EVEN_ROW_SELECTOR", "R12_ODD_ROW_BAND_INDUCTION", "R12_BASE_WINDOW",
            "R12_EVEN_WINDOW", "R12_HORIZONTAL_MAJOR_HEMISPHERE",
        ],
        "solver_timeout_ms_per_query": SOLVER_TIMEOUT_MS,
        "true_2d_instance_count": len(true_records),
        "true_2d_global_query_count": len(true_queries),
        "true_2d_global_unsat_count": sum(q["status"] == "unsat" for q in true_queries),
        "true_2d_B_phase_subquery_count": true_b_phase_query_count,
        "true_2d_B_phase_unsat_count": true_b_phase_unsat_count,
        "static_fixed_instance_count": len(static_records),
        "static_fixed_global_unsat_count": sum(q["status"] == "unsat" for q in static_queries),
        "mutant_count": len(mutant_records),
        "mutants_rejected": sum(
            record["rejected_by_at_least_one_global_counterexample"] for record in mutant_records
        ),
        "unknown_count": unknown_count,
        "total_2d_position_comparisons_per_representation": sum(
            record["position_comparisons_per_representation"] for record in true_records
        ),
        "total_2d_linear_sets": sum(record["linear_set_count"] for record in true_records),
        "base_packet_grid_sweep": base_grid,
        "two_dimensional_grid_sweep": two_d_grid,
        "true_2d_instances": true_records,
        "static_fixed_instances": static_records,
        "mutants": mutant_records,
        "even_W1_general_proof": True,
        "even_W2_general_proof": True,
        "even_W3_general_proof": True,
        "even_quotient_2d_all_parameters_proved": True,
        "horizontal_major_c_le_a_all_parameters_proved_with_prior_results": True,
        "reversed_even_nondividing_region_proved": False,
        "general_H_a_c_d_parameters_proved": False,
        "general_semilinearity_proved": False,
        "full_class_local_L3_awarded": False,
        "completed_local_L3_count": 8,
        "round_13_started": False,
        "remaining_region": "c=K*a+r, K>=2 even, 0<r<a; equivalently c>a with c/a having even nondividing quotient",
        "status": "PASS",
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(log, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    print(json.dumps({
        "status": "PASS", "true_2d_instances": len(true_records),
        "true_2d_global_unsat": log["true_2d_global_unsat_count"],
        "true_2d_B_phase_unsat": f"{true_b_phase_unsat_count}/{true_b_phase_query_count}",
        "static_fixed_global_unsat": log["static_fixed_global_unsat_count"],
        "mutants_rejected": log["mutants_rejected"], "unknown": unknown_count,
        "comparisons_2d_per_representation": log["total_2d_position_comparisons_per_representation"],
        "linear_sets_2d": log["total_2d_linear_sets"],
        "base_grid_parameter_values": None if base_grid is None else base_grid["parameter_values"],
        "base_grid_even_rows": None if base_grid is None else base_grid["even_rows_checked"],
        "base_grid_row_comparisons": None if base_grid is None else base_grid["row_position_comparisons"],
        "two_d_grid_parameter_values": None if two_d_grid is None else two_d_grid["parameter_values"],
        "two_d_grid_comparisons": None if two_d_grid is None else two_d_grid["position_comparisons"],
        "log_sha256": digest,
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
