#!/usr/bin/env python3
"""Round 15 spine-and-tail certificates for G(2h,4h).

The all-h result comes from the manual R15 block-geometry A/B proof.
Fixed-instance SMT queries and finite grids check the compiler only; the
general asymmetric even-sum family and arbitrary three-vector T1 remain open.
"""

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

R6_PATH = Path(__file__).with_name(
    "第六轮窗口闭合证书生成与全局验证器·Round 6 Window-Closure Certificate Generator and Global Verifier.py"
)
SPEC = importlib.util.spec_from_file_location("round6_verifier_r15", R6_PATH)
r6 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(r6)
r5 = r6.r5
z3 = r6.z3

FORMAT = "L3-A-2D3V-R15-TWO-TO-FOUR-SPINE-TAIL-V1"
SOLVER_TIMEOUT_MS = 120000
r5.SOLVER_TIMEOUT_MS = SOLVER_TIMEOUT_MS


def ls(base, periods, label):
    return {"base": tuple(base), "periods": tuple(tuple(p) for p in periods), "label": label}


def parameters(h, h_override=None):
    assert h >= 1
    a, b = 2 * h, 4 * h
    c = a + 1
    H = 4 * h + 1 if h_override is None else h_override
    return a, b, c, H


def rule(h, transpose=False):
    a, b = 2 * h, 4 * h
    coupled = (b, a) if transpose else (a, b)
    return (1, 0), (0, 1), coupled


def geometry_audit(h):
    a, b, c, H = parameters(h)
    assert (a, b, c, H) == (2 * h, 4 * h, 2 * h + 1, 4 * h + 1)
    assert H == a + c and b == H - 1 and c == 2 * h + 1
    assert c - 2 * h == 1
    # Block interval [cj+r,cj+r+2h-1], gap g_j=cj+r+2h,
    # followed immediately by the next block start c(j+1)+r.
    for q in range(4):
        for s in range(H):
            y = q * H + s
            r = y % 2
            for j in range(4):
                start = c * j + r
                assert start + 2 * h + 1 == c * (j + 1) + r
                assert start + 2 * h - 2 + 3 == c * (j + 1) + r
            if y >= 1:
                assert (y - 1) % 2 == 1 - r
            if y >= b:
                assert (y - b) % 2 == r
    return {
        "a_eq_2h": True,
        "b_eq_4h": True,
        "H_eq_a_plus_c": True,
        "block_gap_geometry": True,
        "vertical_parity_flip": True,
        "coupled_parity_preservation": True,
    }


def transpose_certificate(cert):
    return [
        ls((item["base"][1], item["base"][0]),
           tuple((p[1], p[0]) for p in item["periods"]),
           "transpose_" + item["label"])
        for item in cert
    ]


def certificate(h, h_override=None, terminal_tail=False, missing_terminal_i=None):
    a, b, c, H = parameters(h, h_override)
    result = []
    # Nonterminal last tails. With q=2Q+alpha, r=(alpha+s) mod 2.
    terminal_s = None if terminal_tail else H - 1
    for s in range(H):
        if s == terminal_s:
            continue
        for alpha in (0, 1):
            r = (alpha + s) % 2
            result.append(ls(
                (c * alpha + r, alpha * H + s),
                ((2 * c, 2 * H), (2, 0)),
                f"tail_s{s}_qparity{alpha}",
            ))
    # Last finite block in every terminal row.
    if not terminal_tail:
        for i in range(h):
            if i == missing_terminal_i:
                continue
            for alpha in (0, 1):
                result.append(ls(
                    (c * alpha + alpha + 2 * i, alpha * H + H - 1),
                    ((2 * c, 2 * H),),
                    f"terminal_i{i}_qparity{alpha}",
                ))
    # Earlier finite blocks, permanent from the next band onward.
    for i in range(h):
        for alpha in (0, 1):
            for beta in (0, 1):
                r = (alpha + 1 + beta) % 2
                result.append(ls(
                    (c * alpha + r + 2 * i, (alpha + 1) * H + beta),
                    ((2 * c, 2 * H), (0, 2)),
                    f"permanent_i{i}_jparity{alpha}_nparity{beta}",
                ))
    if h_override is None and not terminal_tail and missing_terminal_i is None:
        assert len(result) == 14 * h
    return result


