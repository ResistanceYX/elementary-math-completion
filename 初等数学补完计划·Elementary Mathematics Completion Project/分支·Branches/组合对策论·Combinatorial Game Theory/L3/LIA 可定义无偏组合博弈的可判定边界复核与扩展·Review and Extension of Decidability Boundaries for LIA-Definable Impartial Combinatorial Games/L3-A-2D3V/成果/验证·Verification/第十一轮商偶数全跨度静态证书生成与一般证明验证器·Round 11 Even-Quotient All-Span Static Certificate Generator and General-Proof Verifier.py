#!/usr/bin/env python3
"""Round 11 even-quotient all-span static certificates and checks.

The all-parameter result is the manual component A/B proof in the accompanying
mathematical document. Fixed-instance SMT queries and finite grids below check
implementation only. They do not prove the missing two-dimensional W1 window.
"""

import argparse
import hashlib
import importlib.util
import json
from functools import lru_cache
from math import gcd
from pathlib import Path

R6_PATH = Path(__file__).with_name(
    "第六轮窗口闭合证书生成与全局验证器·Round 6 Window-Closure Certificate Generator and Global Verifier.py"
)
SPEC = importlib.util.spec_from_file_location("round6_verifier", R6_PATH)
r6 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(r6)
r5 = r6.r5

FORMAT = "L3-A-2D3V-R11-EVEN-QUOTIENT-STATIC-V1"
SOLVER_TIMEOUT_MS = 120000
r5.SOLVER_TIMEOUT_MS = SOLVER_TIMEOUT_MS


def ls(base, periods, label):
    return {"base": tuple(base), "periods": tuple(tuple(p) for p in periods), "label": label}


@lru_cache(None)
def parameters(c, a):
    assert c >= 2 and a > c
    k, r = divmod(a, c)
    assert k >= 2 and k % 2 == 0 and 0 < r < c
    g = gcd(c, r)
    lam = c // g
    rp = r // g
    assert lam >= 2
    N = k * lam // 2 + rp
    return {
        "c": c, "a": a, "k": k, "r": r, "g": g,
        "lambda": lam, "r_prime": rp, "N": N,
        "R": lam * (2 * a + r), "K": c * k // 2 + r,
    }


