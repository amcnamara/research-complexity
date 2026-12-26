"""Finite lower-bound controls. Standard Python, exact arithmetic, no optimization."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb


def span(generators):
    s = {0}
    for v in generators:
        s |= {u ^ v for u in s}
    return frozenset(s)


def pair(row, z):
    # Two binary row vectors on a single three-bit block.
    return ((row & z).bit_count() % 2) + 2 * (((row >> 3) & z).bit_count() % 2)


def tag_events():
    # Every two-site input, including all targets and all 64 valid-answer tests per input.
    maps = [[pair(row, z) ^ b for z in range(8)]
            for row in range(64) for b in range(4)]
    hits = Counter()
    multiplicity = Counter()
    for a, b in product(maps, repeat=2):
        count = 0
        for u, v in product(range(8), repeat=2):
            if (bool(u) == (a[v] == 0)) and (bool(v) == (b[u] == 0)):
                count += 1
                hits[u, v] += 1
        multiplicity[count] += 1
    assert set(multiplicity) and all(n % 2 == 1 for n in multiplicity)
    for u, v in product(range(8), repeat=2):
        assert hits[u, v] == 65536 * 3**((u == 0)+(v == 0)) // 16
    # Repetitions of a fixed tag are the same event.
    assert hits[0, 0] == 36864
    print("two sites", sum(multiplicity.values()), "inputs, min/max answers",
          min(multiplicity), max(multiplicity), "initial hit counts", sorted(set(hits.values())))


def raw_rows():
    # Condition a two-bit row on a subspace and any subset of its six raw entries.
    # It suffices to take the zero cell since every other cell is its translate.
    spaces = {span(vs) for vs in product(range(8), repeat=3)}
    assert len(spaces) == 16
    sizes, distant = Counter(), 0
    for s in spaces:
        rows = [b for b in range(64) if all(pair(b, z) == 0 for z in s)]
        for mask in range(64):
            kernel = [b for b in rows if not b & mask]
            known = [span(list(s) + [1 << j for j in range(3) if mask & (1 << (j + 3*i))])
                     for i in range(2)]
            for z in range(8):
                hist = Counter(pair(b, z) for b in kernel)
                assert len(set(hist.values())) == 1
                assert len(hist) == 2**sum(z not in k for k in known)
                sizes[len(hist)] += 1
                # Deleted word 111, old directions zero on that word. H = 4.
                distance = 3 + min((z ^ v).bit_count() for v in s)
                if distance > 4 and mask.bit_count() < 2:
                    assert len(hist) == 4
                    distant += 1
    # At H-2 = 2 known entries, 111|011 has weight five but one output bit is fixed.
    assert {pair(b, 3) for b in range(64) if not b & 3} == {0, 2}
    print("conditional row histograms", dict(sorted(sizes.items())), "distant", distant)


def adaptive():
    # Seven sites, zero targets, starting tag zero, read row 0.
    # A residual address depends on the first observed coefficient pair.
    # All omitted coordinates are independent with constant multiplicity.
    prefixes, totals, posterior = Counter(), Counter(), Counter()
    for u, v in product(range(4), repeat=2):
        j = 1 if u % 2 else 2
        at_zero = u if j == 1 else v
        for rest in product(range(4), repeat=5):
            # Tag with one bit at site j. Site j passes by the diagonal convention.
            passed = bool(at_zero) and all(rest)
            prefixes[u, v] += 1
            totals[u, v] += int(passed)
            if u == 1 and v == 0 and rest == (1, 1, 1, 1, 1):
                posterior[passed] += 1
    values = {Q(totals[k], prefixes[k]) for k in prefixes}
    assert values == {Q(0), Q(3, 4)**5}
    assert sum(totals.values()) == 14 * 3**5
    # A complete reply can certify the chosen tag, exceeding the pre-reply probability.
    assert posterior == {True: 1}
    print("adaptive prefix probabilities", *sorted(values), "success mass",
          Q(sum(totals.values()), sum(prefixes.values())))


def replay_obstruction():
    # Earlier tag has a single bit in the other block. A later zero tag has
    # the same free view on both inputs. Block zero is the only changed row.
    rows = (0, 1)
    later = [(pair(row, 0), 0) for row in rows]
    earlier = [(pair(row, 1), 0) for row in rows]
    assert later[0] == later[1] and earlier[0][0] != earlier[1][0]
    assert all(any(f != v[0] for v in earlier) for f in (0, 1))
    print("later views", later, "earlier views", earlier)


def estimates():
    assert 128 * 129**192 < 2**10 * 128**192
    assert 4**5 > 4 * 3**5
    for t in range(384, 512):
        h = t // 64
        assert (h - 2) * 128 >= t
        volume = sum(comb(3*t, j) for j in range(h+1))
        assert volume**64 < 2**(10*t)
    t, r, labels = 1024, 128, 2**20
    rho = Q(3, 4)
    inside = Q(0)
    first = {}
    for ell in range(t+1):
        last = rho**max(t-r-ell-1, 0)
        for kind, bound in (
            ("simple", (labels-1)*(2**ell+1)*last),
            ("by level", (labels-1)*(rho**t + inside + last)),
            ("shared", rho**t + (labels-1)*(inside+last))):
            if bound >= 1:
                first.setdefault(kind, ell)
        if len(first) == 3:
            break
        inside += 2**ell * last
    assert first == {"simple": 249, "by level": 249, "shared": 249}
    print("first budgets passing necessary tests", first)


if __name__ == "__main__":
    tag_events()
    raw_rows()
    adaptive()
    replay_obstruction()
    estimates()
