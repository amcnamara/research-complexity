"""Small completed layers. The expanding source here is complete bipartite."""
from itertools import product
from random import Random


def example(n):
    # d=n shifts for this finite test. Mark one monotone run of each
    # shift, with wrapped or unwrapped part first in alternate layers.
    slots, sweeps = [], [[], []]
    for a in range(n):
        run = [(i, (i+a) % n) for i in range(n) if (i+a >= n) == (a % 2 == 1)]
        masks = []
        for b in (0, 1):
            mask = {edge[b] for edge in run}
            masks.append(mask)
            sweeps[b] += [(a, i) for flag in (True, False)
                          for i in range(n) if (i in mask) == flag]
        missing = [sorted(set(range(n))-m) for m in masks]
        slots.extend((a, l, r) for l, r in run + list(zip(*missing)))
    assert {(l, r) for a, l, r in slots} == set(product(range(n), repeat=2))
    sigma = []
    for b in (0, 1):
        order = [(s[0], s[b+1]) for s in slots]
        assert sweeps[b] == order
        lookup = {x: v for v, x in enumerate(order)}
        sigma.append([lookup[(a+1) % n, i] for a, i in order])
    return sweeps, sigma


def cuts(n, sigma):
    p = n*n
    arcs = [(1 << v, 1 << w) for perm in sigma for v, w in enumerate(perm)]
    count = 0
    for mask in range(1, 1 << p):
        size = mask.bit_count()
        if 2*size <= p:
            cross = sum(bool(mask & v) != bool(mask & w) for v, w in arcs)
            assert 2*n*cross >= size  # h=1/(2d)
            count += 1
    return count


def labels(sigma):
    # n=2. All two-colorings light at the identity port.
    count = 0
    for word in product(range(2), repeat=16):
        if sum(word[:12:3]) != 2:
            continue
        a = sum(len(set(word[i:i+3])) > 1 for i in range(0, 12, 3))
        splits = 0
        for b in (0, 1):
            t = {i for i in range(4) if word[3*i] != word[12+i]}
            t.update(w for v, w in enumerate(sigma[b]) if word[3*v+1+b] != word[12+w])
            splits += len(t)
        # The sharper integral lower bound on the crossing count is
        # two here because cycles have even boundary.
        assert a + splits >= 1
        count += 1
    return count


def check(n, fields, sweeps, sigma, z, y):
    for b in (0, 1):
        for (a, i), bits in zip(sweeps[b], z):
            fields[a][i][0] = bits & 1
            fields[(a+1) % n][i][1] = (bits >> (1+b)) & 1
        observed = sum((fields[a][i][0] ^ fields[a][i][1])*bit
                       for (a, i), bit in zip(sweeps[b], y)) % 2
        expected = sum((z[v] & y[v]) + ((z[v] >> (1+b)) & y[w])
                       for v, w in enumerate(sigma[b])) % 2
        assert observed == expected


def main():
    rng = Random(92)
    cut_count = rows = 0
    for n in (2, 3, 4):
        sweeps, sigma = example(n)
        cut_count += cuts(n, sigma)
        if n == 2:
            print("light colorings", labels(sigma))
        fields = [[[None, None] for _ in range(n)] for _ in range(n)]
        p = n*n
        for i, j in product(range(3*p), range(p)):
            z, y = [0]*p, [0]*p
            z[i//3], y[j] = 1 << (i % 3), 1
            check(n, fields, sweeps, sigma, z, y)
            rows += 1
        for _ in range(150):
            z = [rng.randrange(8) for _ in range(p)]
            y = [rng.randrange(2) for _ in range(p)]
            check(n, fields, sweeps, sigma, z, y)
            rows += 1
    print("slot sets, parity blocks", cut_count, rows)


if __name__ == "__main__":
    main()
