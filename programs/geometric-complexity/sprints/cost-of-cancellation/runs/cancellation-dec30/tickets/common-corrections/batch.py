"""Small exhaustive checks of the two scalar restrictions in batch.md."""
from itertools import combinations, permutations, product
from random import Random
from shift import b, body, dot, keys, sides


def lower():
    rand = Random(680)
    K = list(body((4, 5, None)))
    S = sides[1]
    arcs = list(permutations(S, 2))
    rows = 0
    for _ in range(100):
        c = [rand.randrange(-9, 10) for _ in range(b)]
        w = {e: rand.randrange(10) for e in arcs}
        src = {(i, k): rand.randrange(10) for i in range(b) for k in S}
        sink = {e: rand.randrange(10) for e in src}
        scores = []
        for i in range(b):
            for bits in product(range(2), repeat=b):
                one = {k for k, t in zip(S, bits) if t}
                cut = sum(w[u, v] for u, v in arcs if u in one and v not in one)
                cut += sum((sink if k in one else src)[i, k] for k in S)
                scores.append(c[i] - cut)
        price = dict.fromkeys(keys, 0)
        for i in range(b):
            price[i] = c[i] - sum(src[i, k] for k in S)
            for u in S:
                price[i, u] = src[i, u] - sink[i, u] - sum(
                    w[u, v] for v in S if v != u)
        for u, v in combinations(S, 2):
            price[u, v] = w[u, v] + w[v, u]
        assert max(dot(price, z) for z in K) == 2*max(scores)
        rows += 1
    print(rows, "directed restrictions")


def upper():
    # Four blocks of b literal nodes. Evaluate every binary cut by masks.
    rand = Random(415)
    cases = 0
    for matches in [(None, None, None), (3, 4, 5), (None, 5, 3), (4, None, 5)]:
        K = list(body(matches))
        for _ in range(10):
            y = {k: rand.randrange(-8, 9) for k in keys}
            internal = []
            for side, S in enumerate(sides):
                base = 2*b*side
                for u, v in combinations(S, 2):
                    i, j = base+S.index(u), base+S.index(v)
                    if y[u, v] < 0:
                        j += b
                    internal.extend([(i, j, abs(y[u, v])),
                                     (i+b, j-b if j >= base+b else j+b, abs(y[u, v]))])
            # All entries below scaled by four.
            scenarios = []
            for i, f in enumerate(matches):
                scenarios.append((4*y[i], [0]*(4*b)))
                for side, S in enumerate(sides):
                    fixed = ({f} if f is not None else set()) if side else set(sides[1])
                    active = sorted(fixed | {i})
                    c = sum(y[k] for k in active) + sum(y[e] for e in combinations(active, 2))
                    a = {k: y[k]+sum(y[tuple(sorted((k, j)))] for j in active) for k in S}
                    if not side and f is not None:
                        M = abs(a[f])+sum(abs(y[tuple(sorted((k, f)))]) for k in S if k != f)
                        a[f] += M
                        c -= M
                    offset = 4*c+2*sum(max(0, -y[e]) for e in combinations(S, 2))
                    linear = [0]*(4*b)
                    for u, k in enumerate(S):
                        mu2 = 2*a[k]+sum(y[tuple(sorted((k, j)))] for j in S if k != j)
                        offset += mu2
                        linear[2*b*side+u] = mu2
                        linear[2*b*side+u+b] = -mu2
                    scenarios.append((offset, linear))
            scenarios += [scenarios[0]]*b
            assert len(scenarios) == 4*b
            # With the affine offset collected, terminals contribute linear terms.
            best = None
            for cut in product(range(2), repeat=4*b):
                common = sum(w for u, v, w in internal if cut[u] != cut[v])
                value = max(c+sum(w for w, bit in zip(a, cut) if bit) for c, a in scenarios)
                best = value-common if best is None else max(best, value-common)
            assert best == 2*max(dot(y, z) for z in K)
            cases += 1
    print(cases, "joint signed embeddings,", 2**(4*b), "cuts per embedding")


if __name__ == "__main__":
    lower()
    upper()
