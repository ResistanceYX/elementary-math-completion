#!/usr/bin/env python3
"""Round 14 equal-diagonal minimum-coordinate residue certificates.

The all-m result comes from the manual R14 residue A/B proof. Fixed-instance
SMT queries and finite grids check the compiler only; asymmetric even-sum
G(k,l) and arbitrary three-vector semilinearity remain outside that theorem.
"""

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

R6_PATH = Path(__file__).with_name(
    "第六轮窗口闭合证书生成与全局验证器·Round 6 Window-Closure Certificate Generator and Global Verifier.py"
)
SPEC = importlib.util.spec_from_file_location("round6_verifier_r14", R6_PATH)
r6 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(r6)
r5 = r6.r5
z3 = r6.z3

FORMAT = "L3-A-2D3V-R14-EQUAL-DIAGONAL-RESIDUE-V1"
SOLVER_TIMEOUT_MS = 120000
r5.SOLVER_TIMEOUT_MS = SOLVER_TIMEOUT_MS


def ls(base, periods, label):
    return {"base": tuple(base), "periods": tuple(tuple(p) for p in periods), "label": label}


def rule(m):
    assert m >= 1
    return ((1, 0), (0, 1), (m, m))


def modulus(m):
    return 2 if m == 1 else 2 * m + 2


def residues(m, delta):
    assert m >= 2 and delta in (0, 1)
    return frozenset(range(0, m)) if delta == 0 else frozenset(range(m + 1, 2 * m + 1))


def residue_audit(m):
    if m == 1:
        return {"special_R3_O_case": True}
    L = modulus(m)
    R0, R1 = residues(m, 0), residues(m, 1)
    add = lambda S, t: frozenset((r + t) % L for r in S)
    assert R1 == add(R0, m + 1)
    assert not R0 & R1
    assert not add(R0, m) & R0
    assert not add(R1, m) & R1
    assert not add(R0, -1) & R1
    assert not add(R1, -1) & R0
    assert add(R0, m) == frozenset(range(m, 2 * m))
    assert add(R1, m) == frozenset({2 * m + 1}) | frozenset(range(0, m - 1))
    return {
        "special_R3_O_case": False,
        "selector_partition_identity": True,
        "diagonal_A_disjointness": True,
        "axis_A_disjointness": True,
        "R0_size": len(R0), "R1_size": len(R1),
    }


def adjusted_residues(m, delta, disabled_residue=None, extra_residue=None):
    R = set(residues(m, delta))
    if disabled_residue is not None and disabled_residue[0] == delta:
        R.discard(disabled_residue[1])
    if extra_residue is not None and extra_residue[0] == delta:
        R.add(extra_residue[1])
    return tuple(sorted(R))


def direct_candidate(m, x, y, l_override=None, disabled_residue=None,
                     extra_residue=None, extra_point=None):
    if extra_point is not None and (x, y) == extra_point:
        return True
    if m == 1:
        return x % 2 == 0 and y % 2 == 0
    L = modulus(m) if l_override is None else l_override
    u = min(x, y)
    r = u % L
    delta = (x - y) % 2
    R = adjusted_residues(m, delta, disabled_residue, extra_residue)
    return r in R


def certificate(m, l_override=None, disabled_residue=None, extra_residue=None):
    if m == 1:
        return [ls((0, 0), ((2, 0), (0, 2)), "R3_O_even_even")]
    L = modulus(m) if l_override is None else l_override
    result = []
    for cone in ("x_le_y", "y_le_x"):
        for delta in (0, 1):
            R = adjusted_residues(m, delta, disabled_residue, extra_residue)
            for r in R:
                if cone == "x_le_y":
                    base = (r, r + delta)
                    periods = ((L, L), (0, 2))
                else:
                    base = (r + delta, r)
                    periods = ((L, L), (2, 0))
                result.append(ls(base, periods, f"{cone}_d{delta}_r{r}"))
    if disabled_residue is None and extra_residue is None:
        assert len(result) == 4 * m
    return result


