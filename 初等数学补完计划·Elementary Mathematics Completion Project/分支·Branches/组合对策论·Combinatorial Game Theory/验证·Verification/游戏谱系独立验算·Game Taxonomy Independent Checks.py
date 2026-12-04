#!/usr/bin/env python3
"""B1 Round 7: finite checks for the frozen game-taxonomy registry.

The registry checks explicit modeling coordinates and routing consistency.
It does not infer rules from a game's popular name and does not solve a family
merely because a classification route has been assigned.
"""
from dataclasses import dataclass
from functools import lru_cache

PLAYERS = {'two', 'other', 'variant'}
INFO = {'perfect_deterministic', 'chance_hidden', 'variant'}
TIMING = {'alternating', 'simultaneous', 'variant'}
RIGHTS = {'impartial', 'partizan', 'symmetric_claiming',
          'asymmetric_goals', 'not_applicable', 'variant'}
TERMINATION = {'short', 'loopy', 'infinite', 'variant'}
OUTCOME = {'normal', 'misere', 'strong_no_draw', 'strong_draw',
           'maker_breaker', 'scoring', 'not_applicable', 'variant'}
SUM = {'disjunctive', 'coupled', 'not_canonical', 'not_applicable', 'variant'}
RULES = {'frozen', 'variant'}

@dataclass(frozen=True)
class Record:
    name: str
    players: str
    info: str
    timing: str
    rights: str
    termination: str
    outcome: str
    sum_structure: str
    rules: str
    expected_route: str


def record(name, route, rights='impartial', termination='short', outcome='normal',
           sum_structure='not_canonical', players='two', info='perfect_deterministic',
           timing='alternating', rules='frozen'):
    return Record(name, players, info, timing, rights, termination, outcome,
                  sum_structure, rules, route)


REGISTRY = (
    record('Nim', 'IMPARTIAL_SUM', sum_structure='disjunctive'),
    record('Subtraction-1-2', 'IMPARTIAL_SUM', sum_structure='disjunctive'),
    record('Kayles', 'IMPARTIAL_SUM', sum_structure='disjunctive'),
    record('Domineering', 'PARTIZAN_NORMAL', rights='partizan',
           sum_structure='disjunctive'),
    record('Blue-Red-Hackenbush', 'PARTIZAN_NORMAL', rights='partizan',
           sum_structure='disjunctive'),
    record('Amazons', 'PARTIZAN_NORMAL', rights='partizan',
           sum_structure='disjunctive'),
    record('K6-triangle', 'STRONG_NO_DRAW', rights='symmetric_claiming',
           outcome='strong_no_draw'),
    record('Tic-tac-toe', 'STRONG_DRAW', rights='symmetric_claiming',
           outcome='strong_draw'),
    record('Maker-Breaker-pairing', 'MAKER_BREAKER', rights='asymmetric_goals',
           outcome='maker_breaker'),
    record('Misere-Nim', 'MISERE', outcome='misere', sum_structure='disjunctive'),
    record('Shared-budget-Nim', 'IMPARTIAL_COUPLED', sum_structure='coupled'),
    record('Self-loop', 'LOOPY', termination='loopy'),
    record('Infinite-path', 'INFINITE', termination='infinite'),
    record('Rock-paper-scissors', 'SIMULTANEOUS', timing='simultaneous',
           rights='not_applicable', outcome='not_applicable',
           sum_structure='not_applicable'),
    record('Hidden-chance-card-game', 'CHANCE_HIDDEN', info='chance_hidden',
           rights='not_applicable', outcome='scoring', sum_structure='not_applicable'),
    record('Chess-unspecified-rules', 'UNFROZEN', rights='variant',
           termination='variant', outcome='variant', sum_structure='variant',
           rules='variant'),
)