def direct_candidate(h, x, y, transpose=False, h_override=None,
                     terminal_tail=False, missing_terminal_i=None, extra_point=None):
    if extra_point is not None and (x, y) == extra_point:
        return True
    if transpose:
        return direct_candidate(
            h, y, x, False, h_override, terminal_tail,
            missing_terminal_i, extra_point=None,
        )
    a, b, c, H = parameters(h, h_override)
    q, s = divmod(y, H)
    r = y % 2
    z = x - r
    terminal = s == H - 1 and not terminal_tail
    prior = False
    if z >= 0:
        j, w = divmod(z, c)
        in_block = w <= 2 * h - 2 and w % 2 == 0
        if terminal:
            if not (in_block and z < c * (q + 1)):
                return False
            if missing_terminal_i is not None and z >= c * q and w == 2 * missing_terminal_i:
                return False
            return True
        prior = in_block and j < q
    elif terminal:
        return False
    start = c * q + r
    return prior or (x >= start and (x - start) % 2 == 0)


def direct_z3(h, x, y, transpose=False, h_override=None,
              terminal_tail=False, missing_terminal_i=None, extra_point=None):
    """Quantifier-free formula, safe in positive and negative occurrences."""
    if transpose:
        base = direct_z3(
            h, y, x, False, h_override, terminal_tail,
            missing_terminal_i, extra_point=None,
        )
    else:
        a, b, c, H = parameters(h, h_override)
        q = y / H
        s = y % H
        r = y % 2
        z = x - r
        w = z % c
        in_block = z3.And(z >= 0, w >= 0, w <= 2 * h - 2, w % 2 == 0)
        terminal_base = z3.And(in_block, z < c * (q + 1))
        if missing_terminal_i is not None:
            terminal_base = z3.And(
                terminal_base,
                z3.Not(z3.And(z >= c * q, w == 2 * missing_terminal_i)),
            )
        prior = z3.And(in_block, z < c * q)
        start = c * q + r
        nonterminal_base = z3.Or(
            prior,
            z3.And(x >= start, (x - start) % 2 == 0),
        )
        if terminal_tail:
            base = nonterminal_base
        else:
            base = z3.If(s == H - 1, terminal_base, nonterminal_base)
    base = z3.And(x >= 0, y >= 0, base)
    if extra_point is not None:
        px, py = extra_point
        base = z3.Or(base, z3.And(x == px, y == py))
    return base


def make_box(h, transpose=False):
    a, b, c, H = parameters(h)
    box = (4 * c + 2 * h + 10, 3 * H + 2 * h + 10)
    return (box[1], box[0]) if transpose else box


def symbolic_state(h, x, y, name, transpose=False, h_override=None,
                   terminal_tail=False, missing_terminal_i=None, extra_point=None):
    """Return unique top-level definitions and a division-free state formula.

    q,j,w are existential solver variables, but their defining equations are
    conjoined at query top level, never placed under a candidate negation.
    """
    original_x, original_y = x, y
    if transpose:
        x, y = y, x
    a, b, c, H = parameters(h, h_override)
    q, j, w = z3.Ints(f"{name}_q {name}_j {name}_w")
    r = y % 2
    s = y - H * q
    z = x - r
    definitions = [s >= 0, s < H, z == c * j + w, w >= 0, w < c]
    in_block = z3.And(z >= 0, w <= 2 * h - 2, w % 2 == 0)
    terminal_base = z3.And(in_block, z < c * (q + 1))
    if missing_terminal_i is not None:
        terminal_base = z3.And(
            terminal_base,
            z3.Not(z3.And(z >= c * q, w == 2 * missing_terminal_i)),
        )
    prior = z3.And(in_block, z < c * q)
    start = c * q + r
    nonterminal_base = z3.Or(
        prior,
        z3.And(x >= start, (x - start) % 2 == 0),
    )
    if terminal_tail:
        base = nonterminal_base
    else:
        base = z3.If(s == H - 1, terminal_base, nonterminal_base)
    if extra_point is not None:
        px, py = extra_point
        base = z3.Or(base, z3.And(original_x == px, original_y == py))
    return definitions, base, [q, j, w]