def z3_residue_set(L, variable, values):
    if not values:
        return z3.BoolVal(False)
    return z3.Or(*[variable % L == r for r in values])


def direct_z3(m, x, y, l_override=None, disabled_residue=None,
              extra_residue=None, extra_point=None):
    """Quantifier-free formula, safe in both positive and negative occurrences."""
    if m == 1:
        base = z3.And(x % 2 == 0, y % 2 == 0)
    else:
        L = modulus(m) if l_override is None else l_override
        alternatives = []
        for cone in ("x_le_y", "y_le_x"):
            for delta in (0, 1):
                R = adjusted_residues(m, delta, disabled_residue, extra_residue)
                if cone == "x_le_y":
                    condition = z3.And(x <= y, (y - x) % 2 == delta)
                    member = z3_residue_set(L, x, R)
                else:
                    condition = z3.And(y <= x, (x - y) % 2 == delta)
                    member = z3_residue_set(L, y, R)
                alternatives.append(z3.And(condition, member))
        base = z3.Or(*alternatives)
    if extra_point is not None:
        px, py = extra_point
        base = z3.Or(base, z3.And(x == px, y == py))
    return z3.And(x >= 0, y >= 0, base)


def make_box(m):
    L = modulus(m)
    return 4 * L + 2 * m + 10, 3 * L + 2 * m + 12


def verify_true_instance(m):
    cert = certificate(m)
    box = make_box(m)
    moves = rule(m)
    certified = r5.enumerate_linear_sets(cert, *box)
    actual = r5.exact_p_positions(moves, *box)
    direct = {
        (x, y) for x in range(box[0]) for y in range(box[1])
        if direct_candidate(m, x, y)
    }
    if certified != actual or direct != actual:
        raise AssertionError({
            "representation_mismatch": m,
            "certificate_minus_actual": sorted(certified - actual)[:20],
            "actual_minus_certificate": sorted(actual - certified)[:20],
            "direct_minus_actual": sorted(direct - actual)[:20],
            "actual_minus_direct": sorted(actual - direct)[:20],
        })
    assert all(direct_candidate(m, x, y) == direct_candidate(m, y, x) for x, y in direct)
    candidate_function = lambda x, y: direct_z3(m, x, y)
    queries = r5.global_ab(moves, candidate_function)
    if [q["status"] for q in queries.values()] != ["unsat", "unsat"]:
        raise AssertionError({"global_failure": m, "queries": queries})
    return {
        "m": m, "L": modulus(m), "rule": [list(v) for v in moves], "box": list(box),
        "residue_audit": residue_audit(m),
        "position_comparisons_per_representation": box[0] * box[1],
        "linear_set_count": len(cert),
        "expected_linear_set_count": 1 if m == 1 else 4 * m,
        "certificate_sha256": r5.certificate_sha256(cert),
        "queries": queries,
        "finite_certificate_equals_exact_dp": True,
        "finite_direct_formula_equals_exact_dp": True,
        "coordinate_swap_invariant": True,
    }


def true_values():
    return list(range(1, 17)) + [20, 24, 31, 32, 48, 63, 64, 100]


def mutants():
    m = 3
    wrong_L = modulus(m) + 2
    yield (
        "wrong_residue_modulus", rule(m), certificate(m, l_override=wrong_L), make_box(m),
        lambda x, y: direct_z3(m, x, y, l_override=wrong_L),
    )

    m = 4
    disabled = (0, 2)
    yield (
        "missing_even_difference_residue", rule(m),
        certificate(m, disabled_residue=disabled), make_box(m),
        lambda x, y: direct_z3(m, x, y, disabled_residue=disabled),
    )

    m = 4
    extra = (0, m)
    yield (
        "wrongly_extended_even_residue_interval", rule(m),
        certificate(m, extra_residue=extra), make_box(m),
        lambda x, y: direct_z3(m, x, y, extra_residue=extra),
    )

    m = 4
    point = (m, m)
    cert = certificate(m) + [ls(point, (), "deliberate_extra_P_point")]
    yield (
        "extra_P_point_with_P_successor", rule(m), cert, make_box(m),
        lambda x, y: direct_z3(m, x, y, extra_point=point),
    )