@lru_cache(None)
def component_data(c, a):
    data = parameters(c, a)
    lam = data["lambda"]
    r = data["r"]
    q = tuple(j * r // c for j in range(lam + 1))
    p = tuple(j * r % c for j in range(lam + 1))
    b = tuple(2 * a * j + c * q[j] for j in range(lam))
    ell = tuple(a + c * (q[j + 1] - q[j]) for j in range(lam - 1)) + (a,)
    assert q[0] == p[0] == 0 and q[-1] == data["r_prime"] and p[-1] == 0
    assert p[-2] == c - r and q[-2] == data["r_prime"] - 1
    assert b[-1] + ell[-1] == data["R"] - a - c
    for j in range(lam - 1):
        assert q[j + 1] - q[j] in (0, 1)
        assert p[j + 1] == p[j] + r - c * (q[j + 1] - q[j])
        assert b[j] + ell[j] == b[j + 1] - a
    return {"q": q, "p": p, "b": b, "ell": ell}


@lru_cache(None)
def components(c, a):
    data = parameters(c, a)
    geo = component_data(c, a)
    result = []
    for j in range(data["lambda"]):
        pts = tuple(
            geo["b"][j] + u
            for u in range(geo["ell"][j])
            if (u + geo["p"][j]) % (2 * c) < c
        )
        assert len(pts) == data["K"], (c, a, j, len(pts), data["K"])
        result.append(pts)
    return tuple(result)


@lru_cache(None)
def f_set(c, a):
    data = parameters(c, a)
    F = tuple(sorted(point for comp in components(c, a) for point in comp))
    assert len(F) == len(set(F)) == c * data["N"]
    assert F[:c] == tuple(range(c))
    return F


def static_certificate(c, a, r_override=None):
    data = parameters(c, a)
    R = data["R"] if r_override is None else r_override
    return [ls((b,), ((R,),), f"static_b{b}") for b in f_set(c, a)]


def direct_static(c, a, x, r_override=None, disabled_component=None,
                  disabled_point=None, extra_point=None):
    data = parameters(c, a)
    R = data["R"] if r_override is None else r_override
    if extra_point is not None and x == extra_point:
        return True
    offset = x % R
    if disabled_point is not None and offset == disabled_point:
        return False
    if disabled_component is None:
        return offset in f_set(c, a)
    return any(
        j != disabled_component and offset in comp
        for j, comp in enumerate(components(c, a))
    )


def box_width(c, a):
    data = parameters(c, a)
    return 4 * data["R"] + a + c + 5


def verify_static_instance(c, a):
    data = parameters(c, a)
    R, F = data["R"], f_set(c, a)
    width = box_width(c, a)
    certificate = static_certificate(c, a)
    certified = r5.enumerate_linear_sets(certificate, width)
    actual = {x for x, value in enumerate(r6.exact_static((c, a, a + c), width)) if value}
    direct = {x for x in range(width) if direct_static(c, a, x)}
    if certified != actual or direct != actual:
        raise AssertionError({
            "static_representation_mismatch": (c, a),
            "certificate_minus_actual": sorted(certified - actual)[:20],
            "actual_minus_certificate": sorted(actual - certified)[:20],
            "direct_minus_actual": sorted(direct - actual)[:20],
            "actual_minus_direct": sorted(actual - direct)[:20],
        })
    queries = r6.global_ab_static_moves((c, a, a + c), R, F)
    if [q["status"] for q in queries.values()] != ["unsat", "unsat"]:
        raise AssertionError({"static_global_failure": (c, a), "queries": queries})
    return {
        "c": c, "a": a, "k": data["k"], "r": data["r"], "g": data["g"],
        "lambda": data["lambda"], "r_prime": data["r_prime"],
        "N": data["N"], "K": data["K"], "R": R,
        "F_size": len(F), "component_count": len(components(c, a)),
        "component_sizes": [len(comp) for comp in components(c, a)],
        "component_lengths": list(component_data(c, a)["ell"]),
        "box_width": width,
        "position_comparisons_per_representation": width,
        "linear_set_count": len(certificate),
        "expected_linear_set_count": c * data["N"],
        "certificate_sha256": r5.certificate_sha256(certificate),
        "queries": queries,
        "finite_certificate_equals_exact_dp": True,
        "finite_direct_formula_equals_exact_dp": True,
    }


def verify_static_mutant(name, c, a, R, F, width, candidate):
    actual = {x for x, value in enumerate(r6.exact_static((c, a, a + c), width)) if value}
    certified = {x for x in range(width) if candidate(x)}
    if certified == actual:
        raise AssertionError({"mutant_has_no_finite_difference": name})
    queries = r6.global_ab_static_moves((c, a, a + c), R, F)
    statuses = [q["status"] for q in queries.values()]
    if "sat" not in statuses or "unknown" in statuses:
        raise AssertionError({"mutant_rejection_failed": name, "queries": queries})
    return {
        "name": name, "c": c, "a": a, "R": R, "F_size": len(F),
        "box_width": width,
        "finite_difference_count_in_box": len(certified.symmetric_difference(actual)),
        "finite_difference_witnesses": {
            "certificate_minus_actual": sorted(certified - actual)[:20],
            "actual_minus_certificate": sorted(actual - certified)[:20],
        },
        "queries": queries,
        "rejected_by_at_least_one_global_counterexample": True,
    }


def static_instances():
    return [
        (2, 5), (2, 9), (2, 13),
        (3, 7), (3, 8), (3, 13),
        (4, 9), (4, 10), (4, 11), (4, 19),
        (5, 11), (5, 12), (5, 13), (5, 14), (5, 22), (5, 34),
        (6, 14), (6, 15), (6, 16), (6, 25),
        (7, 15), (7, 20), (7, 31),
        (8, 18), (8, 20), (8, 39),
        (9, 21), (9, 37),
        (10, 22), (10, 49),
        (11, 32), (12, 30),
    ]


def mutants():
    c, a = 5, 12
    R = parameters(c, a)["R"] + 1
    width = box_width(c, a)
    yield (
        "wrong_period", c, a, R, f_set(c, a), width,
        lambda x: direct_static(c, a, x, r_override=R),
    )

    c, a = 5, 12
    R = parameters(c, a)["R"]
    F = tuple(sorted(
        point for j, comp in enumerate(components(c, a)) if j != 1 for point in comp
    ))
    yield (
        "missing_second_component", c, a, R, F, box_width(c, a),
        lambda x: direct_static(c, a, x, disabled_component=1),
    )

    c, a = 4, 9
    R = parameters(c, a)["R"]
    F = f_set(c, a)[1:]
    yield (
        "missing_zero_P_point", c, a, R, F, box_width(c, a),
        lambda x: direct_static(c, a, x, disabled_point=0),
    )

    c, a = 5, 12
    R = parameters(c, a)["R"]
    assert a not in f_set(c, a)
    F = tuple(sorted(f_set(c, a) + (a,)))
    yield (
        "extra_P_point_with_P_successor", c, a, R, F, box_width(c, a),
        lambda x: direct_static(c, a, x, extra_point=a),
    )


def parameter_grid_sweep():
    comparisons = 0
    values = 0
    component_assertions = 0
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
                R = data["R"]
                width = 3 * R + a + c + 5
                actual = {x for x, value in enumerate(r6.exact_static((c, a, a + c), width)) if value}
                direct = {x for x in range(width) if direct_static(c, a, x)}
                if actual != direct:
                    raise AssertionError({
                        "grid_mismatch": (c, a),
                        "actual_minus_direct": sorted(actual - direct)[:20],
                        "direct_minus_actual": sorted(direct - actual)[:20],
                    })
                for comp in components(c, a):
                    assert len(comp) == data["K"]
                    component_assertions += 1
                assert len(f_set(c, a)) == c * data["N"]
                comparisons += width
    return {
        "c_range": [2, 12], "quotient_values": [2, 4, 6],
        "all_r_from_1_to_c_minus_1": True,
        "parameter_values": values, "c_counts": c_counts, "k_counts": k_counts,
        "gcd_reduced_parameter_values": gcd_reduced_values,
        "component_count_assertions": component_assertions,
        "position_comparisons": comparisons, "mismatch_count": 0,
        "scope": "Finite implementation sweep only; all-c static coverage comes from the manual R11 component proof.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    parser.add_argument("--skip-grid", action="store_true")
    args = parser.parse_args()

    records = [verify_static_instance(c, a) for c, a in static_instances()]
    mutant_records = [verify_static_mutant(*item) for item in mutants()]
    grid = None if args.skip_grid else parameter_grid_sweep()
    true_queries = [q for record in records for q in record["queries"].values()]
    mutant_queries = [q for record in mutant_records for q in record["queries"].values()]
    all_queries = true_queries + mutant_queries
    unknown_count = sum(q["status"] == "unknown" for q in all_queries)
    if unknown_count:
        raise AssertionError("unknown SMT state encountered")

    log = {
        "format": FORMAT,
        "mathematical_scope": (
            "For every c>=2 and a=kc+r with even k>=2 and 0<r<c, R11 proves "
            "the explicit static P-set of {c,a,a+c}. W2 and W3 are proved; "
            "the two-dimensional even-quotient W1 base window remains open."
        ),
        "general_proof_basis": (
            "Manual Euclidean-component count, component A/B induction, internal/final gap "
            "coverage and final-gap W3. Finite tests below are implementation checks only."
        ),
        "general_proof_lemmas": [
            "R11_COMPONENT_COUNT", "R11_TOTAL_COUNT", "R11_PREVIOUS_COMPONENT_PHASE",
            "R11_STATIC_A", "R11_B_WITHIN_COMPONENTS", "R11_B_INTERNAL_GAPS",
            "R11_B_FINAL_GAP", "R11_EVEN_STATIC", "R11_EVEN_W3",
        ],
        "solver_timeout_ms_per_query": SOLVER_TIMEOUT_MS,
        "static_fixed_instance_count": len(records),
        "static_fixed_global_query_count": len(true_queries),
        "static_fixed_global_unsat_count": sum(q["status"] == "unsat" for q in true_queries),
        "mutant_count": len(mutant_records),
        "mutants_rejected": sum(
            record["rejected_by_at_least_one_global_counterexample"] for record in mutant_records
        ),
        "unknown_count": unknown_count,
        "total_static_position_comparisons_per_representation": sum(
            record["position_comparisons_per_representation"] for record in records
        ),
        "total_static_linear_sets": sum(record["linear_set_count"] for record in records),
        "parameter_grid_sweep": grid,
        "static_fixed_instances": records,
        "mutants": mutant_records,
        "even_quotient_static_all_c_proved_by_manual_induction": True,
        "static_layer_all_parameters_proved_with_prior_results": True,
        "even_W1_general_proof": False,
        "even_W2_general_proof": True,
        "even_W3_general_proof": True,
        "even_quotient_2d_all_parameters_proved": False,
        "general_H_a_c_d_parameters_proved": False,
        "general_semilinearity_proved": False,
        "full_class_local_L3_awarded": False,
        "completed_local_L3_count": 8,
        "round_12_started": False,
        "k_zero_candidate_scope_counterexample": {
            "c": 2, "a": 1, "k": 0, "r": 1, "R": 6, "F": [0, 2],
            "witness": "Candidate P point 2 has the legal subtraction 2 to candidate and actual P point 0.",
            "outside_formal_domain": True,
        },
        "status": "PASS",
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(log, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    print(json.dumps({
        "status": "PASS", "static_fixed_instances": len(records),
        "static_fixed_global_unsat": log["static_fixed_global_unsat_count"],
        "mutants_rejected": log["mutants_rejected"], "unknown": unknown_count,
        "comparisons_static_per_representation": log["total_static_position_comparisons_per_representation"],
        "linear_sets_static": log["total_static_linear_sets"],
        "grid_parameter_values": None if grid is None else grid["parameter_values"],
        "grid_comparisons": None if grid is None else grid["position_comparisons"],
        "log_sha256": digest,
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
