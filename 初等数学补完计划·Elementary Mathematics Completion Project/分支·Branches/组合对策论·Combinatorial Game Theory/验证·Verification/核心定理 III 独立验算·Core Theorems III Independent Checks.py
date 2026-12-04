#!/usr/bin/env python3
"""B1 Round 6: independent finite checks for partizan games and Conway numbers.

Only finite short normal-play games are represented. Outcomes and comparisons
are computed from legal options, never from the dyadic label of a number.
Finite enumeration supports examples only; it is not a general proof.
"""
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from itertools import product

@dataclass(frozen=True)
class Game:
    left: frozenset
    right: frozenset


def G(left=(), right=()):
    return Game(frozenset(left), frozenset(right))

ZERO = G()
ONE = G([ZERO])
MINUS_ONE = G(right=[ZERO])
STAR = G([ZERO], [ZERO])
SWITCH = G([ONE], [MINUS_ONE])

@lru_cache(maxsize=None)
def neg(g):
    return G((neg(r) for r in g.right), (neg(l) for l in g.left))

@lru_cache(maxsize=None)
def add(g, h):
    left = {add(x, h) for x in g.left} | {add(g, x) for x in h.left}
    right = {add(x, h) for x in g.right} | {add(g, x) for x in h.right}
    return G(left, right)

@lru_cache(maxsize=None)
def birthday(g):
    options = g.left | g.right
    return 0 if not options else 1 + max(birthday(x) for x in options)

@lru_cache(maxsize=None)
def winner(g, left_starts):
    """Winner under normal play; the player unable to move loses."""
    if left_starts:
        if not g.left:
            return 'R'
        return 'L' if any(winner(x, False) == 'L' for x in g.left) else 'R'
    if not g.right:
        return 'L'
    return 'R' if any(winner(x, True) == 'R' for x in g.right) else 'L'

@lru_cache(maxsize=None)
def outcome(g):
    pair = (winner(g, True), winner(g, False))
    return {('L', 'L'): 'L', ('R', 'R'): 'R',
            ('L', 'R'): 'N', ('R', 'L'): 'P'}[pair]

@lru_cache(maxsize=None)
def difference(g, h):
    return add(g, neg(h))

@lru_cache(maxsize=None)
def compare(g, h):
    d = difference(g, h)
    o = outcome(d)
    if o == 'P':
        return '='
    if o == 'L':
        return '>'
    if o == 'R':
        return '<'
    return '||'

@lru_cache(maxsize=None)
def equal(g, h):
    return compare(g, h) == '='

@lru_cache(maxsize=None)
def is_numeric(g):
    if not all(is_numeric(x) for x in g.left | g.right):
        return False
    return all(compare(l, r) == '<' for l in g.left for r in g.right)

@lru_cache(maxsize=None)
def number(x):
    """Canonical finite form for a dyadic rational, as a game expression."""
    x = Fraction(x)
    if x.denominator == 1:
        n = x.numerator
        if n == 0:
            return ZERO
        if n > 0:
            return G([number(n - 1)])
        return G(right=[number(n + 1)])
    d = x.denominator
    assert d > 1 and d & (d - 1) == 0, 'not a dyadic denominator'
    # x = (2m+1)/2^k in lowest terms; its parents have denominator 2^(k-1).
    m = (x.numerator - 1) // 2
    half_d = d // 2
    return G([number(Fraction(m, half_d))],
             [number(Fraction(m + 1, half_d))])

@lru_cache(maxsize=None)
def misere_winner(g, left_starts):
    """Misère contrast only: at a terminal position the player to move wins."""
    if left_starts:
        if not g.left:
            return 'L'
        return 'L' if any(misere_winner(x, False) == 'L' for x in g.left) else 'R'
    if not g.right:
        return 'R'
    return 'R' if any(misere_winner(x, True) == 'R' for x in g.right) else 'L'


def misere_outcome(g):
    pair = (misere_winner(g, True), misere_winner(g, False))
    return {('L', 'L'): 'L', ('R', 'R'): 'R',
            ('L', 'R'): 'N', ('R', 'L'): 'P'}[pair]

@lru_cache(maxsize=None)
def domineering(cells):
    """Left places vertically, Right horizontally; cells are (row, column)."""
    cells = frozenset(cells)
    left, right = set(), set()
    for r, c in cells:
        if (r + 1, c) in cells:
            left.add(domineering(cells - {(r, c), (r + 1, c)}))
        if (r, c + 1) in cells:
            right.add(domineering(cells - {(r, c), (r, c + 1)}))
    return G(left, right)


def subsets(items):
    items = tuple(items)
    for mask in range(1 << len(items)):
        yield frozenset(items[i] for i in range(len(items)) if mask & (1 << i))


