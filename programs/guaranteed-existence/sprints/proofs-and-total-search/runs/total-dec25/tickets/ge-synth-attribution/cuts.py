"""Complete local controls for the auxiliary-only XOR and split reduction."""
from itertools import product


def bits(n):
    return product(range(2), repeat=n)


def descent_sum(lits, cut):
    # Two parity end checks and the two types of transitions.
    return (1-cut[0]+cut[-1]+sum(
        a*(1-b)*x-(1-a)*b for a, b, x in zip(cut, cut[1:], lits)))


def test_chains():
    cases = 0
    for n in range(1, 9):
        for x in bits(n):
            prefix = [1]
            for a in x:
                prefix.append(prefix[-1]*a)
            assert prefix[-1] == all(x) and prefix[0]
            for a, b, r in zip(prefix, prefix[1:], x):
                assert not ((a and not b and r) or (not a and b))
            for y in bits(n+1):
                assert int(all(x))*descent_sum(x, y) == int(all(x))
                cases += 1
    print("chain tests", cases)


def split_violations(mismatch, internal):
    blocks = [mismatch[:2]] + [[b] for b in mismatch[2:-2]] + [mismatch[-2:]]
    z = (1,)+internal+(0,)
    return [a and not b and not any(u) for a, b, u in zip(z, z[1:], blocks)]


def test_words():
    count = pins = 0
    for w in (4, 5):
        for mismatch in bits(w):
            for z in bits(w-3):
                first_zero = (z+(0,)).index(0)
                v = split_violations(mismatch, z)
                if not any(mismatch):
                    assert v[first_zero]
                count += 1
            for backward in (0, 1):
                hits = [i for i, b in enumerate(mismatch) if b]
                pos = (hits[-1] if backward else hits[0]) if hits else 0
                block = max(0, min(w-3, pos-1))
                z = tuple(int(i < block) for i in range(w-3))
                assert sum(split_violations(mismatch, z)) == int(not hits)
                if not backward and any(mismatch[:2]):
                    assert not any(z)
                if backward and any(mismatch[-2:]):
                    assert all(z)
        # Each of the two relevant end pairs can be pinned adversarially.
        for word in bits(w):
            for side in (0, 1):
                bad = 0
                for a, b, p, q, rev in bits(5):
                    y = (word[a] != p) if not side else (word[-2+b] != q)
                    bad += int(side == rev and y)
                assert bad == 8
                pins += 1
    print("word/boundary tests", count, "forced-bit tests", pins)


if __name__ == '__main__':
    test_chains()
    test_words()
