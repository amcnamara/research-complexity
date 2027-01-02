"""Finite exact tests of signed endpoint switches, using no hidden law in replay."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from checks import g, power_set, triangles


def masks(q, b, edges, switches):
    """First q*b labels are data, then four consecutive labels per edge."""
    output = []
    for i in range(q):
        incident = [e for e, pair in enumerate(edges) if i in pair]
        count = 1 << len(incident).bit_length()
        for seed in range(count):
            a = set(range(i*b, (i+1)*b))
            for index, e in enumerate(incident, 1):
                u = (index & seed).bit_count() % 2
                v = u ^ switches[e] ^ int(i == edges[e][1])
                a.update((q*b + 4*e + u, q*b + 4*e + 2 + v))
            output.append(frozenset(a))
    return output


def recover(q, b, count, pairs, k):
    # Read unordered endpoints only. No need to read a parity choice.
    edges = []
    for e in range(count):
        end = tuple(i for i in range(q) if pairs[b*i, q*b+4*e] > 0)
        assert len(end) == 2
        edges.append(end)
    law = masks(q, b, edges, [0]*count)
    assert triangles(k, law) == pairs
    return law


def signed_reading(mask, base):
    return (int(base in mask)-int(base+1 in mask))*(
        int(base+2 in mask)-int(base+3 in mask))


def experiment():
    q, b = 4, 3
    edges = list(combinations(range(q), 2))
    deg = q-1
    n = 1 << deg.bit_length()
    k = 3*(b+2*deg+5)
    # A common core pads the rows so all labels fit.
    pad = frozenset(range(q*b + 4*len(edges), q*b + 4*len(edges)+5))
    assert max(pad) < k
    reference = None
    cases = 0
    for word in product((0, 1), repeat=len(edges)):
        raw = masks(q, b, edges, word)
        assert len(raw) == q*n
        law = [a | pad for a in raw]
        assert all(3*len(a) == k for a in law)
        actual = triangles(k, law)
        if reference is None:
            reference = actual
        assert actual == reference
        for e, (i, j) in enumerate(edges):
            for pos, a in enumerate(law):
                v = pos//n
                sign = (1-2*word[e])*(int(i == v)-int(j == v))
                assert signed_reading(a, q*b+4*e) == sign
                cases += 1
        # Remove the common padding before replay.
        paired = {e: (0 if set(e) & pad else y) for e, y in actual.items()}
        rebuilt = recover(q, b, len(edges), paired, k)
        assert triangles(k, [a | pad for a in rebuilt]) == actual
    for x in power_set(range(q*b)):
        true = sum(g(len(a & x)) for a in law)
        direct = sum(Q(g(len(set(range(i*b, i*b+b)) & x)), q) for i in range(q))
        assert Q(true, len(law)) == direct
    # Full-support term can be represented by the common pair count.
    scale = 2**(16*(k//3))
    uniform = comb(k-2, k//3-2)
    assert uniform < scale
    assert all((scale*c+uniform+17-17-uniform)//scale == c for c in actual.values())
    return cases, 2**(q*b)


def matching_bound():
    # Markov at 2^(-crossings), with m=256 independent matchings.
    for vertices in (16, 32, 128):
        m = 256
        assert Q(7, 8)**(m*vertices//16)*2**(m*vertices//256+vertices) < 1


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("Signed readings and cut averages", experiment())
    matching_bound()
    print("Matching estimate passed")