def global_ab_split(h, moves, transpose=False, **options):
    """Four A/B queries with unique auxiliary definitions outside negation."""
    assert moves[0] == (1, 0) and moves[1] == (0, 1)
    x, y = z3.Ints("x y")
    results = {}
    action_names = (
        "A_HORIZONTAL_P_TO_P_COUNTEREXAMPLE",
        "A_VERTICAL_P_TO_P_COUNTEREXAMPLE",
        "A_COUPLED_P_TO_P_COUNTEREXAMPLE",
    )
    for name, (dx, dy) in zip(action_names, moves):
        definitions, current, current_vars = symbolic_state(
            h, x, y, "current", transpose=transpose, **options,
        )
        succ_definitions, successor, succ_vars = symbolic_state(
            h, x - dx, y - dy, "successor", transpose=transpose, **options,
        )
        query = z3.And(
            x >= 0, y >= 0, x >= dx, y >= dy,
            *definitions, *succ_definitions, current, successor,
        )
        results[name] = r5.solve_query(query, [x, y] + current_vars + succ_vars)

    definitions, current, current_vars = symbolic_state(
        h, x, y, "current", transpose=transpose, **options,
    )
    all_definitions = list(definitions)
    all_vars = [x, y] + current_vars
    winning = []
    for index, (dx, dy) in enumerate(moves):
        succ_definitions, successor, succ_vars = symbolic_state(
            h, x - dx, y - dy, f"successor_{index}", transpose=transpose, **options,
        )
        all_definitions.extend(succ_definitions)
        all_vars.extend(succ_vars)
        winning.append(z3.And(x >= dx, y >= dy, successor))
    query_b = z3.And(
        x >= 0, y >= 0, *all_definitions,
        z3.Not(current), z3.Not(z3.Or(*winning)),
    )
    results["B_N_WITHOUT_P_COUNTEREXAMPLE"] = r5.solve_query(query_b, all_vars)
    return results


def verify_mutant_split(name, h, moves, cert, box, options):
    certified = r5.enumerate_linear_sets(cert, *box)
    actual = r5.exact_p_positions(moves, *box)
    if certified == actual:
        raise AssertionError({"mutant_has_no_finite_difference": name})
    queries = global_ab_split(h, moves, **options)
    statuses = [record["status"] for record in queries.values()]
    if "sat" not in statuses or "unknown" in statuses:
        raise AssertionError({"mutant_rejection_failed": name, "queries": queries})
    return {
        "name": name,
        "rule": [list(move) for move in moves],
        "box": list(box),
        "finite_difference_count_in_box": len(certified.symmetric_difference(actual)),
        "finite_difference_witnesses": {
            "certificate_minus_actual": sorted(certified - actual)[:20],
            "actual_minus_certificate": sorted(actual - certified)[:20],
        },
        "queries": queries,
        "rejected_by_at_least_one_global_counterexample": True,
    }


def representation_equivalence_query(h, transpose=False):
    x, y = z3.Ints("x y")
    definitions, state_formula, state_vars = symbolic_state(
        h, x, y, "equivalence", transpose=transpose,
    )
    inline_formula = direct_z3(h, x, y, transpose=transpose)
    query = z3.And(
        x >= 0, y >= 0, *definitions,
        z3.Xor(state_formula, inline_formula),
    )
    return r5.solve_query(query, [x, y] + state_vars)


