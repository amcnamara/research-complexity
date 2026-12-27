"""Exercise the uniform diameter consequence on paths and layered graphs."""
from controls import add, connected, distances, legal, rebuild, table, vertices
from itertools import combinations, product


def measure(G):
    assert connected(G)
    return max(max(distances(G, x)) for x in range(len(G)))


def project(G, roots, r):
    (_, _, C, edges), rows, orig = table(G, roots)
    S = {w for w, _ in rows}
    A = {w for w in S if any(legal(w, v, True) for v in S)}
    idx = {w: i for i, w in enumerate((*C, *sorted(A)))}
    J = [0]*len(idx)
    for i, j in combinations(range(len(C)), 2):
        if edges[i][j] or any(w not in A and row[i] and row[j] for w, row in rows):
            add(J, i, j)
    for w, row in rows:
        if w in A:
            for i, bit in enumerate(row):
                if bit:
                    add(J, i, idx[w])
    for w, v in combinations(A, 2):
        if legal(w, v, True):
            add(J, idx[w], idx[v])
    dist = [distances(G, x) for x in roots]
    near = list(map(min, zip(*dist)))
    far = {orig[x] for x, d in enumerate(near) if d >= r}
    assert len(far) <= 1
    if min(dist[i][roots[j]] for i in (0, 2) for j in (1, 3)) > 2*r:
        assert len(far) == 1 and far <= A
        relay = next(iter(far))
        assert legal(relay, relay, True)
        assert max(distances(J, idx[relay])[idx[orig[x]]] for x in roots) <= 3*r
    JD = measure(J)
    assert JD <= 8*r
    return len(J), JD


def paths():
    # The formulas used by controls.table have depth three.
    for roots in ([10, 110, 210, 310], [10, 300, 13, 303],
                  [10, 27, 12, 320], [10, 13, 12, 15]):
        G = [0]*331
        for i in range(330):
            add(G, i, i+1)
        for i in (0, 2):
            G.append(0)
            add(G, roots[i], len(G)-1)
        assert measure(G) == 330
        print("selected", roots, "link size and diameter", *project(G, roots, 7))
        rebuild([G], roots, 17, 3)


def layers():
    count = 0
    for m, k in product(range(3, 14), range(1, 6)):
        G = [0]*((m+1)*k)
        for i, a, b in product(range(m), range(k), range(k)):
            add(G, i*k+a, (i+1)*k+b)
        assert measure(G) == m
        for z in range(len(G)):
            reached = 1 << z
            for _ in range(m-1):
                nxt = 1 << z
                for x in vertices(reached):
                    nxt |= G[x]
                reached = nxt
            assert (reached.bit_count() < len(G)) == (z < k or z >= m*k)
        count += 1
    print("depth lower bound examples", count)


if __name__ == "__main__":
    paths()
    layers()
