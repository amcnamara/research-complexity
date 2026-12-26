"""Positive edge decoding on a restricted family of native HALF-CLIQUE orbits."""
from itertools import combinations
from random import Random


def frame(v, width, edges):
    assert v >= 4 and width >= (v-1).bit_length()
    r, k = 2*width, (v+1)//2
    a, b = 2*r+1, r+1
    size = v+2*a
    adj = [set() for _ in range(size)]
    def link(i, j):
        assert i != j and j not in adj[i]
        adj[i].add(j)
        adj[j].add(i)

    for e in edges:
        link(*e)
    for i in range(v, v+a):
        for j in range(i):
            link(i, j)
    apex = v
    tags = list(range(v+a, v+a+r))
    spare = list(range(v+a+r, size))
    assert len(spare) == b
    for z in spare:
        link(apex, z)
    codes = []
    for i in range(v):
        num = (i//2) ^ (((1 << width)-1)*(i % 2))
        row = [2*j+((num >> j) & 1) for j in range(width)]
        codes.append(row)
        for j in row:
            link(i, tags[j])
    for j, t in enumerate(tags, 1):
        need = k+j-len(adj[t])
        assert need in (j, j+1)
        for z in spare[:need]:
            link(t, z)
    return adj, tags, codes


def decode(adj, codes, pi):
    # pi gives the new address of each old vertex. Use it only for
    # scrambling the data and comparing the recovered addresses.
    v, size = len(codes), len(adj)
    r, a, k = 2*len(codes[0]), (size-v)//2, (v+1)//2
    top = v+a-1+(a-r)
    g = [set() for _ in adj]
    for x in range(size):
        g[pi[x]] = {pi[y] for y in adj[x]}
    # Each expression is a monotone count with an omitted input.
    marker = {z for z in range(size)
              if any(len(g[x]-{z}) >= top for x in range(size) if x != z)}
    named = []
    for j in range(1, r+1):
        later = {z for z in marker if len(g[z]) >= k+j+1}
        named.append({z for z in marker if len(g[z]) >= k+j and len(later-{z}) >= r-j})
    ids = [{z for z in range(size)
            if len(g[z]) >= a and all(g[z] & named[j] for j in row)} for row in codes]
    recovered = {(i, j) for i, j in combinations(range(v), 2)
                 if any(g[z] & ids[j] for z in ids[i])}
    return named, ids, recovered


def check_caps(adj, v):
    a, k = (len(adj)-v)//2, (v+1)//2
    assert (len(adj)+1)//2 == k+a
    assert all(len(row) < k+a-1 for row in adj[v+a:])
    required = set(range(v+a))
    assert all(not ((required-{z}) - adj[z]) for z in range(v, v+a))
    # All old k-sets agree on every required pair after adjoining the
    # entire filler clique. No larger filler set is available.
    for data in combinations(range(v), k):
        left = all(j in adj[i] for i, j in combinations(data, 2))
        right = all(set(data)-{i} <= adj[i] and required-set(range(v)) <= adj[i]
                    for i in data)
        assert left == right


def check():
    rng = Random(724)
    graphs = bits = checks = ties = 0
    for v in range(4, 7):
        width = (v-1).bit_length()
        pairs = list(combinations(range(v), 2))
        for word in range(1 << len(pairs)):
            edges = {e for bit, e in enumerate(pairs) if word >> bit & 1}
            adj, tags, codes = frame(v, width, edges)
            pi = list(range(len(adj)))
            rng.shuffle(pi)
            marks, ids, out = decode(adj, codes, pi)
            assert marks == [{pi[z]} for z in tags]
            assert ids == [{pi[z]} for z in range(v)]
            assert edges == out
            check_caps(adj, v)
            graphs += 1
            bits += len(pairs)
    for size in (80, 81, 127, 128, 129, 200, 201):
        width = (size-1).bit_length()
        v = size-8*width-2
        for cutoff in (0, 1, 2, 3, 4):
            edges = {e for e in combinations(range(v), 2) if rng.randrange(4) < cutoff}
            adj, tags, codes = frame(v, width, edges)
            assert len(adj) == size
            pi = list(range(size))
            rng.shuffle(pi)
            marks, ids, out = decode(adj, codes, pi)
            assert marks == [{pi[z]} for z in tags]
            assert ids == [{pi[z]} for z in range(v)]
            assert edges == out
            checks += 1
    # Lower the identifying threshold to the degree of the data
    # vertices on complete inputs. The new ties create false tags.
    for v in (4, 5, 8, 9):
        width = (v-1).bit_length()
        adj, tags, _ = frame(v, width, set(combinations(range(v), 2)))
        high = v+4*width+width
        got = {z for z in range(len(adj))
               if any(len(adj[x]-{z}) >= high for x in range(len(adj)) if x != z)}
        assert got > set(tags)
        ties += 1
    print("Exhaustive graphs, decoded bits, larger frame checks, false tag controls",
          graphs, bits, checks, ties)


if __name__ == "__main__":
    check()
