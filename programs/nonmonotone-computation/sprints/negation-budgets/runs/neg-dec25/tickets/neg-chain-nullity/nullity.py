"""Positive circuits on nullity intervals, using the archived forest-parity gates."""

from dataclasses import dataclass
from functools import lru_cache
from itertools import permutations

from check_shared_negations_on_matching_products import dual_rails
from graphic_nullity_gates_for_bipartite_matching_witnesses import (
    GateList, cycle_rails, invert_sort, skipped_edges, sorted_counts,
)
from kleene_matching_on_partial_permissions import augmenting_matcher
from optimal_shared_inversions_for_matching_by_forest_parity import forest_parity_rails


class Dual:
    """Run the same positive DAG with constants and binary connectives swapped."""

    def __init__(self, c):
        self.zero, self.one = c.one, c.zero
        self.both, self.either = c.either, c.both


class Packed:
    """Evaluate gate calls on bit vectors as they are made, releasing temporary wires."""

    def __init__(self, size):
        self.zero, self.one = 0, (1 << size) - 1
        self.not_inputs = []
        self.gates = 0

    def both(self, a, b):
        self.gates += 1
        return a & b

    def either(self, a, b):
        self.gates += 1
        return a | b

    def gate(self, code, inputs):
        if not inputs:
            assert code in (0, 1)
            return self.one if code else self.zero
        if len(inputs) == 1:
            assert code == 1
            self.not_inputs.append(inputs[0])
            return self.one ^ inputs[0]
        assert code in (8, 14)
        return (self.both if code == 8 else self.either)(*inputs)


def all_of(c, values):
    result = c.one
    for value in values:
        result = c.both(result, value)
    return result


def any_of(c, values):
    result = c.zero
    for value in values:
        result = c.either(result, value)
    return result


def ends(n):
    return [(i, n+j) for i in range(n) for j in range(n)]


@lru_cache(None)
def matcher(n):
    return augmenting_matcher(n, return_witness=True)


def forest(c, n, x, skips, neg_skips):
    """When the supplied skips and their negatives agree, decide on ALL graphs."""
    tree = [c.both(e, keep) for e, keep in zip(x, neg_skips, strict=True)]
    off, on = forest_parity_rails(c, n, tree)
    consistent = all_of(c, (c.either(a, b) for a, b in zip(off, on, strict=True)))
    cyc, not_cyc = cycle_rails(c, ends(n), x, skips, neg_skips, 2*n)
    positive = [c.either(a, b) for a, b in zip(cyc, on, strict=True)]
    negative = [c.both(a, b) for a, b in zip(not_cyc, off, strict=True)]
    network, output = matcher(n)
    rails = dual_rails(c, network, positive, negative)
    word = [rails[i] for i in output]
    covered = all_of(c, (any_of(c, (y for y, _ in word[i:i+n]))
                         for i in range(0, n*n, n)))
    return c.both(consistent, covered), word


@dataclass
class Level:
    count: list
    feasible: int
    word: list
    neg_mask: list


def level(c, n, x, mask, j):
    """Exact at d+|mask|=j. Other ranks deliberately left unconstrained."""
    skips, _ = skipped_edges(c, ends(n), x, 2*n)
    bits = skips + list(mask)
    count, tape = sorted_counts(c, bits)
    neg = invert_sort(c, tape, [c.zero if i < j else c.one for i in range(len(bits))])
    feasible, word = forest(c, n, x, skips, neg[:n*n])
    return Level(count, feasible, word, neg[n*n:])


def interval(c, n, x, mask, a, b):
    """Truncate PM below a and above b in the rank d+|mask|, inclusive."""
    assert 0 <= a <= b <= (n-1)**2 + len(mask)
    if a == b:
        base = level(c, n, x, mask, b)
        return c.either(base.count[b+1], c.both(base.count[b], base.feasible))
    probes = [interval(c, n, x[:i]+[c.zero]+x[i+1:], mask, a, b-1)
              for i in range(n*n)]
    neg, _ = skipped_edges(Dual(c), ends(n), probes, 2*n)
    skips, _ = skipped_edges(c, ends(n), x, 2*n)
    test, _ = forest(c, n, x, skips, neg)
    count, _ = sorted_counts(c, skips + list(mask))
    return c.either(count[b+1], c.both(count[a], test))


def graph_levels(n):
    """Classify by independent component merging and permutation containment."""
    levels = [bytearray((2**(n*n)+7)//8) for _ in range((n-1)**2+1)]
    yes = bytearray(len(levels[0]))
    possible = [sum(1 << (n*i+j) for i, j in enumerate(p)) for p in permutations(range(n))]
    for g in range(1 << (n*n)):
        part = list(range(2*n))
        for e, (i, j) in enumerate(ends(n)):
            if g >> e & 1:
                old, new = part[i], part[j]
                part = [new if v == old else v for v in part]
        d = g.bit_count() - 2*n + len(set(part))
        levels[d][g//8] |= 1 << (g % 8)
        if any(g & w == w for w in possible):
            yes[g//8] |= 1 << (g % 8)
    return [int.from_bytes(t, 'little') for t in levels], int.from_bytes(yes, 'little')


def columns(bits):
    size = 1 << bits
    ones = (1 << size) - 1
    return [ones // ((1 << (1 << i)) + 1) << (1 << i) for i in range(bits)]


def verify(n):
    groups, yes = graph_levels(n)
    x = columns(n*n)
    c = Packed(1 << (n*n))
    mistakes = 0
    witness = None
    for a, group in enumerate(groups):
        frozen = level(c, n, x, [], a)
        assert not ((frozen.feasible ^ yes) & group)
        if a+1 < len(groups):
            leaks = frozen.feasible & groups[a+1] & ~yes
            mistakes += leaks.bit_count()
            if leaks and witness is None:
                witness = (a, (leaks & -leaks).bit_length()-1)
        for b in range(a, min(a+(3 if n <= 3 else 2), len(groups))):
            result = interval(c, n, x, [], a, b)
            assert result == ((yes & sum(groups[a:b+1])) | sum(groups[b+1:]))
    assert not c.not_inputs
    print(f"side {n}, {yes.bit_count()} feasible of {1 << (n*n)}, "
          f"{mistakes} false positives one level up, first (lower, graph)={witness}")


def netlist(n, a):
    c = GateList(n*n)
    out = interval(c, n, list(range(n*n)), [], a, a+1)
    assert not c.inversions and set(c.ops) <= {0, 1, 8, 14}
    if n <= 3:
        groups, yes = graph_levels(n)
        result = c.evaluate(columns(n*n), (1 << (1 << (n*n)))-1)[out]
        assert result == ((yes & sum(groups[a:a+2])) | sum(groups[a+2:]))
    return len(c.ops)-2


if __name__ == "__main__":
    for side in range(1, 5):
        verify(side)
        print("  binary gates by lower level:",
              [netlist(side, a) for a in range((side-1)**2)])
