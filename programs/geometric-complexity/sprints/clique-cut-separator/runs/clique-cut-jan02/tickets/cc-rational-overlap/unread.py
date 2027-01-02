"""Replay one-side trades at individually specified unread positions."""
from itertools import combinations, product
from random import Random
from slice import g, trade


def roles(m):
    lit = list(product(range(m), (-1, 1)))
    yield ()
    for a in lit:
        yield (a,)
    for a, b in combinations(lit, 2):
        if a[0] != b[0]:
            yield a, b


def example(seed):
    m, l = 3, 12
    R = 2*m*l
    names = list(range(3*R))
    rng = Random(seed)
    rng.shuffle(names)
    markers = names[:l]
    used = iter(names[l:])
    block = {a: [next(used) for _ in range(l)] for a in product(range(m), (-1, 1))}
    cuts = {x: set(markers).union(*(block[i, b] for i, b in enumerate(x)))
            for x in product((-1, 1), repeat=m)}
    free = {a: iter(t) for a, t in block.items()}
    mark = iter(markers)
    changes, seen = {}, set()
    for role in roles(m):
        labs = [next(free[a]) for a in role]+[next(mark) for _ in range(2-len(role))]
        cyc = labs+[next(used), next(used)]
        assert not seen.intersection(cyc)
        seen.update(cyc)
        changes[role] = {e: w*(-1)**len(role) for e, w in trade(*cyc).items()}
    tests = 0
    for side, level in product((0, 1), (0, 7, 65)):
        bit = 1 << level
        base = {}
        for delta in changes.values():
            for e, w in delta.items():
                # Make either direction legal by common cancellation digits.
                b = (rng.getrandbits(100) & ~bit) | (bit if w*(-1)**side < 0 else 0)
                base[e] = (2**110+b, b)
        for t in product((-1, 0, 1), repeat=m):
            active = {e: w for role, Y in changes.items() if all(t[i] == b for i, b in role)
                      for e, w in Y.items()}
            mod = {}
            for e, v in base.items():
                z = list(v)
                if e in active:
                    z[side] ^= bit
                mod[e] = z[0]-z[1]-2**110
                assert mod[e] == active.get(e, 0)*bit
                assert z[1-side] == v[1-side] and (z[side] ^ v[side]) & ~bit == 0
            assert all(sum(w for e, w in mod.items() if i in e) == 0 for i in seen)
            for x, S in cuts.items():
                assert sum(w for (i, j), w in mod.items() if i in S and j in S) == (
                    bit*g(sum(a == b for a, b in zip(x, t))))
                tests += 1
    return len(changes), tests


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("roles, one-field cut checks", *example(28))
