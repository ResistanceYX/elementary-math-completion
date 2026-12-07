#!/usr/bin/env python3
"""Unified Round 3 decision procedure for L3-A-CDS.

The mathematical completeness theorem uses a complete Presburger procedure.
This executable uses Z3 and preserves UNKNOWN instead of converting it to a
Boolean answer. All quantified variables range over natural numbers.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Mapping, Sequence

import z3


class InputError(ValueError):
    pass


@dataclass(frozen=True)
class Const:
    value: int


@dataclass(frozen=True)
class Var:
    name: str


@dataclass(frozen=True)
class Add:
    left: object
    right: object


@dataclass(frozen=True)
class Scale:
    coefficient: int
    term: object


@dataclass(frozen=True)
class BoolConst:
    value: bool


@dataclass(frozen=True)
class Compare:
    op: str
    left: object
    right: object


@dataclass(frozen=True)
class Pred:
    name: str
    args: tuple


@dataclass(frozen=True)
class Not:
    body: object


@dataclass(frozen=True)
class And:
    parts: tuple


@dataclass(frozen=True)
class Or:
    parts: tuple


@dataclass(frozen=True)
class Imp:
    left: object
    right: object


@dataclass(frozen=True)
class Iff:
    left: object
    right: object


@dataclass(frozen=True)
class Quant:
    kind: str
    variables: tuple[str, ...]
    body: object


def conj(parts: Iterable[object]) -> object:
    flattened: list[object] = []
    for part in parts:
        if isinstance(part, BoolConst):
            if not part.value:
                return BoolConst(False)
            continue
        if isinstance(part, And):
            flattened.extend(part.parts)
        else:
            flattened.append(part)
    if not flattened:
        return BoolConst(True)
    if len(flattened) == 1:
        return flattened[0]
    return And(tuple(flattened))


def disj(parts: Iterable[object]) -> object:
    flattened: list[object] = []
    for part in parts:
        if isinstance(part, BoolConst):
            if part.value:
                return BoolConst(True)
            continue
        if isinstance(part, Or):
            flattened.extend(part.parts)
        else:
            flattened.append(part)
    if not flattened:
        return BoolConst(False)
    if len(flattened) == 1:
        return flattened[0]
    return Or(tuple(flattened))


def eq(left: object, right: object) -> Compare:
    return Compare("=", left, right)


def term_vars(term: object) -> set[str]:
    if isinstance(term, Var):
        return {term.name}
    if isinstance(term, Add):
        return term_vars(term.left) | term_vars(term.right)
    if isinstance(term, Scale):
        return term_vars(term.term)
    if isinstance(term, Const):
        return set()
    raise TypeError(term)


def free_vars(formula: object) -> set[str]:
    if isinstance(formula, BoolConst):
        return set()
    if isinstance(formula, Compare):
        return term_vars(formula.left) | term_vars(formula.right)
    if isinstance(formula, Pred):
        result: set[str] = set()
        for arg in formula.args:
            result |= term_vars(arg)
        return result
    if isinstance(formula, Not):
        return free_vars(formula.body)
    if isinstance(formula, (And, Or)):
        result: set[str] = set()
        for part in formula.parts:
            result |= free_vars(part)
        return result
    if isinstance(formula, (Imp, Iff)):
        return free_vars(formula.left) | free_vars(formula.right)
    if isinstance(formula, Quant):
        return free_vars(formula.body) - set(formula.variables)
    raise TypeError(formula)


def all_names(formula: object) -> set[str]:
    result = free_vars(formula)
    if isinstance(formula, Quant):
        result |= set(formula.variables)
        result |= all_names(formula.body)
    elif isinstance(formula, Not):
        result |= all_names(formula.body)
    elif isinstance(formula, (And, Or)):
        for part in formula.parts:
            result |= all_names(part)
    elif isinstance(formula, (Imp, Iff)):
        result |= all_names(formula.left) | all_names(formula.right)
    elif isinstance(formula, Pred):
        result.add(formula.name)
    return result


def predicates(formula: object) -> tuple[Pred, ...]:
    if isinstance(formula, Pred):
        return (formula,)
    if isinstance(formula, Not):
        return predicates(formula.body)
    if isinstance(formula, (And, Or)):
        return tuple(p for part in formula.parts for p in predicates(part))
    if isinstance(formula, (Imp, Iff)):
        return predicates(formula.left) + predicates(formula.right)
    if isinstance(formula, Quant):
        return predicates(formula.body)
    return ()


def subst_term(term: object, mapping: Mapping[str, object]) -> object:
    if isinstance(term, Var):
        return mapping.get(term.name, term)
    if isinstance(term, Add):
        return Add(subst_term(term.left, mapping), subst_term(term.right, mapping))
    if isinstance(term, Scale):
        return Scale(term.coefficient, subst_term(term.term, mapping))
    return term


def subst_free(formula: object, mapping: Mapping[str, object]) -> object:
    """Simultaneous free-variable substitution; fresh targets prevent capture."""
    if isinstance(formula, Compare):
        return Compare(
            formula.op,
            subst_term(formula.left, mapping),
            subst_term(formula.right, mapping),
        )
    if isinstance(formula, Pred):
        return Pred(formula.name, tuple(subst_term(a, mapping) for a in formula.args))
    if isinstance(formula, Not):
        return Not(subst_free(formula.body, mapping))
    if isinstance(formula, And):
        return And(tuple(subst_free(p, mapping) for p in formula.parts))
    if isinstance(formula, Or):
        return Or(tuple(subst_free(p, mapping) for p in formula.parts))
    if isinstance(formula, Imp):
        return Imp(subst_free(formula.left, mapping), subst_free(formula.right, mapping))
    if isinstance(formula, Iff):
        return Iff(subst_free(formula.left, mapping), subst_free(formula.right, mapping))
    if isinstance(formula, Quant):
        inner = {k: v for k, v in mapping.items() if k not in formula.variables}
        return Quant(formula.kind, formula.variables, subst_free(formula.body, inner))
    return formula


def show_term(term: object) -> str:
    if isinstance(term, Const):
        return str(term.value)
    if isinstance(term, Var):
        return term.name
    if isinstance(term, Add):
        return f"(+ {show_term(term.left)} {show_term(term.right)})"
    if isinstance(term, Scale):
        return f"(* {term.coefficient} {show_term(term.term)})"
    raise TypeError(term)


def show(formula: object) -> str:
    if isinstance(formula, BoolConst):
        return "true" if formula.value else "false"
    if isinstance(formula, Compare):
        return f"({formula.op} {show_term(formula.left)} {show_term(formula.right)})"
    if isinstance(formula, Pred):
        return f"({formula.name} {' '.join(show_term(a) for a in formula.args)})"
    if isinstance(formula, Not):
        return f"(not {show(formula.body)})"
    if isinstance(formula, (And, Or)):
        op = "and" if isinstance(formula, And) else "or"
        return f"({op} {' '.join(show(p) for p in formula.parts)})"
    if isinstance(formula, Imp):
        return f"(-> {show(formula.left)} {show(formula.right)})"
    if isinstance(formula, Iff):
        return f"(<-> {show(formula.left)} {show(formula.right)})"
    if isinstance(formula, Quant):
        return f"({formula.kind} ({' '.join(formula.variables)}) {show(formula.body)})"
    raise TypeError(formula)


TOKEN_RE = re.compile(
    r"\s*(<->|->|<=|>=|!=|\d+|[A-Za-z_][A-Za-z0-9_]*|[()+,.*<>=])"
)


def tokenize(text: str) -> list[str]:
    tokens: list[str] = []
    position = 0
    while position < len(text):
        match = TOKEN_RE.match(text, position)
        if not match:
            if text[position:].strip() == "":
                position = len(text)
                break
            raise InputError(f"Invalid token at character {position}")
        tokens.append(match.group(1))
        position = match.end()
    return tokens


class Parser:
    def __init__(self, text: str):
        self.text = text
        self.tokens = tokenize(text)
        self.position = 0

    def peek(self, offset: int = 0) -> str | None:
        index = self.position + offset
        return self.tokens[index] if index < len(self.tokens) else None

    def accept(self, token: str) -> bool:
        if self.peek() == token:
            self.position += 1
            return True
        return False

    def expect(self, token: str) -> None:
        if not self.accept(token):
            raise InputError(f"Expected {token!r} at token {self.position}, got {self.peek()!r}")

    def parse(self) -> object:
        if not self.tokens:
            raise InputError("Empty formula")
        result = self.parse_iff()
        if self.position != len(self.tokens):
            raise InputError(f"Unexpected token {self.peek()!r} at {self.position}")
        return result

    def parse_iff(self) -> object:
        left = self.parse_imp()
        while self.accept("<->"):
            left = Iff(left, self.parse_imp())
        return left

    def parse_imp(self) -> object:
        left = self.parse_or()
        if self.accept("->"):
            return Imp(left, self.parse_imp())
        return left

    def parse_or(self) -> object:
        parts = [self.parse_and()]
        while self.accept("or"):
            parts.append(self.parse_and())
        return parts[0] if len(parts) == 1 else Or(tuple(parts))

    def parse_and(self) -> object:
        parts = [self.parse_unary()]
        while self.accept("and"):
            parts.append(self.parse_unary())
        return parts[0] if len(parts) == 1 else And(tuple(parts))

    def parse_unary(self) -> object:
        if self.accept("not"):
            return Not(self.parse_unary())
        if self.peek() in ("forall", "exists"):
            kind = self.peek()
            self.position += 1
            variables: list[str] = []
            while self.peek() != ".":
                name = self.peek()
                if name is None or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
                    raise InputError("Expected a quantified variable")
                if name in ("forall", "exists", "and", "or", "not", "true", "false"):
                    raise InputError("Reserved word cannot be a variable")
                variables.append(name)
                self.position += 1
                self.accept(",")
            if len(set(variables)) != len(variables):
                raise InputError("Repeated variable in one quantifier binding list")
            self.expect(".")
            return Quant(kind, tuple(variables), self.parse_iff())
        return self.parse_atom()

    def parse_atom(self) -> object:
        if self.accept("true"):
            return BoolConst(True)
        if self.accept("false"):
            return BoolConst(False)
        if self.peek() == "(":
            saved = self.position
            try:
                self.position += 1
                body = self.parse_iff()
                self.expect(")")
                return body
            except InputError:
                self.position = saved
        name = self.peek()
        if (
            name is not None
            and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name)
            and self.peek(1) == "("
        ):
            self.position += 2
            args: list[object] = []
            if not self.accept(")"):
                while True:
                    args.append(self.parse_term())
                    if self.accept(")"):
                        break
                    self.expect(",")
            return Pred(name, tuple(args))
        left = self.parse_term()
        op = self.peek()
        if op not in ("=", "!=", "<", "<=", ">", ">="):
            raise InputError(f"Expected a comparison at token {self.position}")
        self.position += 1
        right = self.parse_term()
        comparison = Compare(op if op != "!=" else "=", left, right)
        return Not(comparison) if op == "!=" else comparison

    def parse_term(self) -> object:
        left = self.parse_product()
        while self.accept("+"):
            left = Add(left, self.parse_product())
        return left

    def parse_product(self) -> object:
        left = self.parse_term_atom()
        while self.accept("*"):
            right = self.parse_term_atom()
            if isinstance(left, Const) and isinstance(right, Const):
                left = Const(left.value * right.value)
            elif isinstance(left, Const):
                left = Scale(left.value, right)
            elif isinstance(right, Const):
                left = Scale(right.value, left)
            else:
                raise InputError("Only multiplication by a numeric constant is allowed")
        return left

    def parse_term_atom(self) -> object:
        token = self.peek()
        if token is None:
            raise InputError("Unexpected end of term")
        if token.isdigit():
            self.position += 1
            return Const(int(token))
        if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", token):
            if token in ("forall", "exists", "and", "or", "not", "true", "false"):
                raise InputError(f"Reserved word {token!r} in term")
            self.position += 1
            return Var(token)
        if self.accept("("):
            term = self.parse_term()
            self.expect(")")
            return term
        raise InputError(f"Invalid term atom {token!r}")


def parse_formula(text: str) -> object:
    return Parser(text).parse()


class Z3Encoder:
    def __init__(self):
        self.counter = 0
        self.free: dict[str, z3.ArithRef] = {}

    def term(self, term: object, env: Mapping[str, z3.ArithRef]) -> z3.ArithRef:
        if isinstance(term, Const):
            return z3.IntVal(term.value)
        if isinstance(term, Var):
            if term.name in env:
                return env[term.name]
            if term.name not in self.free:
                self.free[term.name] = z3.Int(f"free_{term.name}")
            return self.free[term.name]
        if isinstance(term, Add):
            return self.term(term.left, env) + self.term(term.right, env)
        if isinstance(term, Scale):
            return term.coefficient * self.term(term.term, env)
        raise TypeError(term)

    def formula(self, formula: object, env: Mapping[str, z3.ArithRef] | None = None) -> z3.BoolRef:
        env = {} if env is None else env
        if isinstance(formula, BoolConst):
            return z3.BoolVal(formula.value)
        if isinstance(formula, Compare):
            left = self.term(formula.left, env)
            right = self.term(formula.right, env)
            operations = {
                "=": lambda: left == right,
                "<": lambda: left < right,
                "<=": lambda: left <= right,
                ">": lambda: left > right,
                ">=": lambda: left >= right,
            }
            return operations[formula.op]()
        if isinstance(formula, Not):
            return z3.Not(self.formula(formula.body, env))
        if isinstance(formula, And):
            return z3.And([self.formula(p, env) for p in formula.parts])
        if isinstance(formula, Or):
            return z3.Or([self.formula(p, env) for p in formula.parts])
        if isinstance(formula, Imp):
            return z3.Implies(self.formula(formula.left, env), self.formula(formula.right, env))
        if isinstance(formula, Iff):
            return self.formula(formula.left, env) == self.formula(formula.right, env)
        if isinstance(formula, Quant):
            inner = dict(env)
            variables: list[z3.ArithRef] = []
            domains: list[z3.BoolRef] = []
            for name in formula.variables:
                self.counter += 1
                variable = z3.Int(f"__nat_{self.counter}_{name}")
                variables.append(variable)
                domains.append(variable >= 0)
                inner[name] = variable
            body = self.formula(formula.body, inner)
            domain = z3.And(domains)
            if formula.kind == "exists":
                return z3.Exists(variables, z3.And(domain, body))
            if formula.kind == "forall":
                return z3.ForAll(variables, z3.Implies(domain, body))
            raise InputError(formula.kind)
        if isinstance(formula, Pred):
            raise InputError(f"Unexpanded relation {formula.name}")
        raise TypeError(formula)


@dataclass(frozen=True)
class QueryResult:
    status: str
    reason: str = ""


class Z3Backend:
    def __init__(self, timeout_ms: int):
        self.timeout_ms = timeout_ms
        self.version = z3.get_version_string()

    def check_closed(self, formula: object) -> QueryResult:
        if free_vars(formula):
            raise InputError(f"Backend query is not closed: {sorted(free_vars(formula))}")
        solver = z3.Solver()
        solver.set("timeout", self.timeout_ms)
        solver.add(Z3Encoder().formula(formula))
        result = solver.check()
        status = str(result)
        if status == "unknown":
            return QueryResult("unknown", solver.reason_unknown())
        if status not in ("sat", "unsat"):
            return QueryResult("unknown", f"Unexpected solver result: {status}")
        return QueryResult(status)


@dataclass(frozen=True)
class Certificate:
    rule: tuple[int, ...]
    N: int
    p: int
    values: tuple[int, ...]

    def metadata(self) -> dict:
        payload = ",".join(map(str, self.values)).encode()
        return {
            "rule": list(self.rule),
            "N": self.N,
            "p": self.p,
            "M": max(self.rule),
            "table_length": len(self.values),
            "table_sha256": hashlib.sha256(payload).hexdigest(),
            "repeated_window_start": self.N,
            "repeated_window_second_start": self.N + self.p,
        }


def build_certificate(rule_input: Sequence[int]) -> Certificate:
    if not rule_input or any(
        isinstance(s, bool) or not isinstance(s, int) or s <= 0 for s in rule_input
    ):
        raise InputError(f"Invalid subtraction rule: {rule_input}")
    rule = tuple(sorted(set(rule_input)))
    M = max(rule)
    B = len(rule) + 1
    limit = B**M + M - 1
    values: list[int] = []
    for n in range(limit + 1):
        successors = {values[n - s] for s in rule if n >= s}
        value = 0
        while value in successors:
            value += 1
        values.append(value)
    seen: dict[tuple[int, ...], int] = {}
    for start in range(B**M + 1):
        window = tuple(values[start : start + M])
        if window in seen:
            N = seen[window]
            p = start - N
            return Certificate(rule, N, p, tuple(values))
        seen[window] = start
    raise AssertionError("The proved repeated-window bound was not reached")


class Translator:
    def __init__(
        self,
        rules: Sequence[Sequence[int]],
        c_formula: object,
        certificates: Sequence[Certificate],
        sentence: object,
    ):
        self.rules = tuple(tuple(r) for r in rules)
        self.m = len(self.rules)
        self.c_formula = c_formula
        self.certificates = tuple(certificates)
        self.coordinates = tuple(f"x{i}" for i in range(self.m))
        used = all_names(c_formula) | all_names(sentence) | set(self.coordinates)
        self.used = used
        self.counter = 0

    def fresh(self, stem: str) -> str:
        while True:
            self.counter += 1
            name = f"__r3_{self.counter}_{stem}"
            if name not in self.used:
                self.used.add(name)
                return name

    def arity(self, name: str) -> int:
        if name in ("C", "W"):
            return self.m
        if name in ("R", "G"):
            return self.m + 1
        if name in ("M", "O"):
            return 2 * self.m
        raise InputError(f"Unknown relation {name}")

    def stratum(self, component: int, value: int, argument: str) -> object:
        cert = self.certificates[component]
        n = Var(argument)
        prefix = [
            eq(n, Const(k))
            for k in range(cert.N)
            if cert.values[k] == value
        ]
        residues = [
            r
            for r in range(cert.p)
            if cert.values[cert.N + r] == value
        ]
        tail_parts: list[object] = []
        for residue in residues:
            q = self.fresh(f"period_{component}_{value}")
            rhs = Add(Add(Const(cert.N), Const(residue)), Scale(cert.p, Var(q)))
            tail_parts.append(Quant("exists", (q,), eq(n, rhs)))
        tail = conj([Compare(">=", n, Const(cert.N)), disj(tail_parts)])
        return disj(prefix + [tail])

    def bridge(self, predicate: Pred) -> object:
        if len(predicate.args) != self.arity(predicate.name):
            raise InputError(
                f"Relation {predicate.name} expects {self.arity(predicate.name)} arguments"
            )
        variables = tuple(self.fresh(predicate.name.lower()) for _ in predicate.args)
        equalities = [eq(Var(v), arg) for v, arg in zip(variables, predicate.args)]
        body = self.relation_body(predicate.name, variables)
        return Quant("exists", variables, conj(equalities + [body]))

    def relation_body(self, name: str, variables: tuple[str, ...]) -> object:
        m = self.m
        if name == "C":
            mapping = {
                coordinate: Var(variable)
                for coordinate, variable in zip(self.coordinates, variables)
            }
            return subst_free(self.c_formula, mapping)
        if name == "G":
            positions = variables[:m]
            target = Var(variables[m])
            xor_values = sorted(
                {
                    __import__("functools").reduce(
                        lambda a, b: a ^ b,
                        values,
                        0,
                    )
                    for values in itertools.product(
                        *[range(len(rule) + 1) for rule in self.rules]
                    )
                }
            )
            value_cases: list[object] = []
            for xor_target in xor_values:
                tuple_cases: list[object] = []
                for values in itertools.product(
                    *[range(len(rule) + 1) for rule in self.rules]
                ):
                    actual = 0
                    for value in values:
                        actual ^= value
                    if actual == xor_target:
                        tuple_cases.append(
                            conj(
                                self.stratum(i, values[i], positions[i])
                                for i in range(m)
                            )
                        )
                value_cases.append(
                    conj([eq(target, Const(xor_target)), disj(tuple_cases)])
                )
            return conj([Pred("C", tuple(Var(v) for v in positions)), disj(value_cases)])
        if name == "R":
            positions = variables[:m]
            target = Var(variables[m])
            quotients = tuple(self.fresh(f"quotient_{i}") for i in range(m))
            divisions: list[object] = []
            for i, rule in enumerate(self.rules):
                remainder = self.fresh(f"remainder_{i}")
                a = min(rule)
                divisions.append(
                    Quant(
                        "exists",
                        (remainder,),
                        conj(
                            [
                                eq(
                                    Var(positions[i]),
                                    Add(Scale(a, Var(quotients[i])), Var(remainder)),
                                ),
                                Compare(">=", Var(remainder), Const(0)),
                                Compare("<", Var(remainder), Const(a)),
                            ]
                        ),
                    )
                )
            quotient_sum: object = Const(0)
            for quotient in quotients:
                quotient_sum = Add(quotient_sum, Var(quotient))
            return conj(
                [
                    Pred("C", tuple(Var(v) for v in positions)),
                    Quant(
                        "exists",
                        quotients,
                        conj(divisions + [eq(target, quotient_sum)]),
                    ),
                ]
            )
        if name == "W":
            positions = tuple(Var(v) for v in variables[:m])
            return conj(
                [Pred("C", positions), Not(Pred("G", positions + (Const(0),)))]
            )
        if name == "M":
            source = variables[:m]
            target = variables[m:]
            moves: list[object] = []
            for i, rule in enumerate(self.rules):
                for s in rule:
                    moves.append(
                        conj(
                            [eq(Var(source[i]), Add(Var(target[i]), Const(s)))]
                            + [
                                eq(Var(target[j]), Var(source[j]))
                                for j in range(m)
                                if j != i
                            ]
                        )
                    )
            return conj(
                [
                    Pred("C", tuple(Var(v) for v in source)),
                    Pred("C", tuple(Var(v) for v in target)),
                    disj(moves),
                ]
            )
        if name == "O":
            source = tuple(Var(v) for v in variables[:m])
            target = tuple(Var(v) for v in variables[m:])
            return conj(
                [
                    Pred("M", source + target),
                    Pred("W", source),
                    Not(Pred("W", target)),
                ]
            )
        raise InputError(f"Unknown relation {name}")

    def translate(self, formula: object) -> object:
        if isinstance(formula, Pred):
            return self.translate(self.bridge(formula))
        if isinstance(formula, Not):
            return Not(self.translate(formula.body))
        if isinstance(formula, And):
            return conj(self.translate(p) for p in formula.parts)
        if isinstance(formula, Or):
            return disj(self.translate(p) for p in formula.parts)
        if isinstance(formula, Imp):
            return Imp(self.translate(formula.left), self.translate(formula.right))
        if isinstance(formula, Iff):
            return Iff(self.translate(formula.left), self.translate(formula.right))
        if isinstance(formula, Quant):
            return Quant(formula.kind, formula.variables, self.translate(formula.body))
        return formula


def implementation_sha256() -> str:
    return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


class Decider:
    def __init__(self, document: dict):
        if not isinstance(document, dict):
            raise InputError("Top-level JSON value must be an object")
        raw_rules = document.get("rules")
        if not isinstance(raw_rules, list) or not raw_rules:
            raise InputError("rules must be a nonempty list")
        normalized_rules: list[tuple[int, ...]] = []
        for rule in raw_rules:
            if not isinstance(rule, list) or not rule:
                raise InputError("Every subtraction rule must be a nonempty list of positive integers")
            if any(isinstance(s, bool) or not isinstance(s, int) or s <= 0 for s in rule):
                raise InputError("Every subtraction rule must be a nonempty list of positive integers")
            normalized_rules.append(tuple(sorted(set(rule))))
        self.rules: tuple[tuple[int, ...], ...] = tuple(normalized_rules)
        self.m = len(self.rules)
        self.coordinates = tuple(f"x{i}" for i in range(self.m))
        c_text = document.get("C")
        sentence_text = document.get("sentence")
        if not isinstance(c_text, str) or not isinstance(sentence_text, str):
            raise InputError("C and sentence must be strings")
        self.c_text = c_text
        self.sentence_text = sentence_text
        self.c_formula = parse_formula(c_text)
        self.sentence = parse_formula(sentence_text)
        if predicates(self.c_formula):
            raise InputError("C must be a pure LIA formula without game predicates")
        if not free_vars(self.c_formula) <= set(self.coordinates):
            raise InputError(
                f"Illegal free variables in C: {sorted(free_vars(self.c_formula) - set(self.coordinates))}"
            )
        if free_vars(self.sentence):
            raise InputError(f"Object sentence is not closed: {sorted(free_vars(self.sentence))}")
        for predicate in predicates(self.sentence):
            if predicate.name not in ("C", "M", "W", "R", "G", "O"):
                raise InputError(f"Unknown relation {predicate.name}")
            expected = (
                self.m
                if predicate.name in ("C", "W")
                else self.m + 1
                if predicate.name in ("R", "G")
                else 2 * self.m
            )
            if len(predicate.args) != expected:
                raise InputError(
                    f"Relation {predicate.name} expects {expected} arguments, got {len(predicate.args)}"
                )
        timeout = document.get("timeout_ms", 10000)
        if isinstance(timeout, bool) or not isinstance(timeout, int) or timeout <= 0:
            raise InputError("timeout_ms must be a positive integer")
        self.timeout_ms = timeout

    def base_result(self) -> dict:
        return {
            "schema": "L3-A-CDS-R3-DECISION-v1",
            "rules": [list(rule) for rule in self.rules],
            "C": self.c_text,
            "sentence": self.sentence_text,
            "timeout_ms": self.timeout_ms,
            "implementation_sha256": implementation_sha256(),
            "local_L3_awarded": False,
        }

    def early_result(self, status: str, backend: object, checks: list[dict], reason: str = "") -> dict:
        result = self.base_result()
        result.update(
            {
                "status": status,
                "backend": getattr(backend, "version", "unknown"),
                "input_checks": checks,
                "reason": reason,
            }
        )
        return result

    def closure_formula(self, component: int, subtraction: int) -> object:
        used = all_names(self.c_formula) | all_names(self.sentence)
        targets: list[str] = []
        for j in range(self.m):
            stem = f"__closure_{component}_{subtraction}_{j}"
            target = stem
            suffix = 0
            while target in used:
                suffix += 1
                target = f"{stem}_{suffix}"
            used.add(target)
            targets.append(target)
        mapping = {
            coordinate: Var(target)
            for coordinate, target in zip(self.coordinates, targets)
        }
        target_c = subst_free(self.c_formula, mapping)
        source = [Var(x) for x in self.coordinates]
        target = [Var(y) for y in targets]
        condition = conj(
            [
                self.c_formula,
                Compare(">=", source[component], Const(subtraction)),
                eq(source[component], Add(target[component], Const(subtraction))),
            ]
            + [eq(target[j], source[j]) for j in range(self.m) if j != component]
        )
        return Quant(
            "forall",
            self.coordinates + tuple(targets),
            Imp(condition, target_c),
        )

    def decide(self, backend: object | None = None) -> dict:
        backend = Z3Backend(self.timeout_ms) if backend is None else backend
        checks: list[dict] = []
        nonempty_formula = Quant("exists", self.coordinates, self.c_formula)
        nonempty = backend.check_closed(nonempty_formula)
        checks.append(
            {
                "kind": "nonempty",
                "query": nonempty.status,
                "reason": nonempty.reason,
            }
        )
        if nonempty.status == "unsat":
            return self.early_result("INVALID_EMPTY_POSITION_SET", backend, checks)
        if nonempty.status != "sat":
            return self.early_result(
                "UNKNOWN_INPUT_NONEMPTY", backend, checks, nonempty.reason
            )
        for i, rule in enumerate(self.rules):
            for s in rule:
                closure = self.closure_formula(i, s)
                violation = backend.check_closed(Not(closure))
                checks.append(
                    {
                        "kind": "closure_violation",
                        "component": i,
                        "subtraction": s,
                        "query": violation.status,
                        "reason": violation.reason,
                    }
                )
                if violation.status == "sat":
                    return self.early_result(
                        "INVALID_NOT_SUCCESSOR_CLOSED", backend, checks
                    )
                if violation.status != "unsat":
                    return self.early_result(
                        "UNKNOWN_SUCCESSOR_CLOSED", backend, checks, violation.reason
                    )
        certificates = [build_certificate(rule) for rule in self.rules]
        translator = Translator(self.rules, self.c_formula, certificates, self.sentence)
        translated = translator.translate(self.sentence)
        if predicates(translated):
            raise AssertionError("Relation elimination left a predicate")
        if free_vars(translated):
            raise AssertionError("Translation of a closed sentence is not closed")
        translated_text = show(translated)
        final = backend.check_closed(translated)
        result = self.base_result()
        result.update(
            {
                "status": {
                    "sat": "TRUE",
                    "unsat": "FALSE",
                }.get(final.status, "UNKNOWN"),
                "backend": getattr(backend, "version", "unknown"),
                "input_checks": checks,
                "certificates": [cert.metadata() for cert in certificates],
                "translated_sentence": translated_text,
                "translation_sha256": hashlib.sha256(translated_text.encode()).hexdigest(),
                "final_query": final.status,
                "reason": final.reason,
                "natural_domain_encoding": "exists: x>=0 and body; forall: x>=0 implies body",
            }
        )
        return result


def decide_document(document: dict, backend: object | None = None) -> dict:
    try:
        return Decider(document).decide(backend)
    except InputError as error:
        return {
            "schema": "L3-A-CDS-R3-DECISION-v1",
            "status": "INVALID_INPUT",
            "reason": str(error),
            "implementation_sha256": implementation_sha256(),
            "local_L3_awarded": False,
        }


def main() -> int:
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)
    decide_parser = subparsers.add_parser("decide")
    decide_parser.add_argument("--input", required=True, type=Path)
    decide_parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    document = json.loads(args.input.read_text(encoding="utf-8"))
    try:
        result = decide_document(document)
    except Exception as error:
        result = {
            "schema": "L3-A-CDS-R3-DECISION-v1",
            "status": "ERROR_INTERNAL",
            "reason": f"{type(error).__name__}: {error}",
            "implementation_sha256": implementation_sha256(),
            "local_L3_awarded": False,
        }
    payload = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(payload, encoding="utf-8")
    print(json.dumps({"status": result["status"], "output": str(args.output)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
