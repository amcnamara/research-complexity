"""Cost an entire list by disjoint refinements, retaining peak one."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from types import SimpleNamespace
import sys

sys.dont_write_bytecode = True
from minimal import Family  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'ge-surplus-short'))
from prices import Board, square_error  # noqa: E402


def cases(g, seed):
    for a, b, h in product((1, -1), repeat=3):
        flags = a*g.a, b*g.b, h*g.h
        if a == b == -1:
            yield 1, ('zero',), flags
        elif a == b == h == 1:
            for w, c in seed.items():
                i = next(i for i, src in enumerate(g.raw) if set(src) <= w)
                yield c, ('main', i), (*flags, *w, g.gs[i])
                yield c, ('spoke', i, -1), (*flags, *w, -g.gs[i])
        else:
            for i, (s, (u, v), pat) in enumerate(zip(g.gs, g.D, g.raw)):
                for e, f in product((1, -1), repeat=2):
                    prefix = (*flags, e*u, e*v, f*g.ys[0])
                    c = e*f
                    if a == -1:
                        yield c, ('same', i, e, h), (*prefix, h*s)
                        yield c, ('spoke', i, -h), (*prefix, -h*s)
                    elif b == 1:
                        assert h == -1
                        yield c, ('select', i, e), (*prefix, -s)
                        yield c, ('spoke', i, 1), (*prefix, s)
                    else:
                        yield c, ('select', i, e), (*prefix, -s)
                        yield c, ('main', i), (*prefix, s, *pat)
                        for j, x in enumerate(pat):
                            yield c, ('test', i, x), (*prefix, s, *pat[:j], -x)


def switched(f, seed):
    g = f.guard
    old, lifted = {}, {}
    for c, key, raw in cases(g, seed):
        w = frozenset(raw)
        if any(-x in w for x in w):
            continue
        assert g.sources[key] <= w and w not in old
        old[w] = c
        start, blocks, z = f.groups[key]
        if blocks:
            cuts = [[*z[:i], *(-q for q in z[i:i+1])] for i in range(len(blocks))]
        else:
            cuts = [[-z[0]], [z[0]]]
        # Each cut contains its claimed violation, and the cuts partition.
        assert sum(Q(1, 2**len(p)) for p in cuts) == 1
        for i, p in enumerate(cuts):
            assert all(any(-x in r for x in p) for r in cuts[:i])
            t = w.union(p)
            assert len(t) == len(w)+len(p) and t not in lifted
            assert set(f.triples[start+i]) <= t
            lifted[t] = (c, start+i)
    square_error(SimpleNamespace(inputs=g.N), old)
    return lifted


def counts(f, lifted):
    g = f.guard
    hubs = (g.a, g.b, g.h)
    # Each deficit replacement uses a private pair. Check all descendant
    # guards as disjoint partitions and all final source inclusions.
    sizes = Counter(f.origin)
    depth = Counter()
    desc = defaultdict(list)
    for j, (_, _, a, b, bounds) in enumerate(f.replacements):
        for i, (lo, hi) in enumerate(zip(bounds, bounds[1:])):
            for k in range(lo, hi):
                desc[k].extend((a if i >= 2 else -a, b if i % 2 else -b))
    classes = defaultdict(list)
    for k, origin in enumerate(f.origin):
        word = desc[k]
        assert all(abs(x) > f.size0 for x in word)
        assert len({abs(x) for x in word}) == len(word)
        assert set(f.final[k]) <= set(f.middle[origin]).union(word)
        assert all(any(-x in other for x in word) for other in classes[origin])
        classes[origin].append(word)
        depth[origin] = max(depth[origin], len(word))
    for words in classes.values():
        assert sum(Q(1, 2**len(t)) for t in words) == 1
    # For each broken link count its 17 branches, including the first
    # violated enforcer on each disabled word, then their final descendants.
    link = {}
    for j, p, q, t, a, b, c, d in f.edges:
        cost, extra = sizes[j], 1+depth[j]
        assert set(f.middle[j]) == {p, -q, t}
        for z in product((1, -1), repeat=4):
            w = {-t, *(x*s for x, s in zip((a, b, c, d), z))}
            src = next(k for k in range(j+1, j+7) if set(f.middle[k]) <= w)
            cost += sizes[src]
            extra = max(extra, 5+depth[src])
        link[q] = (p, cost, extra)
    # Trace actual chains in placement order.
    chains = defaultdict(list)
    local = {}
    for i, src in enumerate(f.triples):
        path = []
        for x, r in zip(src, f.middle[i]):
            if not chains[x]:
                assert r == x
            else:
                assert link[r][0] == chains[x][-1]
            chains[x].append(r)
            if abs(x) not in hubs:
                path.extend(chains[x][1:])
        local[i] = path
    by_case = defaultdict(list)
    for w, (c, i) in lifted.items():
        flags = tuple(x if x in w else -x for x in hubs)
        assert set(flags) <= w
        by_case[flags].append((w, c, i))

    def failures(roots, path, width):
        fixed = set(roots)
        total = bound = 0
        for step, q in enumerate(path, 1):
            p, cost, extra = link[q]
            assert p in fixed and q not in fixed and -q not in fixed
            total += cost
            bound = max(bound, width+step+extra)
            fixed.add(q)
        return total, bound

    support = degree = 0
    mass = peak = Q(0)
    assert len(by_case) == 8
    for flags, terms in by_case.items():
        path = [q for x in flags for q in chains[x][1:]]
        units, level = failures(flags, path, 3)
        degree = max(degree, level)
        support += units
        mass += units
        if units:
            peak = Q(1)
        prefix = set(path)
        for w, c, i in terms:
            # Original tests retained exactly. Later branch bits are fresh.
            assert all(abs(x) <= f.size0 - 6*len(f.edges) for x in w)
            assert not prefix.intersection(local[i])
            assert set(f.middle[i]) <= w.union(prefix, local[i])
            units, level = failures(w, local[i], len(w)+len(path))
            support += units + sizes[i]
            mass += abs(c)*(units+sizes[i])
            degree = max(degree, level, len(w)+len(path)+len(local[i])+depth[i])
            peak = max(peak, abs(c))
    assert peak == 1 and degree <= f.size and mass >= len(f.final)
    print("whole list support, mass, peak, degree", support, mass, peak, degree)


if __name__ == '__main__':
    for n in (3, 4):
        board = Board(n, True, False)
        seed = board.vector()
        square_error(board, seed)
        f = Family(board.clauses)
        v = switched(f, seed)
        print("n, seed support, split support", n, len(seed), len(v))
        counts(f, v)