def route(r):
    """Decision order matters: never route an unfrozen or non-short object to SG."""
    if r.rules != 'frozen':
        return 'UNFROZEN'
    if r.players != 'two':
        return 'OTHER_PLAYERS'
    if r.info != 'perfect_deterministic':
        return 'CHANCE_HIDDEN'
    if r.timing != 'alternating':
        return 'SIMULTANEOUS'
    if r.termination == 'loopy':
        return 'LOOPY'
    if r.termination == 'infinite':
        return 'INFINITE'
    if r.termination != 'short':
        return 'UNFROZEN'
    if r.outcome == 'misere':
        return 'MISERE'
    if r.outcome == 'strong_no_draw':
        return 'STRONG_NO_DRAW'
    if r.outcome == 'strong_draw':
        return 'STRONG_DRAW'
    if r.outcome == 'maker_breaker':
        return 'MAKER_BREAKER'
    if r.outcome != 'normal':
        return 'OTHER_OUTCOME'
    if r.rights == 'partizan':
        return 'PARTIZAN_NORMAL'
    if r.rights == 'impartial':
        if r.sum_structure == 'coupled':
            return 'IMPARTIAL_COUPLED'
        if r.sum_structure == 'disjunctive':
            return 'IMPARTIAL_SUM'
        return 'IMPARTIAL_SINGLE'
    return 'OTHER_RIGHTS'


def validate_registry():
    assert len(REGISTRY) == 16
    assert len({r.name for r in REGISTRY}) == 16
    for r in REGISTRY:
        assert r.players in PLAYERS and r.info in INFO and r.timing in TIMING
        assert r.rights in RIGHTS and r.termination in TERMINATION
        assert r.outcome in OUTCOME and r.sum_structure in SUM and r.rules in RULES
        assert route(r) == r.expected_route, (r.name, route(r), r.expected_route)
        if route(r) in {'IMPARTIAL_SUM', 'PARTIZAN_NORMAL', 'IMPARTIAL_COUPLED'}:
            assert r.players == 'two' and r.info == 'perfect_deterministic'
            assert r.timing == 'alternating' and r.termination == 'short'
            assert r.outcome == 'normal' and r.rules == 'frozen'
        if route(r) == 'IMPARTIAL_SUM':
            assert r.rights == 'impartial' and r.sum_structure == 'disjunctive'
        if route(r) == 'PARTIZAN_NORMAL':
            assert r.rights == 'partizan'
        if route(r) == 'IMPARTIAL_COUPLED':
            assert r.sum_structure == 'coupled'
    return len(REGISTRY)


def shared_budget_winner(a, b, budget):
    """True iff the current player wins; remove one stone and one budget unit."""
    @lru_cache(maxsize=None)
    def win(x, y, k):
        if k == 0 or (x == 0 and y == 0):
            return False
        moves = []
        if x:
            moves.append((x - 1, y, k - 1))
        if y:
            moves.append((x, y - 1, k - 1))
        return any(not win(*q) for q in moves)
    return win(a, b, budget)


def has_cycle(graph):
    color = {}
    def visit(v):
        color[v] = 1
        for w in graph[v]:
            if color.get(w) == 1:
                return True
            if color.get(w, 0) == 0 and visit(w):
                return True
        color[v] = 2
        return False
    return any(color.get(v, 0) == 0 and visit(v) for v in graph)


def main():
    validate_registry()
    checked = 0
    for a in range(5):
        for b in range(5):
            for budget in range(5):
                actual = shared_budget_winner(a, b, budget)
                path_length = min(budget, a + b)
                assert actual == (path_length % 2 == 1), (a, b, budget)
                checked += 1
    assert shared_budget_winner(1, 1, 1)
    assert not shared_budget_winner(1, 1, 2)
    assert 1 ^ 1 == 0
    assert has_cycle({'p': ('p',)})
    assert not has_cycle({'p': ('q',), 'q': ()})
    print('Frozen registry records:', len(REGISTRY))
    print('Shared-budget positions checked:', checked)
    print('Cycle and acyclic-control graphs checked: 2')
    print('ALL ASSERTIONS PASSED / 全部断言通过')


if __name__ == '__main__':
    main()
