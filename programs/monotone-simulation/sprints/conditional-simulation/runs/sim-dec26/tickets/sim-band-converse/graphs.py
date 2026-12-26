"""Finite controls for the mixed weights and the two local graph tests."""
from itertools import combinations, product
from math import comb


def pair(a, b):
    return (a, b) if a < b else (b, a)


def edges(nodes):
    return {pair(x, y) for x, y in combinations(nodes, 2)}


def cross(groups):
    return edges(sum(groups, ())) - set().union(*(edges(c) for c in groups))


def parts(u, r, bits, reserve=()):
    # Reserve two vertices per switch part and predetermined disjoint pairs.
    groups = []
    for i, bit in enumerate(bits):
        a, b, c, d = range(4*i, 4*i+4)
        groups.extend([(a, c), (b, d)] if bit else [(a, b), (c, d)])
    groups.extend(reserve)
    assert len(groups) <= r
    available = iter(sorted(set(range(u)) - set(sum(groups, ()))))
    while len(groups) < r:
        groups.append(tuple(next(available) for _ in range(min(2, u - 2*len(groups)))))
    for i, x in enumerate(available):
        groups[i] += (x,)
    assert sorted(sum(groups, ())) == list(range(u))
    assert max(map(len, groups)) - min(map(len, groups)) <= 1
    return groups


def diagonal_test(groups, graph, enabled):
    # One Boolean relation per pair of choices. Rebuild all gates from the
    # preceding stage, including unary gates on the diagonal.
    rel = {(a, b): a in enabled if a == b else pair(a, b) in graph
           for a in sum(groups, ()) for b in sum(groups, ())}
    for t in range(len(groups)-1, 0, -1):
        vs = sum(groups[:t], ())
        rel = {(a, b): rel[a, b] and any(
            rel[a, z] and rel[b, z] and rel[z, z] for z in groups[t])
               for a in vs for b in vs}
    return any(rel[a, a] for a in groups[0])


def all_subsets(items):
    for r in range(len(items)+1):
        yield from map(set, combinations(items, r))


def local():
    deletes = additions = 0
    for u in (5, 6):
        b = (u+1)//2
        for bit in (0, 1):
            y = parts(u, b, (bit,))
            possible = [(edges(xs), set(xs)) for xs in product(*y)]
            for graph in all_subsets(sorted(cross(y))):
                for enabled in all_subsets(range(u)):
                    expected = any(es <= graph and xs <= enabled for es, xs in possible)
                    assert diagonal_test(y, graph, enabled) == expected
                    deletes += 1
            z = parts(u, b-1, (bit,))
            forbidden = edges(range(u)) - cross(z)
            reps = {xs[0] for xs in z}
            required = {e for e in cross(z) if reps.intersection(e)}
            if bit:
                required.add((0, 1))
            candidates = [edges(xs) for xs in combinations(range(u), b)]
            for extra in all_subsets(sorted(edges(range(u)) - required)):
                expect = any(c <= required | extra for c in candidates)
                assert bool(forbidden & extra) == expect
                additions += 1
    return deletes, additions


def weights():
    patterns = total = 0
    for u in (34, 35, 62, 65, 94, 95):
        b = (u+1)//2
        for h in range(1, b//5+1):
            for bits in product((0, 1), repeat=3):
                sensors = {(4*i, 4*i+1) for i in range(3)}
                high = {e for i, e in enumerate(sorted(sensors)) if bits[i]}
                y = parts(u, b, bits)
                clique = edges([g[0] for g in y])
                cover = cross(y)
                reserve = [(12+2*i, 13+2*i) for i in range(min(3*h, b-h-6))]
                z = parts(u, b-1, bits, reserve)
                reps = {g[0] for g in z}
                top = cross(z)
                core = {e for e in top if reps.intersection(e)} | high
                sparse = cross(parts(u, b-h, bits, reserve))
                assert all(g & sensors == high for g in (clique, cover, top, core, sparse))
                assert high <= sparse and core <= top and clique <= cover
                w, t = len(clique), len(top)
                assert w == comb(b, 2) and len(cover) >= t
                assert len(core) <= len(sparse) and len(high) <= w
                assert all(pair(a, b) not in sparse | top for a, b in reserve)
                patterns += 1
                total += t-w+1
    return patterns, total


def lists():
    # Identical and different lists, each potentially almost a clique.
    v, u, h, p = 32768, 4096, 3, 4
    b = u//2
    # Simulate all distinct sets here, so multiplicities are unnecessary.
    neighborhoods = [set((i+j) % u for j in range(b-2*h)) for i in range(0, u, 127)]
    neighborhoods += [set(range(i, u, 2)) for i in range(2)]
    free = set(range(4*p, u))
    reserved = []
    for _ in range(3*h):
        todo = neighborhoods[:]
        while todo:
            # Greedy by two successive incidences, a finite control only.
            assert all(len(s & free) >= u/3 for s in todo)
            a = max(free, key=lambda x: sum(x in s for s in todo))
            free.remove(a)
            z = max(free, key=lambda x: sum(x in s and a in s for s in todo))
            free.remove(z)
            reserved.append((a, z))
            rest = [s for s in todo if a not in s or z not in s]
            assert len(rest) <= len(todo)*15/16
            todo = rest
    assert len(reserved) <= b-h-2*p
    assert all(sum(a in s and z in s for a, z in reserved) >= 3*h for s in neighborhoods)
    assert len(neighborhoods) <= v
    return len(neighborhoods), len(reserved)


if __name__ == "__main__":
    print("lower and upper graphs", *local())
    print("patterns and covered mixed weights", *weights())
    print("exterior lists and disjoint reserved pairs", *lists())
