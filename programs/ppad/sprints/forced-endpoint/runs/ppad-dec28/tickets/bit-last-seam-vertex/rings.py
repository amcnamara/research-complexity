"""Six-neighbour words. Exhaust all center colours and incident triangle cuts."""
from collections import Counter
from itertools import product


def inc(a, b):
    return (b-a+1) % 3-1


def cap(k, a, b):
    return k-(k+a-b) % 3


def pairs(r):
    return zip(r, r[1:]+r[:1])


def allowed(r):
    return {c: i for i, (a, b) in enumerate(pairs(r)) for c in range(3)
            if inc(a, b) == 1 and c not in (a, b)
            and sum(c not in (u, v) and u != v for u, v in pairs(r)) == 1}


def check(r):
    out = allowed(r)
    for c in range(3):
        signs = [(inc(c, a)+inc(a, b)+inc(b, c))//3 for a, b in pairs(r)]
        actual = [i for i in range(6) if signs == [int(t == i) for t in range(6)]]
        assert actual == ([out[c]] if c in out else [])
    for f in set(out.values()):
        S = {0, 1, 2}
        for i, (u, v) in enumerate(pairs(r)):
            for a, b, w in [(v, u, int(f == i)), (u, v, -int(f == i))]:
                lhs = cap(2, a, b)+inc(b, a)
                assert lhs >= 3*w
                if lhs == 3*w:
                    S &= {c for c in range(3) if (1+a-c) % 3 <= (2+a-b) % 3}
        assert S == {c for c, t in out.items() if t == f}
    return out


if __name__ == "__main__":
    stats = Counter()
    for r in product(range(3), repeat=6):
        out = check(r)
        if sum(inc(a, b) for a, b in pairs(r)) != 3:
            assert not out
            continue
        steps = sum(a != b for a, b in pairs(r))
        assert len(out) == (3 if steps == 3 else 2)
        stats[steps, r[0] != r[3], len({i//3 for i in out.values()}) == 2] += 1
    print("nonzero steps, different vertical pair, both sides", dict(stats))
    assert check((2, 2, 0, 1, 2, 2)) == {0: 3, 1: 1, 2: 2}
    assert check((2, 2, 0, 1, 2, 1)) == {1: 1, 2: 2}
