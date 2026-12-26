"""Finite checks of the pivotal family, local counting and doubled offsets."""
from itertools import combinations
from math import comb


def mask(vertices):
    return sum(1 << i for i in vertices)


def labels(m):
    return [mask(e) for e in combinations(range(m), 2)]


def inside(edge, vertices):
    return edge & vertices == edge


def pivotal():
    # Fix the clique directly and certify every deletion by outsider
    # degrees. No search over cliques.
    v, k, m = 32, 16, 6
    n = comb(v, 2)
    tests = 0
    for word in range(1 << m):
        chosen = [i if word >> i & 1 else m+i for i in range(m)]
        chosen += list(range(2*m, k+m))
        assert len(set(chosen)) == k
        other = set(range(v)) - set(chosen)
        clique = set(combinations(sorted(chosen), 2))
        extras = [tuple(sorted((a, b))) for a in other for b in chosen[:-2]
                  if max(a, b) >= m]
        for weight in [(n+2)//3 + 1, n//2, 2*n//3]:
            graph = clique.union(extras[:weight - len(clique)])
            assert len(graph) == weight
            assert {mask(e) for e in graph if max(e) < m} == {
                e for e in labels(m) if inside(e, word)}
            assert all(sum(a in e for e in graph) <= k-2 for a in other)
            reserve = extras[weight - len(clique)]
            assert reserve not in graph
            assert all(sum(a in e for e in graph | {reserve}) <= k-2 for a in other)
            for e in clique:
                assert len(graph - {e}) == weight-1 and not clique <= graph - {e}
                same_weight = (graph - {e}) | {reserve}
                assert len(same_weight) == weight and not clique <= same_weight
                tests += 1
    return tests


def switched():
    # Whole-copy switch based on parity. Each link is used on 1/8 of
    # words. Test every possible choice of one frequent link per label.
    m = 4
    edges = labels(m)
    words = range(1 << m)
    y = [x << (m * (x.bit_count() % 2)) for x in words]
    for e in edges:
        for p in [e, e << m]:
            assert sum(inside(p, z) for z in y) * 8 == len(words)
    count = 0
    for selector in range(1 << len(edges)):
        designated = [e << (m * (selector >> j & 1)) for j, e in enumerate(edges)]
        for sites in range(1 << (2*m)):
            def certified(active):
                ans = 0
                for e, link in zip(edges, designated):
                    if inside(link, active):
                        ans |= e
                return ans
            width = sites.bit_count()
            forced = [certified(z & sites) for z in y]
            assert all(inside(f, x) for f, x in zip(forced, words))
            assert sum(1 << f.bit_count() for f in forced) <= len(words) << width
            assert sum(f.bit_count() for f in forced) <= len(words) * width
            assert certified(sites).bit_count() <= 8*width
            count += 1
    return count


def offsets():
    checks = 0
    for v in range(128, 10_001):
        k, n, m = (v+1)//2, comb(v, 2), v//3
        assert 3*comb(k, 2) <= n
        assert 3*(comb(k, 2) + (v-k)*(k-2) - m*m//4) > 2*n
        for h in [2*v, 4*v, 12*v, 2*n+2]:
            limit = 37*v + 3*h
            for parity in (0, 1):
                big = 64*limit + parity
                bits, target = comb(big, 2), (big+1)//2
                upper = comb(target+limit, 2)
                lower = comb(target-limit, 2)
                extra = (big-target-limit)*(target-2)
                # c + 2n <= upper and c >= lower. Test the two extremes
                # w=ceil(N/3),a=n and w=floor(2N/3),a=0.
                assert lower <= upper - 2*n
                assert (bits+2)//3 - 2*n - (upper-2*n) >= 0
                assert 2*bits//3 - lower <= extra
                checks += 1
    return checks


def widths():
    count = 0
    for n in range(1, 65):
        for width in range(1, 2*n + 3):
            d = (width + 1)//2
            blocks = (n + d - 1)//d
            assert 2*d-1 <= width < 2*(d+1)-1
            for x in range(1, n+1):
                block = (x-1)//d
                a = 1+block*d
                assert 0 <= block < blocks and 0 <= 2*(x-a) < width
                count += 1
    return count


if __name__ == "__main__":
    print("pivotal deletions and exchanges", pivotal())
    print("selector/site combinations", switched())
    print("offset bounds", offsets())
    print("doubled interval weights", widths())
