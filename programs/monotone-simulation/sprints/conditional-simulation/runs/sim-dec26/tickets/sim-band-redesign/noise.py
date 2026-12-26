"""Rigid role tests, the common chain and trimming paired levels."""
from itertools import permutations, product
from random import Random


def edge_set(x):
    # Central vertex 0 and three branches of distinct sizes.
    ends = [(0, 1), (0, 2), (2, 3), (0, 4)]
    ends += [(i, i+1) for i in range(4, len(x)-1)]
    return frozenset((1 << x[i]) + (1 << x[j]) for i, j in ends)


def rigid():
    t = []
    for p in (7, 8):
        arrays = [edge_set(q) for q in permutations(range(p))]
        assert len(set(arrays)) == len(arrays)
        t.append(len(arrays))
    return t


def charges():
    rng = Random(20261226)
    codes = [edge_set(tuple(rng.sample(range(20), 7))) for _ in range(8)]
    assert len(set(codes)) == len(codes)
    count = 0
    run = 0

    def trigger(word, data):
        return any(any(x & e == e for e in codes[c]) for c, x in zip(word, data))

    for _ in range(400):
        h = 9
        words = {tuple(rng.randrange(8) for _ in range(h)) for _ in range(256)}
        path = rng.choice(sorted(words))
        data = [0]*h
        for i in range(h):
            assert not trigger(path, data)
            alternatives = [q for q in words if q[:i] == path[:i] and q[i] != path[i]]
            if alternatives:
                other = rng.choice(alternatives)
                assert not trigger(other, data)
                data[i] = next(iter(codes[other[i]]-codes[path[i]]))
                assert trigger(other, data)
                assert not trigger(path, data)
                count += 1
            run += 1
    return run, count


def paired():
    saturations = 0
    for K in range(2, 17):
        for yes, no in product(range(K), repeat=2):
            keys = set()
            for z, f in product(range(4*K+1), (0, 1)):
                keys.add((z+(yes if f else no), f))
            assert all((i, y) in keys for i in range(K, 4*K) for y in (0, 1))
            for L, R in product(range(K), repeat=2):
                assert L < K and 4*K+R >= 4*K
            saturations += 1
    checks = 0
    for k in range(1, 4):
        # 3k-1 pairs, indexed by the consecutive yes at t and no at t+1.
        for pred in product((0, 1), repeat=2*(3*k-1)):
            descents = sum(x > y for x, y in zip(pred, pred[1:]))
            edge = sum(pred[::2])-sum(pred[1::2])
            assert edge <= descents
            checks += 1
    return saturations, checks


def pivot():
    def g(x):
        return x & 1

    def cost(x):
        return 2*x.bit_count()+1-g(x)
    controls = strict = bad = 0
    for y, z in product(range(8), repeat=2):
        if not g(y) or g(z):
            continue
        if y.bit_count() > z.bit_count():
            continue
        for a, b in product(range(8), repeat=2):
            for i in range(3):
                yes, no = [a, b], [a, b]
                yes.insert(i, y)
                no.insert(i, z)
                if any(g(x) for x in yes[:i]) or any(not g(x) for x in yes[i+1:]):
                    continue
                ykey = 2*sum(map(cost, yes))+1
                nkey = 2*sum(map(cost, no))
                assert ykey < nkey
                strict += 1
                bad += y.bit_count() == z.bit_count()
    for x, e in product(range(8), range(2)):
        r = cost(x)
        for threshold in range(9):
            test = r >= threshold or (e and 2*x.bit_count()+1 >= threshold)
            assert test == (r+e*g(x) >= threshold)
            controls += 1
    for r, a, b, f in product(range(15), range(2), range(2), range(2)):
        assert r+max(a, min(b, f)) == max(r+a, min(r+b, r+f))
        controls += 1
    return controls, strict, bad


if __name__ == "__main__":
    print("gates, reversed pivots, ties in weight", pivot())
    print("rigid permutations", rigid())
    print("positions, branching charges", charges())
    print("paired intervals, predictions", paired())
