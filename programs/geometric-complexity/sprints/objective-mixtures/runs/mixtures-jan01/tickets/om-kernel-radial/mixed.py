"""Actual-mask checks for mixed.md including first-block passive traces."""

from itertools import combinations, product
from math import comb


def split(r, u):
    k = 3*r
    passive = set(range(2*r+u, k))
    active = list(range(2*r, 2*r+u)) + [0, 1, 2]
    # No subsets of positive passive length other than the full trace.
    law = {}
    for mask in combinations(range(2*r), r):
        law[frozenset(mask)] = 10**80
    for bits in product((0, 1), repeat=u):
        picked = {2*r+j for j, bit in enumerate(bits) if bit}
        a = picked | passive | set(range(u-len(picked)))
        law[frozenset(a)] = 1+len(picked)
    assert len(law) == comb(2*r, r)+2**u
    total = sum(law.values())
    for i in range(k):
        f = sum(weight for a, weight in law.items() if i in a)
        assert f > 0 and ((4*f >= total) == (i < 2*r))
    # Project onto one active list and the two possible passive traces.
    traces = {(tuple(l in a for l in active), bool(a & passive))
              for a in law}
    assert all(len(a) == r and (not a & passive or passive <= a) for a in law)
    n = 0
    mixed = 0
    for types in product((0, 1, 2), repeat=len(active)):
        for flags, outside in traces:
            if any(kind == 1 and bit for kind, bit in zip(types, flags)):
                continue
            chosen = [l for l, kind, bit in zip(active, types, flags)
                      if bit and kind == 2]
            blocks = [set(chosen[j:j+2]) for j in range(0, len(chosen), 2)]
            if outside:
                if not blocks:
                    blocks.append(set())
                blocks[0] |= passive
                mixed += len(blocks) > 1
            expected = set(chosen) | (passive if outside else set())
            assert all(len(b-passive) <= 2 and b & passive in (passive, set())
                       for b in blocks)
            assert sum(map(len, blocks)) == len(expected)
            assert set().union(*blocks) == expected
            assert 2*len(blocks) <= 2 + (len(chosen) if len(chosen) > 2 else 0)
            n += 1
    return len(law), len(traces), n, mixed


if __name__ == "__main__":
    print("masks, distinct traces, missed cases, mixed splits", split(9, 3))