def parameter_grid_sweep():
    values = 0
    comparisons = 0
    linear_sets = 0
    m_counts = {"special_m_1": 0, "general_m_at_least_2": 0}
    for m in range(1, 41):
        values += 1
        m_counts["special_m_1" if m == 1 else "general_m_at_least_2"] += 1
        box = make_box(m)
        actual = r5.exact_p_positions(rule(m), *box)
        direct = {
            (x, y) for x in range(box[0]) for y in range(box[1])
            if direct_candidate(m, x, y)
        }
        if actual != direct:
            raise AssertionError({
                "grid_mismatch": m,
                "actual_minus_direct": sorted(actual - direct)[:20],
                "direct_minus_actual": sorted(direct - actual)[:20],
            })
        comparisons += box[0] * box[1]
        linear_sets += len(certificate(m))
        residue_audit(m)
    return {
        "m_range": [1, 40], "parameter_values": values, "m_counts": m_counts,
        "position_comparisons": comparisons, "linear_set_count": linear_sets,
        "residue_arithmetic_audits": values,
        "mismatch_count": 0,
        "scope": "Finite implementation sweep only; all-m coverage comes from the manual R14 A/B proof.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    parser.add_argument("--skip-grid", action="store_true")
    args = parser.parse_args()

    true_records = [verify_true_instance(m) for m in true_values()]
    mutant_records = [r6.verify_mutant(*item) for item in mutants()]
    grid = None if args.skip_grid else parameter_grid_sweep()

    true_queries = [q for record in true_records for q in record["queries"].values()]
    mutant_queries = [q for record in mutant_records for q in record["queries"].values()]
    all_queries = true_queries + mutant_queries
    unknown_count = sum(q["status"] == "unknown" for q in all_queries)
    if unknown_count:
        raise AssertionError("unknown SMT state encountered")

    log = {
        "format": FORMAT,
        "mathematical_scope": (
            "R14 proves an exact minimum-coordinate residue formula for every G(m,m) "
            "with m>=1: m=1 uses R3-O and every m>=2 uses the R0/R1 global A/B proof. "
            "Asymmetric even-sum G(k,l), arbitrary three-vector T1 and general semilinearity remain open."
        ),
        "general_proof_basis": (
            "Three successor types, finite residue arithmetic, exhaustive small-minimum "
            "and large-minimum N-position coverage, then the global A/B certificate theorem."
        ),
        "general_proof_lemmas": [
            "R14_RESIDUE_ARITHMETIC", "R14_A", "R14_B", "R14_EQUAL_DIAGONAL_P",
        ],
        "solver_timeout_ms_per_query": SOLVER_TIMEOUT_MS,
        "true_instance_count": len(true_records),
        "true_global_query_count": len(true_queries),
        "true_global_unsat_count": sum(q["status"] == "unsat" for q in true_queries),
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
        "equal_diagonal_G_m_m_all_positive_m_proved": True,
        "equal_diagonal_even_sum_semilinear_certificate_proved": True,
        "equal_diagonal_complete_first_order_outcome_theory_proved": True,
        "general_even_sum_G_k_l_with_k_ne_l_proved": False,
        "general_semilinearity_proved": False,
        "general_T1_uniform_all_three_vector_inputs_proved": False,
        "new_local_L3_awarded": False,
        "completed_local_L3_count": 9,
        "round_15_started": False,
        "status": "PASS",
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(log, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    print(json.dumps({
        "status": "PASS", "true_instances": len(true_records),
        "true_global_unsat": f"{log['true_global_unsat_count']}/{len(true_queries)}",
        "mutants_rejected": log["mutants_rejected"], "unknown": unknown_count,
        "comparisons_per_representation": log["total_position_comparisons_per_representation"],
        "linear_sets": log["total_linear_sets"],
        "grid_parameter_values": None if grid is None else grid["parameter_values"],
        "grid_comparisons": None if grid is None else grid["position_comparisons"],
        "log_sha256": digest,
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
