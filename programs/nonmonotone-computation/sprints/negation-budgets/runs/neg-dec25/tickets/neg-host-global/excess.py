"""Check the shared rank, the parameterized cuts, and the alternating graphs."""
from itertools import combinations, product

from mask import H, S, STRIDE, components, even, image, split_edges


def subsets(x):
    while True:
        yield x
        if not x:
            return
        x = (x - 1) & x


def small():
    vertices = tuple(range(6))
    edges = list(product(range(3), range(3, 6)))
    partitions, truth, graphs = {}, {}, {}
    for x in range(1 << len(edges)):
        graph = [e for i, e in enumerate(edges) if x & (1 << i)]
        part, sizes = components(6, graph)
        partitions[x] = part, sizes
        truth[x] = all(size % 2 == 0 for size in sizes.values())
        graphs[x] = graph
    intervals = rows = handled = 0
    for h in range(1, 7):
        rank, passes, negative = {}, {}, {}
        for x, (part, sizes) in partitions.items():
            connected = []
            guard = True
            for j in range(1, h + 1):
                for group in combinations(vertices, j):
                    own = [(a, b) for a, b in graphs[x] if a in group and b in group]
                    inside, _ = components(6, own)
                    if len({inside[a] for a in group}) > 1:
                        continue
                    if j == h:
                        connected.append(group)
                    elif j % 2 and not any((a in group) != (b in group)
                                           for a, b in graphs[x]):
                        guard = False
            passes[x] = guard
            assert guard == all(s >= h or s % 2 == 0 for s in sizes.values())
            # The actual guard circuit uses every host-connected odd set.
            for subset in range(1, 64):
                if subset.bit_count() >= h or not subset.bit_count() % 2:
                    continue
                empty_cut = not any(((subset >> a) ^ (subset >> b)) & 1
                                    for a, b in graphs[x])
                if empty_cut:
                    assert not guard

            def count(order):
                return [sum(part[u] == part[v] for u in order[:i]) >= h
                        for i, v in enumerate(order)]

            excess = sum(max(size-h, 0) for size in sizes.values())
            assert sum(count(vertices)) == excess
            r = rank[x] = excess // h
            sep = negative[x] = set()
            for a, b in product(connected, repeat=2):
                if not set(a).isdisjoint(b):
                    continue
                order = a + b + tuple(v for v in vertices if v not in a+b)
                terms = count(order)
                assert sum(terms) == excess
                if sum(terms[2*h:]) >= r*h:
                    sep.update(product(a, b))
            expected = {(u, v) for u, v in product(vertices, repeat=2)
                        if min(sizes[part[u]], sizes[part[v]]) >= h and part[u] != part[v]}
            assert sep == expected
            big = [int(sizes[part[u]] >= h) for u in vertices]
            total = r + sum(big)
            bands = [j for j in range(7) if j <= r and total <= j + sum(big)]
            assert bands == [r]
            absent = [int(r + sum(big[:u]+big[u+1:]) >= total) for u in vertices]
            assert all(absent[u] + big[u] == 1 for u in vertices)
            ok = guard
            for u in vertices:
                if absent[u]:
                    continue
                ev, odd = True, False
                for v in vertices:
                    zero = absent[v] or (u, v) in sep
                    one = big[v] and part[u] == part[v]
                    assert zero != one
                    ev, odd = (ev and zero) or (odd and one), (ev and one) or (odd and zero)
                ok = ok and ev
            assert ok == truth[x]
            rows += 1
        for x, (part, _) in partitions.items():
            for a in subsets(x):
                intervals += 1
                assert rank[a] <= rank[x] and (not passes[a] or passes[x])
                if not passes[a]:
                    continue
                handled += 1
                pa, sa = partitions[a]
                marks = [pa.index(b) for b in sa if sa[b] % 2]
                for i in marks:
                    for j in marks:
                        assert ((i, j) in negative[x]) != (part[i] == part[j])
                value = all(sum(part[i] == part[j] for j in marks) % 2 == 0 for i in marks)
                assert value == truth[x]
                for b in range(7):
                    cut = rank[x] > b or (rank[x] == b and value)
                    assert cut == (2*rank[x] + truth[x] >= 2*b+1)
    return rows, intervals, handled


def split_check(z):
    m = 2 * (z // 4)
    k = z-m
    h = 5*STRIDE  # test-scale cutoff in physical vertices
    n = S*z*z
    ports = set()

    def edge(x, row, a, b, previous=False):
        word = 15 if previous else 0
        left = (x*z+row)*S+a
        right = ((x-int(previous))*z+row)*S+b
        color = S*word+(b-a) % S
        assert image(S, H, z, left, color) == right
        ports.add((STRIDE*left+color, STRIDE*right+color))
        return left, right+n

    def stage(word, step):
        es = set()
        for row in range(z):
            for x in range(z):
                switch = (word >> (x-m)) & 1 if x >= m else 0
                for i in range(2):
                    es.add(edge(x, row, i, i ^ switch))
                    if x:
                        es.add(edge(x, row, i, i, True))
                for i in range(3, 6):
                    es.add(edge(x, row, i, i))
                if x < m and row*m+x < step:
                    es.add(edge(x, row, 0, 2))
                    es.add(edge(x, row, 2, 1))
                else:
                    es.add(edge(x, row, 2, 2))
                    if x < m:
                        es.add(edge(x, row, 3, 4))
        return es

    plain = stages = pairs = 0
    old = {}
    for step in range(m*z+1):
        by_word = [stage(w, step) for w in range(1 << k)]
        for w, es in enumerate(by_word):
            stages += 1
            part, sizes = components(2*n, es)
            if not plain:
                plain = len(es)
            assert len(es) == plain == 2*n-len(sizes)
            assert all(s*STRIDE >= h or s % 2 == 0 for s in sizes.values())
            assert sum(s % 2 for s in sizes.values()) == 2*(step % 2)
            big = {i for i, a in enumerate(part) if sizes[a]*STRIDE >= h}
            assert len(big) == 4*z*z+2*step
            large_edges = {(a, b) for a, b in es if a in big}
            if w in old:
                vertices, ed, labels = old[w]
                assert vertices <= big and ed <= large_edges
                groups = {(labels[u], part[u]) for u in vertices}
                assert len(groups) == len({b for _, b in groups}) == 2*z
            old[w] = big, large_edges, part
        for a, b in combinations(by_word, 2):
            assert even(2*n, a | b)
            assert not even(2*n, a & b)
            pairs += 1
    for e in split_edges(S, H, z):
        ports.discard(e)
    assert not ports
    return stages, pairs


if __name__ == "__main__":
    print("rank checks, comparable pairs, passing anchors", *small())
    results = [split_check(z) for z in range(4, 9)]
    print("split sides 4..8, stages and distinct-word pairs", *map(sum, zip(*results)))
