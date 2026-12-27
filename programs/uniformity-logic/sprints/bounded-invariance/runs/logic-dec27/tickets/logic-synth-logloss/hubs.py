"""Small graph realizations of the variable-size binary hub construction.

The numerical constants and alphabet are reduced. The local rule here
requires the one-step endpoints to be checked, with no machine fields.
"""
from functools import cache
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from random import Random

path = Path(__file__).resolve().parents[1]/"logic-symmetry-degree"/"ports.py"
assert sha256(path.read_bytes()).hexdigest() == "16e28bd0933705a6cadd44345012c3dc31d2a22a68a6797e33790836f56be456"
spec = spec_from_file_location("pinned_ports", path)
old = module_from_spec(spec)
spec.loader.exec_module(old)
one, need = old.one, old.need
ALPHABET = 4


def scheme(num, letter):
    # Complete binary tree in heap order with num leaves.
    ids = iter(range(2, 6*num-2))
    pairs = {j: (next(ids), next(ids)) for j in range(1, 2*num-1)}
    external = [(next(ids), next(ids)) for _ in range(num)]
    assert not list(ids)
    pairs[2] = (6*num-2+letter, pairs[2][1])
    roles = [[0] if i == 0 else [pairs[i][1]] for i in range(2*num-1)]
    for j, (a, _) in pairs.items():
        roles[(j-1)//2].append(a)
    for j, ends in enumerate(external, num-1):
        roles[j].extend(ends)
    assert all(len(x) == 3 for x in roles)
    return pairs, external, roles


def dimensions(num):
    k = 6*num+ALPHABET+5
    g = 2*num-1+(6*num-4)*(k+1)
    C = 1 << (2*(g+k+4)-1).bit_length()
    return k, g, C


def size_and_votes(num, label):
    _, _, C = dimensions(num)
    # Low bit identifies terminals, high bit designates a computation root.
    return C - 2*(label//2), C//2 - (label % 2)*(C//4)


def encode(num, labels):
    k, g, _ = dimensions(num)
    order = list(range(sum(size_and_votes(num, a)[0] for a in labels)))
    Random(991+num).shuffle(order)
    fresh = iter(order)
    graph = [set() for _ in order]
    tips, tails, wanted = [], [], {}

    def join(x, y):
        assert x != y and y not in graph[x]
        graph[x].add(y)
        graph[y].add(x)

    def chain(v, n):
        walk = []
        for _ in range(n):
            z = next(fresh)
            join(v, z)
            walk.append(z)
            v = z
        return walk

    for a in labels:
        pairs, external, roles = scheme(num, a)
        hubs = [next(fresh) for _ in roles]
        n, allowance = size_and_votes(num, a)
        tail = chain(hubs[0], n-g)
        tails.append(tail)
        wanted.update({f: hubs[0] for f in tail[:allowance]})
        tips.append({})
        for v, row in zip(hubs, roles):
            for c in row:
                if c:
                    arm = chain(v, k)
                    join(arm[c-1], next(fresh))
                    tips[-1][c] = arm[-1]
        for left, right in pairs.values():
            join(tips[-1][left], tips[-1][right])
    assert not list(fresh)
    for i, (a, b) in enumerate(external):
        for j, starts in enumerate(tips):
            to = (j+1) % len(labels) if i % 2 == 0 else j
            join(starts[a], tips[to][b])
    assert max(map(len, graph)) == 3
    return graph, wanted, tips, tails


def read_all(num, graph):
    k, g, C = dimensions(num)
    pairs, external, _ = scheme(num, 0)

    @cache
    def port(v):
        result = {}
        for x, depths in old.terminal_depths(graph, v, k-1).items():
            code = one(depths)-1 if depths else 0
            need(code not in result)
            result[code] = x
        return result

    def step(x, y):
        return one({z for z in graph[y]-{x} if graph[z] != {y}})

    def across(v, code):
        a, b = v, port(v)[code]
        for _ in range(2*k):
            a, b = b, step(a, b)
        return b

    @cache
    def weak(root):
        letter = one(set(port(root))-{0, 2})-(6*num-2)
        need(0 <= letter < ALPHABET)
        links, _, roles = scheme(num, letter)
        hubs = [root]
        for j, (out, _) in links.items():
            hubs.append(across(hubs[(j-1)//2], out))
        points = set(hubs)
        need(len(points) == len(roles))
        n, allowance = size_and_votes(num, letter)
        tail, ends = [], {}

        def mark(z):
            need(z not in points)
            points.add(z)

        for v, row in zip(hubs, roles):
            need(set(port(v)) == set(row))
            for code in row:
                a, b = v, port(v)[code]
                if code == 0:
                    for j in range(n-g):
                        mark(b)
                        tail.append(b)
                        if j+1 == n-g:
                            need(graph[b] == {a})
                        else:
                            a, b = b, one(graph[b]-{a})
                    continue
                for j in range(1, k+1):
                    mark(b)
                    leaves = {z for z in graph[b]-{a} if graph[z] == {b}}
                    if j == code:
                        mark(one(leaves))
                    else:
                        need(not leaves)
                    if j == k:
                        ends[code] = b, one(graph[b]-{a})
                    else:
                        a, b = b, step(a, b)
        for out, back in links.values():
            need(ends[out] == ends[back][::-1])
        assert len(points) == n
        return hubs, points, tail[:allowance], ends

    @cache
    def checked(root):
        dest = []
        for hub_index, edge in enumerate(external, num-1):
            for pos, code in enumerate(edge):
                a, b = weak(root)[3][code]
                for _ in range(k):
                    a, b = b, step(a, b)
                site = b
                j = hub_index
                while j:
                    site = across(site, pairs[j][1])
                    j = (j-1)//2
                target = weak(site)
                need(target[0][hub_index] == b)
                need(weak(root)[3][code] == target[3][edge[1-pos]][::-1])
                dest.append(site)
        return dest

    hits = {}
    for f in range(len(graph)):
        try:
            dirs = old.terminal_depths(graph, f, C//2+k)
            a, b = f, one({v for v, depths in dirs.items() if len(depths) >= 2})
            j = 1
            while j < C//2 and len(graph[b]-{a}) == 1:
                a, b = b, one(graph[b]-{a})
                j += 1
            need(j <= len(weak(b)[2]) and weak(b)[2][j-1] == f)
            for z in checked(b):
                checked(z)
            hits[f] = b
        except (KeyError, ValueError):
            continue
    taken = set()
    for site in set(hits.values()):
        assert not taken.intersection(weak(site)[1])
        taken.update(weak(site)[1])
    return hits


def main():
    starts = trials = 0
    for num, labels in ((2, [0, 3]), (3, [2, 1]), (4, [3])):
        graph, wanted, tips, tails = encode(num, labels)
        assert read_all(num, graph) == wanted
        starts += len(graph)
        trials += 1
        if num == 4:
            continue
        pair = scheme(num, 0)[1][0]
        altered = [[s.copy() for s in graph] for _ in range(2)]
        a, b = tips[0][pair[0]], tips[1][pair[1]]
        altered[0][a].remove(b)
        altered[0][b].remove(a)
        a, b = tails[0][-1], tails[1][-1]
        altered[1][a].add(b)
        altered[1][b].add(a)
        for bad in altered:
            assert not read_all(num, bad)
            starts += len(bad)
            trials += 1
    print("graph trials", trials, "first points", starts)


if __name__ == "__main__":
    main()
