"""Controls for the two endpoint circuits and marked outsider slots."""
from itertools import combinations, permutations, product
from random import Random


def dense():
    # Count all ordering outcomes via the multiplicities of labelled suffixes.
    u = 6
    verts = range(u)
    pairs = list(combinations(verts, 2))
    orders = list(permutations(verts))
    cases = low = concentrated = 0
    for k in (3, 4, 5):
        t = u-k+1
        for e in range(t+2):
            for holes in combinations(pairs, e):
                x = len(set().union(*holes))
                loss = [len({min(pi[i], pi[j]) for i, j in holes}) for pi in orders]
                assert 3*sum(loss) <= len(loss)*(x+e)
                if min(loss) < t:
                    good = sum(a < t for a in loss)
                    if x+e < 3*t:
                        assert 3*t*good >= len(loss)
                        low += 1
                    else:
                        assert good * 2**(9*max(0, e-t)) >= len(loss)
                        concentrated += 1
                cases += 1
    return cases, low, concentrated


def sparse():
    n = 4
    pairs = list(combinations(range(n), 2))
    count = 0
    for graph in range(1 << len(pairs)):
        holes = [(x, y) for i, (x, y) in enumerate(pairs) if not graph >> i & 1]
        for vertices in range(1 << n):
            live = [x for x in range(n) if vertices >> x & 1]
            for col in product((1, 2, 4), repeat=n):
                bank = {}
                for q in range(8):
                    size = sum(bool(q & col[x]) for x in live)

                    def reduced(x):
                        return bank[q ^ col[x]] + sum(
                            x != z and col[z] == col[x] for z in live)

                    terms = [max(reduced(x), reduced(y)) for x, y in holes
                             if q & col[x] and q & col[y]]
                    bank[q] = min([size]+terms)
                    raw = [(col[x], col[y]) for x, y in holes
                           if x in live and y in live and q & col[x] and q & col[y]]
                    cover = min(c.bit_count() for c in range(8)
                                if all(c & (a | b) for a, b in raw))
                    assert size-cover == bank[q]
                    count += 1
    return count


def outside():
    rnd = Random(126021)
    core = tuple(range(5))
    out = (5, 6, 7, 8)
    vs = core + out
    k = 5
    collided = yes = 0
    graphs = 900
    for _ in range(graphs):
        e = {xy for xy in combinations(vs, 2) if rnd.random() < 0.65}

        def clique(vertices, b):
            return any(all(edge in e for edge in combinations(subset, 2))
                       for subset in combinations(vertices, b))

        def test(colors):
            marked = set().union(*(xy for xy in e if xy[0] in out))
            buckets = [{x for x in marked if colors[x] == c} for c in set(colors)]
            buckets = [s for s in buckets if s]
            for j in range(len(out)+1):
                choices = [({v},) for v in out] if j == 1 else product(buckets, repeat=j)
                for slots in choices:
                    if not all(any(tuple(sorted((a, b))) in e for a in s for b in t)
                               for s, t in combinations(slots, 2)):
                        continue
                    ok = [x for x in core if all(any((x, z) in e for z in s)
                                                 for s in slots)]
                    if clique(ok, k-j):
                        return True
            return False

        truth = clique(vs, k)
        yes += truth
        projected = [test([x % m for x in vs]) for m in (1, 2, len(vs))]
        assert all(projected) == projected[-1] == truth
        collided += projected[0] and not truth
    assert 0 < yes < graphs and collided
    return graphs, yes, collided


if __name__ == "__main__":
    print("sparse score states", sparse())
    print("dense graphs, low mean, few exceptional", *dense())
    print("outside cases, yes, collision errors", *outside())
