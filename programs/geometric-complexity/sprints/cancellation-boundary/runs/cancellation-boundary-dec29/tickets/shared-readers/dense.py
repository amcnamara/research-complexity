"""Exact incidence and common-price tests. No support optimization."""
from itertools import combinations, product
from random import Random


def row(b, j):
    return 3*b+j-1


def edge(a, b):
    return (a, b) if a < b else (b, a)


def pair_batches(s, c):
    # Circular factorization. Only a short tail can cross a boundary.
    h = s-1
    tail = []
    for z in range(h):
        factor = [(h, z)] + [((z-i) % h, (z+i) % h) for i in range(1, s//2)]
        bad = {u for e in tail for u in e}
        factor.sort(key=lambda e: e[0] in bad or e[1] in bad)
        left = tail + factor
        cut = len(left)//c*c
        for j in range(0, cut, c):
            batch = left[j:j+c]
            assert len({u for e in batch for u in e}) == 2*c
            yield batch
        tail = left[cut:]


def layouts(m, n):
    s, c, q = 9*m//2, n*(n-1)//2, n*(n+1)//2
    exits = []
    for u in range(s):
        omitted = u//3 if u < 3*m else 0
        exits.append([a for a in range(m) if a != omitted][2:])

    def attach(used, marked):
        assert all(u not in used for u, a in marked)
        used.update(u for u, a in marked)
        rest = (i for i in range(s) if i not in used)
        return [(u, next(rest), a) for u, a in marked]

    for batch in pair_batches(s, c):
        used = {u for e in batch for u in e}
        singles = []
        for u in range(s):
            if u not in used and exits[u]:
                singles.append((u, exits[u].pop()))
                if len(singles) == n:
                    break
        assert len(singles) == n
        yield attach(used, singles) + [(a, b, None) for a, b in batch]
    available = [(u, a) for u in range(s) for a in exits[u]]
    k = len(available)//q
    assert k >= m
    for i in range(k):
        yield attach(set(), available[i:k*q:k])


def check():
    m, n = 152, 7
    s = 9*m//2
    mon = list(combinations(range(n+1), 2))
    q = len(mon)
    needed = 2*(n+1)*(n-1)+2*q
    assert needed == m
    rng = Random(941)
    # Pick desired integral prices. First set all pair marks on E.
    tests = list(layouts(m, n))
    eprice, yprice = {}, {}
    wants = []
    for batch in tests:
        assert len(batch) == q and len({u for a,b,_ in batch for u in (a,b)}) == 2*q
        target = [rng.randrange(-100, 101) for _ in mon]
        wants.append(target)
        for (i, j), (a, b, alpha), z in zip(mon, batch, target):
            if alpha is None:
                assert i and edge(a, b) not in eprice
                eprice[edge(a, b)] = z
    checks = 0
    collided = 0
    for index, (batch, target) in enumerate(zip(tests, wants)):
        neg = [rng.randrange(2) for _ in range(m)]
        used = {u for a, b, _ in batch for u in (a, b)}
        pool = iter(b for b in range(m) if not any(row(b, j) in used for j in (1, 2, 3)))
        groups = [[next(pool) for _ in range(2*n-2)] for i in range(n+1)]
        sources = [iter(g) for g in groups]
        # Each internal link contributes an E literal which equals X_i
        # when flip is one and its complement otherwise.
        links, readers = [], {}
        for i, g in enumerate(groups):
            nxt = (i+1) % (n+1)
            for a, b in zip(g, g[1:] + [groups[nxt][0]]):
                links.append((row(a, 3), row(b, 2), i, neg[a]))
                if b == groups[nxt][0]:
                    readers[edge(i, nxt)] = (i, nxt, neg[a])
        for i, j in mon:
            if (i, j) not in readers:
                a, b = next(sources[i]), next(sources[j])
                links.append((row(a, 1), row(b, 1), i, 0))
                readers[i, j] = (i, j, 0)
        for (i, j), (a, b, _) in zip(mon, batch):
            for label, ext in ((i, a), (j, b)):
                links.append((row(next(sources[label]), 1), ext, label, 0))
        assert all(not list(source) for source in sources)
        assert len({u for a, b, _, _ in links for u in (a, b)}) == 2*len(links)
        assert set(readers) == set(mon)
        # Compute the correction in the common dictionary.
        single = [0]*(n+1)
        const = 0
        for a, b, i, flip in links:
            e = eprice.get(edge(a, b), 0)
            single[i] += e*(2*flip-1)
            const += e*(1-flip)
        for (i, j), (a, b, alpha), z in zip(mon[n:], batch[n:], target[n:]):
            assert i > 0
            if alpha is not None:
                assert (a, alpha) not in yprice
                e = eprice.get(edge(a, b), 0)
                collided += int(edge(a, b) in eprice)
                yprice[a, alpha] = e-z
                single[i] += e-z
        const += single[0]
        for (i, j), (a, b, alpha), z in zip(mon[:n], batch[:n], target[:n]):
            assert i == 0 and alpha is not None and (a, alpha) not in yprice
            e = eprice.get(edge(a, b), 0)
            yprice[a, alpha] = e + single[j]-z
            const += yprice[a, alpha]
        # No later assigned Y mark can be active on these outputs.
        samples = product(range(2), repeat=n) if index in (0, len(tests)-1) else [
            tuple(rng.randrange(2) for _ in range(n))]
        for bits in samples:
            x = (1,) + bits
            val = sum(eprice.get(edge(a, b), 0) * (1-(x[i]^f)) for a, b, i, f in links)
            for (i, j), (a, b, alpha) in zip(mon, batch):
                l, h, f = readers[i, j]
                flag = x[l] ^ f
                assert (f*x[h] + (1-2*f)*flag*x[h]) == x[i]*x[j]
                val += eprice.get(edge(a, b), 0)*x[i]*x[j]
                if alpha is not None:
                    assert alpha != a//3 or a >= 3*m
                    val += yprice[a, alpha]*x[i]*(1-x[j])
            assert val == const + sum(z*x[i]*x[j] for (i, j), z in zip(mon, target))
            checks += 1
    count = len(eprice)+len(yprice)
    short = s*(s-1)//2+s*(m-3)-count
    assert count == q*len(tests) and 0 <= short < n*n and collided
    print("layouts", len(tests), "edge marks", len(eprice), "exit marks", len(yprice),
          "remainder", short, "shared pair marks", collided, "score checks", checks)


if __name__ == "__main__":
    check()