def verify_true_instance(h, transpose=False):
    cert = certificate(h)
    if transpose:
        cert = transpose_certificate(cert)
    box = make_box(h, transpose)
    moves = rule(h, transpose)
    certified = r5.enumerate_linear_sets(cert, *box)
    actual = r5.exact_p_positions(moves, *box)
    direct = {
        (x, y) for x in range(box[0]) for y in range(box[1])
        if direct_candidate(h, x, y, transpose=transpose)
    }
    if certified != actual or direct != actual:
        raise AssertionError({
            "representation_mismatch": {"h": h, "transpose": transpose},
            "certificate_minus_actual": sorted(certified - actual)[:20],
            "actual_minus_certificate": sorted(actual - certified)[:20],
            "direct_minus_actual": sorted(direct - actual)[:20],
            "actual_minus_direct": sorted(actual - direct)[:20],
        })
    representation_query = representation_equivalence_query(h, transpose)
    if representation_query["status"] != "unsat":
        raise AssertionError({
            "representation_equivalence_failure": h,
            "transpose": transpose,
            "query": representation_query,
        })
    queries = global_ab_split(h, moves, transpose=transpose)
    if [q["status"] for q in queries.values()] != ["unsat"] * 4:
        raise AssertionError({"global_failure": h, "transpose": transpose, "queries": queries})
    return {
        "h": h,
        "orientation": "transpose_G_4h_2h" if transpose else "original_G_2h_4h",
        "rule": [list(v) for v in moves],
        "box": list(box),
        "geometry_audit": geometry_audit(h),
        "position_comparisons_per_representation": box[0] * box[1],
        "linear_set_count": len(cert),
        "expected_linear_set_count": 14 * h,
        "certificate_sha256": r5.certificate_sha256(cert),
        "representation_equivalence_query": representation_query,
        "auxiliary_definitions_outside_negation": True,
        "queries": queries,
        "finite_certificate_equals_exact_dp": True,
        "finite_direct_formula_equals_exact_dp": True,
    }


def true_values():
    return list(range(1, 13)) + [16, 24, 31, 32, 48, 63, 64, 100]


def mutants():
    h = 3
    wrong_H = parameters(h)[3] + 2
    yield (
        "wrong_band_modulus", h, rule(h), certificate(h, h_override=wrong_H),
        make_box(h), {"h_override": wrong_H},
    )

    h = 2
    missing = 0
    yield (
        "missing_terminal_block_orbit", h, rule(h),
        certificate(h, missing_terminal_i=missing), make_box(h),
        {"missing_terminal_i": missing},
    )

    h = 2
    yield (
        "wrongly_extended_terminal_tail", h, rule(h),
        certificate(h, terminal_tail=True), make_box(h), {"terminal_tail": True},
    )

    h = 1
    point = (1, 0)
    cert = certificate(h) + [ls(point, (), "deliberate_extra_P_point")]
    yield (
        "extra_P_point_with_P_successor", h, rule(h), cert, make_box(h),
        {"extra_point": point},
    )


