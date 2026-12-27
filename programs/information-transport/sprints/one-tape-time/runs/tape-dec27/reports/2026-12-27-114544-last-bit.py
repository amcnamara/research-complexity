"""Finite tests for the interval proof. Plain Python 3, no external data."""
from itertools import combinations, product
from math import comb


def continuations():
    # Test language on two p-bit halves: accept copies and copies with
    # their final bit toggled. The extra flag reports exact copies only.
    flips = conflicts = 0
    for p in range(2, 9):
        for x in range(1 << p):
            tail = x ^ 1
            assert x != tail and x >> 1 == tail >> 1
            flips += 1
            for y in range(1 << p):
                if x == y or (x ^ y) & 1:
                    continue
                # The positive reference x,tail and the wrong mixture
                # y,tail now see the same zero signal. This suffix needs
                # opposite verdicts despite identical flag values.
                assert x != tail and y != tail
                assert y >> 1 != tail >> 1
                conflicts += 1
    # Enumerate all assignments of three states to four prefixes ending in zero.
    # Could state, suffix and reply determine the required output?
    def consistent(assign, include_flips):
        required = {}
        for a, state in zip(range(0, 8, 2), assign):
            for b in range(8):
                accepts = (a >> 1 == b >> 1) if include_flips else a == b
                key = (state, b, a == b)
                if required.setdefault(key, accepts) != accepts:
                    return False
        return True
    trials = list(product(range(3), repeat=4))
    assert all(consistent(t, False) for t in trials)
    assert not any(consistent(t, True) for t in trials)
    return flips, conflicts, len(trials)


def clipping():
    # Range includes the landing cell. Clip every tile to the range.
    # Check the edge count and the cost of indexing a subset of changes.
    cases = dropped = 0
    for n in range(1, 7):
        for v in range(1, 6):
            for shift in range(v):
                starts = [0] + [i for i in range(1, n) if (i + shift) % v == 0]
                tiles = list(zip(starts, starts[1:] + [n]))
                for bits in product(range(2), repeat=2*n):
                    r = d = 0
                    choices = 1
                    for seq in (bits[:n], bits[n:]):
                        r += sum(a != b for a, b in zip(seq, seq[1:]))
                        recovered = []
                        for a, b in tiles:
                            idx = [i for i in range(a+1, b) if seq[i] != seq[i-1]]
                            d += len(idx)
                            choices *= comb(b-a-1, len(idx))
                            recovered.append(seq[a])
                            for i in range(a+1, b):
                                recovered.append(recovered[-1] ^ (i in idx))
                        assert tuple(recovered) == seq
                    assert d <= r
                    assert choices <= comb(2*n, d)
                    cases += 1
                    dropped += r > d
    assert dropped
    return cases, dropped


def relative():
    # Count unavailable alternatives if arbitrary initial symbols were
    # forgotten. Relative differences need a common initial tape.
    checks = 0
    for start in product(range(3), repeat=4):
        for end in product(range(3), repeat=4):
            z = tuple((a-b) % 3 for a,b in zip(end,start))
            assert tuple((b+x) % 3 for b,x in zip(start,z)) == end
            changes = sum(a != b for a,b in zip(z,z[1:]))
            assert changes <= 2 * sum(x != 0 for x in z)
            checks += 1
    return checks


def products():
    # Three repeated chunks. For each ordered split of the input bits
    # into two owners, measure the product of independently observable
    # patterns. Freeze the last bit across donors. Paste a flipped suffix.
    checked = unsafe = 0
    p = 4
    words = [v*3 for v in product(range(2), repeat=p)]
    for first, last in combinations(range(3*p), 2):
        for beta in (0,1):
            donors = [x for x in words if x[-1] == beta]
            ref = donors[0]
            for split in range(first, last+1):
                left = {x[first:split] for x in donors}
                right = {x[split:last] for x in donors}
                mixed = {ref[:first]+a+b+ref[last:-1]+(1-beta,)
                         for a,b in product(left,right)}
                assert len(mixed) == len(left) * len(right)
                for y in mixed:
                    assert y[p-1] == y[2*p-1] != y[-1]
                    assert y not in words
                    # Stand-in finite language with two actual completions.
                    unsafe += (y[:-1]+(beta,)) not in words
                    checked += 1
    assert unsafe
    return checked, unsafe


if __name__ == "__main__":
    print("Flips, conflicting completions, three-state assignments", continuations())
    print("Clip cases, dropped edge cases", clipping())
    print("Relative tapes", relative())
    print("Mixed words, outside the toy language", products())