def main():
    assert outcome(ZERO) == 'P'
    assert outcome(ONE) == 'L'
    assert outcome(MINUS_ONE) == 'R'
    assert outcome(STAR) == 'N'
    assert outcome(SWITCH) == 'N'
    assert birthday(ZERO) == 0 and birthday(ONE) == 1
    assert birthday(STAR) == 1

    # Explicit numerical forms and comparisons, all checked by game recursion.
    half = number(Fraction(1, 2))
    quarter = number(Fraction(1, 4))
    three_quarters = number(Fraction(3, 4))
    two = number(2)
    assert equal(G([ZERO], [ONE]), half)
    assert equal(G([ZERO], [two]), ONE)
    assert equal(G([MINUS_ONE], [ONE]), ZERO)
    assert equal(G([ZERO], [half]), quarter)
    assert equal(G([ZERO], [three_quarters]), half)
    assert equal(G([half], [ONE]), three_quarters)
    assert equal(G([MINUS_ONE], [neg(half)]), number(Fraction(-3, 4)))
    assert equal(add(half, half), ONE)
    assert equal(add(quarter, quarter), half)
    assert equal(add(three_quarters, quarter), ONE)
    assert not is_numeric(STAR) and not is_numeric(SWITCH)
    assert neg(STAR) == STAR and equal(add(STAR, STAR), ZERO)
    assert compare(STAR, ZERO) == '||'
    nonnumeric_positive = G([half], [quarter])
    assert not is_numeric(nonnumeric_positive)
    assert outcome(nonnumeric_positive) == 'L'

    dyadics = [Fraction(x) for x in
               ['-2', '-3/2', '-1', '-3/4', '-1/2', '-1/4', '0',
                '1/8', '1/4', '1/2', '5/8', '3/4', '1', '3/2', '2']]
    for x in dyadics:
        assert is_numeric(number(x))
    for x, y in zip(dyadics, dyadics[1:]):
        assert compare(number(x), number(y)) == '<', (x, y)
    expected_birthdays = {
        Fraction(0): 0, Fraction(1): 1, Fraction(2): 2,
        Fraction(1, 2): 2, Fraction(3, 4): 3,
        Fraction(5, 8): 4, Fraction(-3, 4): 3,
        Fraction(9, 8): 5,
    }
    for x, b in expected_birthdays.items():
        assert birthday(number(x)) == b, (x, birthday(number(x)), b)

    # Every form with options drawn from {-1,0,1}: 64 forms, birthday at most 2.
    base = (MINUS_ONE, ZERO, ONE)
    forms = [G(l, r) for l in subsets(base) for r in subsets(base)]
    assert len(forms) == 64
    dual = {'L': 'R', 'R': 'L', 'N': 'N', 'P': 'P'}
    numeric_forms = []
    for g in forms:
        assert birthday(g) <= 2
        assert neg(neg(g)) == g
        assert outcome(neg(g)) == dual[outcome(g)]
        assert outcome(add(g, neg(g))) == 'P'
        assert equal(add(g, ZERO), g)
        sign = compare(g, ZERO)
        assert (outcome(g), sign) in {('L', '>'), ('R', '<'),
                                     ('N', '||'), ('P', '=')}
        if is_numeric(g):
            numeric_forms.append(g)

    # Day-0/1/2 numeric values are exactly these seven dyadic rational values.
    values = [Fraction(x) for x in ['-2', '-1', '-1/2', '0', '1/2', '1', '2']]
    value_of = {}
    for g in numeric_forms:
        matches = [x for x in values if equal(g, number(x))]
        assert len(matches) == 1, (g, matches)
        value_of[g] = matches[0]
    for g in numeric_forms:
        for l in g.left:
            assert compare(l, g) == '<'
        for r in g.right:
            assert compare(g, r) == '<'
        candidates = [x for x in values
                      if all(value_of[l] < x for l in g.left)
                      and all(x < value_of[r] for r in g.right)]
        assert candidates
        least_birthday = min(birthday(number(x)) for x in candidates)
        simplest = [x for x in candidates if birthday(number(x)) == least_birthday]
        assert len(simplest) == 1 and simplest[0] == value_of[g]
    print('Low-birthday forms:', len(forms), '; numeric forms:', len(numeric_forms))

    # Small Domineering positions, generated directly from their legal moves.
    vertical = frozenset({(0, 0), (1, 0)})
    horizontal = frozenset({(0, 0), (0, 1)})
    square = frozenset(product(range(2), range(2)))
    single = frozenset({(0, 0)})
    assert equal(domineering(frozenset()), ZERO)
    assert equal(domineering(single), ZERO)
    assert equal(domineering(vertical), ONE)
    assert equal(domineering(horizontal), MINUS_ONE)
    assert equal(domineering(square), SWITCH)
    assert outcome(domineering(square)) == 'N'
    assert equal(add(domineering(vertical), domineering(horizontal)), ZERO)
    assert misere_outcome(domineering(vertical)) == 'R'
    assert misere_outcome(domineering(horizontal)) == 'L'

    cells2 = tuple(square)
    board_count = 0
    for mask in range(1 << 4):
        board = frozenset(cells2[i] for i in range(4) if mask & (1 << i))
        g = domineering(board)
        assert outcome(add(g, neg(g))) == 'P'
        assert outcome(neg(g)) == dual[outcome(g)]
        board_count += 1
    print('Domineering subboards of the 2x2 square checked:', board_count)
    print('Dyadic ordered examples:', len(dyadics), '; birthday assertions:', len(expected_birthdays))
    print('ALL ASSERTIONS PASSED / 全部断言通过')


if __name__ == '__main__':
    main()