def parameter_grid_sweep():
    comparisons = 0
    orientation_instances = 0
    linear_sets = 0
    for h in range(1, 41):
        geometry_audit(h)
        linear_sets += len(certificate(h))
        for transpose in (False, True):
            box = make_box(h, transpose)
            actual = r5.exact_p_positions(rule(h, transpose), *box)
            direct = {
                (x, y) for x in range(box[0]) for y in range(box[1])
                if direct_candidate(h, x, y, transpose=transpose)
            }
            if actual != direct:
                raise AssertionError({
                    "grid_mismatch": {"h": h, "transpose": transpose},
                    "actual_minus_direct": sorted(actual - direct)[:20],
                    "direct_minus_actual": sorted(direct - actual)[:20],
                })
            comparisons += box[0] * box[1]
            orientation_instances += 1
    return {
        "h_range": [1, 40],
        "parameter_values": 40,
        "orientations_per_parameter": 2,
        "orientation_instances": orientation_instances,
        "position_comparisons": comparisons,
        "linear_set_count_original_orientation": linear_sets,
        "block_geometry_audits": 40,
        "mismatch_count": 0,
        "scope": "Finite implementation sweep only; all-h coverage comes from the manual R15 A/B proof.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    parser.add_argument("--skip-grid", action="store_true")
    args = parser.parse_args()

    true_records = [
        verify_true_instance(h, transpose)
        for h in true_values()
        for transpose in (False, True)
    ]
    mutant_records = [verify_mutant_split(*item) for item in mutants()]
    grid = None if args.skip_grid else parameter_grid_sweep()

    true_queries = [q for record in true_records for q in record["queries"].values()]
    representation_queries = [record["representation_equivalence_query"] for record in true_records]
    mutant_queries = [q for record in mutant_records for q in record["queries"].values()]
    all_queries = true_queries + representation_queries + mutant_queries
    unknown_count = sum(q["status"] == "unknown" for q in all_queries)
    if unknown_count:
        raise AssertionError("unknown SMT state encountered")

    log = {
        "format": FORMAT,
        "mathematical_scope": (
            "R15 proves the exact spine-and-tail row formula for every G(2h,4h) with h>=1 "
            "and its coordinate transpose G(4h,2h), with an explicit 14h-linear-set certificate. "
            "The general asymmetric even-sum family and arbitrary three-vector T1 remain open."
        ),
        "general_proof_basis": (
            "R15 block geometry, horizontal A, consecutive-row vertical disjointness, "
            "coupled odd-offset A, exhaustive nonterminal and terminal B coverage, "
            "then the global A/B certificate theorem and the three-part linear-set splice."
        ),
        "general_proof_lemmas": [
            "R15_BLOCK_GEOMETRY", "R15_HORIZONTAL_A", "R15_VERTICAL_A",
            "R15_COUPLED_A", "R15_B_NONTERMINAL", "R15_B_TERMINAL",
            "R15_RATIO_TWO_FOUR_P", "R15_SEMILINEAR_CERTIFICATE",
        ],
        "solver_timeout_ms_per_query": SOLVER_TIMEOUT_MS,
        "parameter_values": true_values(),
        "orientations_per_parameter": 2,
        "true_instance_count": len(true_records),
        "true_global_query_count": len(true_queries),
        "true_global_unsat_count": sum(q["status"] == "unsat" for q in true_queries),
        "representation_equivalence_query_count": len(representation_queries),
        "representation_equivalence_unsat_count": sum(
            q["status"] == "unsat" for q in representation_queries
        ),
        "auxiliary_state_definitions_outside_negation": True,
        "mutant_count": len(mutant_records),
        "mutants_rejected": sum(
            record["rejected_by_at_least_one_global_counterexample"] for record in mutant_records
        ),
        "unknown_count": unknown_count,
        "total_position_comparisons_per_representation": sum(
            record["position_comparisons_per_representation"] for record in true_records
        ),
        "total_linear_sets": sum(record["linear_set_count"] for record in true_records),
        "parameter_grid_sweep": grid,
        "true_instances": true_records,
        "mutants": mutant_records,
        "two_to_four_G_2h_4h_all_positive_h_proved": True,
        "two_to_four_coordinate_transposes_proved": True,
        "two_to_four_semilinear_certificate_proved": True,
        "two_to_four_complete_first_order_outcome_theory_proved": True,
        "all_non_equal_even_sum_G_k_l_proved": False,
        "general_even_sum_G_k_l_with_k_ne_l_proved": False,
        "general_semilinearity_proved": False,
        "general_T1_uniform_all_three_vector_inputs_proved": False,
        "new_local_L3_awarded": False,
        "completed_local_L3_count": 9,
        "round_16_started": False,
        "status": "PASS",
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(log, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    print(json.dumps({
        "status": "PASS",
        "parameter_values": len(true_values()),
        "true_instances": len(true_records),
        "true_global_unsat": f"{log['true_global_unsat_count']}/{len(true_queries)}",
        "representation_equivalence_unsat": (
            f"{log['representation_equivalence_unsat_count']}/{len(representation_queries)}"
        ),
        "mutants_rejected": log["mutants_rejected"],
        "unknown": unknown_count,
        "comparisons_per_representation": log["total_position_comparisons_per_representation"],
        "linear_sets": log["total_linear_sets"],
        "grid_parameter_values": None if grid is None else grid["parameter_values"],
        "grid_orientation_instances": None if grid is None else grid["orientation_instances"],
        "grid_comparisons": None if grid is None else grid["position_comparisons"],
        "log_sha256": digest,
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
